# %% [markdown]
# # Lab 3.2 · Frozen inputs and a run log
#
# Day 3 · Session 2 (Frozen inputs and run logs) · 25 min.
#
# A colleague must be able to rerun your assisted step next month without asking you anything, on the
# data you used, not on whatever the database holds by then. You read a log that cannot be rerun, freeze
# the step's inputs to files referenced by checksum, write a log record with the code, the parameters
# and the metrics, and prove it by rerunning your own step from the log and the frozen files alone.
#
# **AI policy for this lab:** AI-full.
#
# **Tasks**
# - [ ] 1 · Read an incomplete log and list what a rerun lacks (4 min)
# - [ ] 2 · Freeze the inputs and write the log record (10 min)
# - [ ] 3 · Run one analysis through the logger and rerun it from the frozen files (7 min)
# - [ ] 4 · Write the verification note (4 min)
# - [ ] ✱ Stretch · Change one row of a frozen file and show that the rerun refuses to start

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
# ## 1 · Read an incomplete log and list what a rerun lacks
#
# Three records from a real-looking project log. `U.log_gaps` names the fields a rerun needs and a record
# lacks: the step, the request, the context file's fingerprint, the model, its settings, the code, the
# data's fingerprint, the headline numbers, and how the step was verified.

# %%
import json

old = U.load("logs/incomplete_log.jsonl")
for rec in old:
    print(f"step {rec['seq']} · {rec['step']:13s} lacks: {', '.join(U.log_gaps(rec))}")
print("\nrequest of step 2:", repr(old[1]["request"]), "| code of step 3:", repr(old[2]["code"]))

# %% [markdown]
# **Look at** step 2's request, "same but by city", and step 3's code, "see notebook cell 14". Both made
# sense on the day. Neither can be rerun.

# %% [markdown]
# ## 2 · Freeze the inputs and write the log record
#
# The tables of the course are views on a store that changes: parcels are corrected, scans arrive late.
# A step that reads the live table today and next month reads two different inputs. So the step reads a
# **frozen** copy, written once to a file, and the log names the file by a checksum of its bytes.
#
# ✏️ **Exercise** · `freeze(tables, folder)` writes each table, ordered by its first column, to
# `folder / "inputs" / "<table>.parquet"` (`COPY (SELECT * FROM t ORDER BY 1) TO '...' (FORMAT parquet)`),
# and returns, per table, `{"file": "inputs/<table>.parquet", "rows": ..., "sha256": ...}`: the path
# **relative to the folder**, the row count, and the first 16 characters of the SHA-256 of the file's bytes
# (`hashlib.sha256(path.read_bytes()).hexdigest()[:16]`).
#
# ✏️ **Exercise** · `log_record(step, reply, outcome, inputs, verified_by)` returns a dict with the keys
# `step`, `request`, `context_sha` (`U.sha` of the reply's context), `model`, `settings` (the parameters),
# `code`, `data` (the frozen inputs), `headline` (the metrics) and `verified_by`.

# %%
import hashlib

log_dir = U.ART / "lab_3_2"
log_dir.mkdir(parents=True, exist_ok=True)


def freeze(tables: list[str], folder) -> dict:
    # BEGIN SOLUTION
    (folder / "inputs").mkdir(parents=True, exist_ok=True)
    out = {}
    for t in tables:
        path = folder / "inputs" / f"{t}.parquet"
        con.sql(f"COPY (SELECT * FROM {t} ORDER BY 1) TO '{path.as_posix()}' (FORMAT parquet)")
        rows = con.sql(f"SELECT COUNT(*) FROM read_parquet('{path.as_posix()}')").fetchall()[0][0]
        out[t] = {"file": f"inputs/{t}.parquet", "rows": int(rows), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()[:16]}
    return out
    # END SOLUTION


def log_record(step: str, reply, outcome, inputs: dict, verified_by: str) -> dict:
    # BEGIN SOLUTION
    return {"step": step, "request": reply.request, "context_sha": U.sha(reply.context), "model": reply.model,
            "settings": reply.settings, "code": reply.code, "data": inputs,
            "headline": outcome.headline, "verified_by": verified_by}
    # END SOLUTION


def open_frozen(data: dict, folder):
    """A connection whose tables are the frozen files of a log record. Refuses to start when a file's
    checksum is not the one the log recorded: the rerun would run on other data."""
    import duckdb
    c = duckdb.connect()
    for t, f in data.items():
        path = folder / f["file"]
        got = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
        if got != f["sha256"]:
            raise ValueError(f"{f['file']}: checksum {got}, the log says {f['sha256']}: not the data the step ran on")
        c.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{path.as_posix()}')")
    return c

# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
try:
    inputs = freeze(["deliveries", "customers"], log_dir)
except NotImplementedError:
    inputs = {}
    for t in ["deliveries", "customers"]:
        (log_dir / "inputs").mkdir(parents=True, exist_ok=True)
        path = log_dir / "inputs" / f"{t}.parquet"
        con.sql(f"COPY (SELECT * FROM {t} ORDER BY 1) TO '{path.as_posix()}' (FORMAT parquet)")
        inputs[t] = {"file": f"inputs/{t}.parquet", "rows": int(con.sql(f"SELECT COUNT(*) FROM {t}").fetchall()[0][0]),
                     "sha256": hashlib.sha256(path.read_bytes()).hexdigest()[:16]}
print(inputs)
U.check(inputs["deliveries"]["rows"] == U.reference("rows")["deliveries"] and len(inputs["deliveries"]["sha256"]) == 16,
        "the frozen deliveries file has the planted row count and a 16-character checksum")
U.check(all(not f["file"].startswith(("/", "\\")) and ":" not in f["file"] for f in inputs.values()), "every file is named relative to the log's folder")

# %% [markdown]
# ## 3 · Run one analysis through the logger and rerun it from the frozen files
#
# The step is the monthly on-time rate of Lab 1.3 (its second, corrected reply). It runs **on the frozen
# files**, is checked with the three acceptance checks, logged, and then rerun from the log line alone.

# %%
reply = U.recorded("1.3", "brief_v2")
frozen = open_frozen(inputs, log_dir)
out = U.run_reply(reply, frozen)
passed = [U.reference_check(c, out.result, frozen)[0] for c in ("check_total", "check_months", "check_rates")]
verified = f"three acceptance checks passed ({sum(passed)} of 3): total, months, rates"
try:
    record = log_record("monthly_rate", reply, out, inputs, verified)
except NotImplementedError:
    record = {"step": "monthly_rate", "request": reply.request, "context_sha": U.sha(reply.context), "model": reply.model,
              "settings": reply.settings, "code": reply.code, "data": inputs, "headline": out.headline, "verified_by": verified}

log_path = log_dir / "run_log.jsonl"
log_path.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
print({k: (v if k != "code" else v[:60] + " ...") for k, v in record.items()})
U.check(U.log_gaps(record) == [], "the record lacks nothing a rerun needs")

# Rerun from the log alone: read the line back, open its frozen files (checksums first), run its code, compare
line = json.loads(log_path.read_text(encoding="utf-8").splitlines()[0])
rerun = U.run_reply(U.reply_from(line), open_frozen(line["data"], log_dir))
U.check(rerun.headline == line["headline"], f"the rerun on the frozen files reaches the logged metrics: {rerun.headline}")

# %% [markdown]
# **Look at** what the log line holds and what it does not. It holds the request, the model and its
# settings, the code, the metrics and a checksum per input. It holds no row of data and no key. A log is
# published with the package: it must be safe to publish. The frozen files are not: Restricted data stays
# where the policy keeps it, and the log names it by checksum.

# %% [markdown]
# ## 4 · Write the verification note
#
# ✏️ **Exercise** · Fill the three parts.

# %%
def my_note():
    # BEGIN SOLUTION
    return dict(
        produced=f"A log record for the monthly on-time step: request, model, settings, code, two frozen inputs with their checksums and the metrics {record['headline']}.",
        checked="U.log_gaps on the record, then a rerun from the log line and the frozen files alone, checksums first: same metrics.",
        wrong=f"Nothing in my record. The old log could not be rerun: its three records lacked {sum(len(U.log_gaps(r)) for r in old)} fields between them, among them settings, code and any reference to the data.",
    )
    # END SOLUTION

# %%
try:
    parts = my_note()
except NotImplementedError:
    parts = U.load("reference/notes.json")["3.2"]
note = U.note("3.2", **parts)

# %% [markdown]
# ## ✱ Stretch
#
# Copy `inputs/customers.parquet` to a scratch folder, change one segment with DuckDB, write it back over the
# frozen file, and call `open_frozen(line["data"], log_dir)`. What does a rerun do now, and why is that better
# than a rerun that gives a slightly different number? Run `freeze` again afterwards to restore the file.
#
# ## Check yourself
#
# 1. Why does the log record the temperature when the code is logged anyway?
# 2. What does the checksum of a frozen input tell a peer who reruns your step and gets another number?
# 3. Name two things that must never be in a log that is published with a package.
# 4. Why is each file named `inputs/deliveries.parquet` and not by its full path on your disk?
#
# <details><summary>Answers</summary>
#
# 1. The code is what one run produced. To repeat the variability measurement, or to explain why a later
#    run wrote different code, a peer needs the model and its settings.
# 2. Whether the data changed. Same checksum and another number: the code or the environment differs.
#    Another checksum: the data did, and the rerun should not have started.
# 3. Rows or example values of Restricted data, and keys or tokens.
# 4. A full path names a folder on one computer; a peer's rerun stops at the first line. A path relative
#    to the package works wherever the package is copied.
#
# </details>
#
# ## Carry forward
#
# `artifacts/lab_3_2/run_log.jsonl` has the shape of the capstone's log. Lab 3.3 reruns a supplied package as a peer.
