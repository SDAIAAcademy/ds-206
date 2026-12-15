# %% [markdown]
# # Lab 2.1 · Recompute and reconcile
#
# Day 2 · Session 1 (Recompute it another way) · 25 min.
#
# The assistant analysed City C1 by quarter in pandas and reports no clear deterioration. You first run its code
# on seven parcels whose answer you worked out by hand. Then you recompute the rate in SQL, from the
# definitions and without an assistant, find a different number, and explain the whole gap: one cause per
# row, until the two numbers meet.
#
# **AI policy for this lab:** AI-off for tasks 2 and 3. They are the evidence that the number is yours.
#
# **Tasks**
# - [ ] 1 · Run the assisted analysis and read its number (3 min)
# - [ ] 2 · Run the code on a small case whose answer you know (5 min)
# - [ ] 3 · Recompute the rate yourself in SQL, without an assistant (7 min)
# - [ ] 4 · Reconcile the gap, one cause per row (7 min)
# - [ ] 5 · Write the verification note (3 min)
# - [ ] ✱ Stretch · Recompute a third time in pandas from the parquet file

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-206.git"
    if not Path("/content/ds-206").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-206"], check=True)
    os.chdir("/content/ds-206/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import courier as U

pd.set_option("display.width", 160)
con = U.con()  # the first call builds the synthetic tables, once (about 20 seconds)

# %% [markdown]
# ## 1 · Run the assisted analysis and read its number
#
# The request was: "On-time rate for City C1 by quarter. Did the third quarter of 2026 get worse?"

# %%
reply = U.recorded("2.1", "c1_quarters")
U.show(reply)
out = U.run_reply(reply, con)
print("\n" + out.result.round(4).to_string(index=False))
theirs = out.headline["q3_2026"]
print(f"\nThe assistant's third quarter of 2026: {theirs:.4f}")

# %% [markdown]
# ## 2 · Run the code on a small case whose answer you know
#
# Before you read the assistant's code closely, build a case so small that you can work out the right answer by
# hand, with the edge cases the definitions care about. Seven City C1 parcels, all promised by 18:00 local
# time on their day: six in August 2026 and one in May.
#
# | Parcel | Status | Delivered, local time |
# |---|---|---|
# | 1 | delivered | 17:00 (one hour early) |
# | 2 | delivered | 18:00 (on the dot) |
# | 3 | delivered | 20:00 (two hours late) |
# | 4 | delivered | 23:00 (five hours late) |
# | 5 | failed: no delivered scan | none |
# | 6 | cancelled before dispatch | none |
# | 7 | delivered, in May | 17:30 |
#
# Scans are stored in UTC, three hours behind local time.
#
# ✏️ **Exercise** · Before running anything, return the on-time rate for the third quarter of 2026 that
# `definitions.md` gives for these parcels (D-2: every dispatched parcel counts, undelivered ones are late).

# %%
import duckdb

known = duckdb.connect()
local = pd.to_datetime(["2026-08-10 17:00", "2026-08-10 18:00", "2026-08-10 20:00", "2026-08-10 23:00"])
known_deliveries = pd.DataFrame({
    "delivery_id": [1, 2, 3, 4, 5, 6, 7],
    "city": ["City C1"] * 7,
    "status": ["delivered"] * 4 + ["failed", "cancelled", "delivered"],
    "promised_by": pd.to_datetime(["2026-08-10 18:00"] * 6 + ["2026-05-12 18:00"]),
})
known_scans = pd.DataFrame({
    "delivery_id": [1, 2, 3, 4, 5, 7],
    "outcome": ["delivered"] * 4 + ["failed", "delivered"],
    "scan_time_utc": list(local - pd.Timedelta(hours=3)) + [pd.Timestamp("2026-08-10 13:30"), pd.Timestamp("2026-05-12 14:30")],
})
known.register("deliveries", known_deliveries)
known.register("scans", known_scans)


def by_hand() -> float:
    # BEGIN SOLUTION
    return 2 / 5   # dispatched: parcels 1 to 5 (6 was cancelled); on time: 1 and 2
    # END SOLUTION

# %%
# Check, with a safety net
try:
    expected = by_hand()
except NotImplementedError:
    expected = 0.4
U.check(abs(expected - 0.4) < 1e-9, "by hand: 2 of 5 dispatched parcels on time, 40%")
on_known = U.run_reply(reply, known)
print(f"The assistant's code on the known case, third quarter: {on_known.headline['q3_2026']:.2f}  (by hand: {expected:.2f})")
U.check(on_known.headline["q3_2026"] == 0.75, "the code gives 0.75 on a case whose answer is 0.40")

# %% [markdown]
# **Look at** which parcels the code gets wrong. Parcel 3 arrived two hours late, but its UTC scan reads
# 17:00, before the promise. Parcel 5 failed and has no delivered scan, so the join drops it from the
# denominator. A known case finds a wrong definition in minutes, before you have read a line of the code.
# Keep the case: run it again whenever the code changes.

# %% [markdown]
# ## 3 · Recompute the rate yourself in SQL
#
# Close the reply. Open `data/docs/definitions.md` (the notebook printed it in Lab 1.1; `print(U.load("docs/definitions.md"))`
# shows it again). Work from the `deliveries` table, not from the assistant's code: a recomputation that copies the
# first path's choices verifies nothing.
#
# ✏️ **Exercise** · Return a table with `quarter` (as `2025Q4` ... `2026Q3`), `deliveries` and `on_time_rate`
# for City C1: definition D-2, dispatched parcels, no test shipments, quarter of `created_at`.

# %%
def my_c1() -> pd.DataFrame:
    # BEGIN SOLUTION
    return U.q(con, """
        SELECT year(d.created_at) || 'Q' || quarter(d.created_at) AS quarter,
               COUNT(*) AS deliveries,
               AVG(CASE WHEN d.delivered_at <= d.promised_by THEN 1.0 ELSE 0.0 END) AS on_time_rate
        FROM deliveries d
        JOIN customers c ON c.customer_id = d.customer_id
        WHERE d.city = 'City C1' AND c.segment <> 'TEST' AND d.status <> 'cancelled'
        GROUP BY 1 ORDER BY 1
    """)
    # END SOLUTION

# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
try:
    mine_table = my_c1()
except NotImplementedError:
    mine_table = pd.DataFrame(U.load("reference/lab_2_1_mine.json"))
U.keep("lab_2_1_mine.json", mine_table.to_dict("records"))
print(mine_table.round(4).to_string(index=False))
planted = U.reference("c1_by_quarter")
for q, rate in zip(mine_table.quarter, mine_table.on_time_rate):
    U.check(abs(rate - planted[q]) < 1e-4, f"{q}: your {rate:.4f} equals the planted answer")
mine = float(mine_table.set_index("quarter").on_time_rate["2026Q3"])
gap = theirs - mine
print(f"\nThe assistant {theirs:.4f}, you {mine:.4f}: a gap of {gap * 100:.1f} points in the third quarter.")
print(f"Change from the second quarter: the assistant {(out.headline['q3_2026'] - out.headline['q2_2026']) * 100:+.1f} points, "
      f"you {(mine - planted['2026Q2']) * 100:+.1f} points.")

# %% [markdown]
# **Look at** the two stories. The assistant: steady, a dip of under three points. You: a fall of more than seven.
# Two numbers that differ are not yet a finding. Until the gap is explained, you do not know which is wrong.

# %% [markdown]
# ## 4 · Reconcile the gap, one cause per row
#
# `variant()` reruns the assistant's method for the third quarter with some of its choices replaced. With no
# argument it reproduces the assistant's number; with all four it follows `definitions.md`.
#
# | Argument | The assistant's choice | Replaced by |
# |---|---|---|
# | `local_time` | compares `scan_time_utc` with the local promise | scan time plus three hours |
# | `by_created` | quarter of the scan | quarter of `created_at` |
# | `dispatched` | only parcels that have a delivered scan | every dispatched parcel; undelivered ones are late |
# | `drop_tests` | test shipments kept | test shipments removed |
#
# ✏️ **Exercise** · Return a table with one row per step, in the order of the table above, each row adding
# one replacement to the ones before: columns `step`, `rate` and `delta` (the change from the row above,
# 0 for the first row). The first row is the assistant's number, the last must equal yours.

# %%
def variant(local_time=False, by_created=False, dispatched=False, drop_tests=False) -> float:
    t = "s.scan_time_utc + INTERVAL 3 HOUR" if local_time else "s.scan_time_utc"
    quarter_of = "d.created_at" if by_created else "s.scan_time_utc"
    join = "LEFT JOIN" if dispatched else "JOIN"
    keep = ("d.status <> 'cancelled'" if dispatched else "TRUE") + (" AND c.segment <> 'TEST'" if drop_tests else "")
    return float(U.one(con, f"""
        SELECT AVG(CASE WHEN {t} <= d.promised_by THEN 1.0 ELSE 0.0 END)
        FROM deliveries d
        JOIN customers c ON c.customer_id = d.customer_id
        {join} scans s ON s.delivery_id = d.delivery_id AND s.outcome = 'delivered'
        WHERE d.city = 'City C1' AND {keep}
          AND year({quarter_of}) || 'Q' || quarter({quarter_of}) = '2026Q3'"""))


def reconcile() -> pd.DataFrame:
    # BEGIN SOLUTION
    steps = [("The assistant's method", {}),
             ("+ compare in local time", {"local_time": True}),
             ("+ quarter of created_at", {"local_time": True, "by_created": True}),
             ("+ every dispatched parcel", {"local_time": True, "by_created": True, "dispatched": True}),
             ("+ no test shipments", {"local_time": True, "by_created": True, "dispatched": True, "drop_tests": True})]
    table = pd.DataFrame([{"step": name, "rate": variant(**kw)} for name, kw in steps])
    table["delta"] = table.rate.diff().fillna(0.0)
    return table
    # END SOLUTION

# %%
# Check, with a safety net
try:
    bridge = reconcile()
except NotImplementedError:
    bridge = pd.DataFrame(U.load("reference/lab_2_1_bridge.json"))
U.keep("lab_2_1_bridge.json", bridge.to_dict("records"))
print(bridge.assign(rate=bridge.rate.round(4), points=(bridge.delta * 100).round(2)).drop(columns="delta").to_string(index=False))
U.check(abs(bridge.rate.iloc[0] - theirs) < 1e-4, "the first row reproduces the assistant's number")
U.check(abs(bridge.rate.iloc[-1] - mine) < 1e-4, "the last row equals your number")
U.check(abs(bridge.delta.sum() - (mine - theirs)) < 1e-4, f"the rows explain the whole gap of {gap * 100:.1f} points, nothing is left over")
biggest = bridge.loc[bridge.delta.abs().idxmax(), "step"]
print(f"\nThe largest cause: {biggest} ({bridge.delta.abs().max() * 100:.1f} points).")

# %% [markdown]
# **Look at** the largest row. Parcels delivered in the three hours after the cut-off looked on time,
# because a UTC scan was compared with a local promise. City C1's problem in the third quarter is evening
# deliveries. The one error in the method hid the one thing the director needed to see.

# %% [markdown]
# ## 5 · Write the verification note
#
# ✏️ **Exercise** · Fill the three parts, with the numbers.

# %%
def my_note():
    # BEGIN SOLUTION
    return dict(
        produced=f"A pandas analysis of City C1 by quarter: {theirs:.4f} on time in 2026Q3 and the sentence 'a dip of under three points'.",
        checked=f"Ran the code on seven known parcels (0.75 against 0.40 by hand), recomputed in SQL from definitions.md without an assistant ({mine:.4f}), then reconciled the {gap * 100:.1f}-point gap in four steps until both numbers met.",
        wrong=f"UTC scan times against local promises ({bridge.delta.iloc[1] * 100:+.1f} points), undelivered parcels missing from the denominator ({bridge.delta.iloc[3] * 100:+.1f}); quarter and tests moved little. The real fall from Q2 is {(mine - planted['2026Q2']) * 100:.1f} points.",
    )
    # END SOLUTION

# %%
try:
    parts = my_note()
except NotImplementedError:
    parts = U.load("reference/notes.json")["2.1"]
note = U.note("2.1", **parts)

# %% [markdown]
# ## ✱ Stretch
#
# Recompute the third-quarter rate a third time with pandas only: `pd.read_parquet(U.STORE / "deliveries.parquet")`
# and `customers.parquet`, no SQL. Three paths, one number.
#
# ## Check yourself
#
# 1. Your SQL gave a different number from the assistant's pandas. Why is that not yet a result?
# 2. Why does the reconciliation change one thing per row?
# 3. The assistant's code and yours used different engines. Was that what made your recomputation independent?
# 4. The known case had seven parcels. Why not seventy?
#
# <details><summary>Answers</summary>
#
# 1. A gap says one of the two is wrong, or both. Only an explained gap says which, and why.
# 2. So that every point of the gap has one named cause, and so that nothing is left over that hides a
#    second error.
# 3. Only partly. What made it independent is that it started from the definitions and the parcel table,
#    not from the first path's joins and choices. The same wrong join in another engine verifies nothing.
# 4. A known case is useful only if you can work out its answer by hand. Seven parcels, each chosen for one
#    edge of the definition, test more than seventy random ones.
#
# </details>
#
# ## Carry forward
#
# The City C1 fall is now a checked number. Lab 2.2 tests the first explanation for it: long routes.
