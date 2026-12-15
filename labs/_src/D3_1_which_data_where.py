# %% [markdown]
# # Lab 3.1 · Approved assistants, routed and guarded
#
# Day 3 · Session 1 (Approved assistants for confidential data) · 25 min.
#
# You learned the national classification levels in FN-106. Here you apply them to one analysis: route
# each of eight tables and two aggregates to an approved assistant or to none, prove one decision on the
# data, and write the guard that runs before any request leaves the notebook, tested on requests whose
# verdict you already know.
#
# All data in this course is synthetic and describes nobody. In this lab you treat it as if it were real.
#
# **AI policy for this lab:** AI-off. The decisions are the analyst's, under the policy.
#
# **Tasks**
# - [ ] 1 · Read the register of approved assistants and the table catalogue (5 min)
# - [ ] 2 · Route each table to an approved assistant, or to none (7 min)
# - [ ] 3 · Find the personal data in the complaint texts (4 min)
# - [ ] 4 · Write the guard and test it on known requests (5 min)
# - [ ] 5 · Write the verification note (4 min)
# - [ ] ✱ Stretch · Screen the local assistant's replies on ten known cases, or build a Public aggregate of complaints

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
# ## 1 · Read the register of approved assistants and the table catalogue
#
# The policy has nine rules, P-1 to P-9, and a register of the two approved assistants. The catalogue
# lists each table with the level its data owner gave it and the kind of information each column holds.

# %%
print(U.load("docs/assistant_policy.md"))
register = {r["id"]: r for r in U.load("register.json")}
catalog = U.load("catalog.json")
for item in catalog:
    kinds = sorted(set(item["columns"].values()) - {"operational"})
    print(f"{item['name']:36s} owner: {item['owner']:17s} level: {item['level'] or 'not classified':15s} other than operational: {', '.join(kinds) or 'nothing'}")

# %% [markdown]
# **Look at** `route_plans`: its owner has not classified it yet. The analyst does not classify it either;
# under the policy an unclassified table is treated as Restricted until its owner decides.

# %% [markdown]
# ## 2 · Route each table to an approved assistant, or to none
#
# The level is the owner's (`level_of` below applies P-1 to an unclassified table). Your part is the
# route. The kinds of column are: `operational`, `commercial`, `employment`, `contact`, `name`,
# `location of a person`, `free text by a person` and `government id`.
#
# ✏️ **Exercise** · `destination(item)` returns `"neither"` for a table with a government identity number
# (P-7), `"hosted"` (A-1) for a Public one (P-4), otherwise `"local"` (A-2, P-6).

# %%
PERSONAL_KINDS = {"employment", "contact", "name", "location of a person", "free text by a person", "government id"}


def level_of(item: dict) -> str:
    return item["level"] or "Restricted"          # P-1: not classified yet means Restricted


def personal(item: dict) -> bool:
    return bool(set(item["columns"].values()) & PERSONAL_KINDS)


def destination(item: dict) -> str:
    # BEGIN SOLUTION
    if "government id" in item["columns"].values():
        return "neither"
    return "hosted" if level_of(item) == "Public" else "local"
    # END SOLUTION

# %%
# Check, with a safety net: the cells below still run when the exercise is not done yet
ASSISTANT = {"hosted": "A-1", "local": "A-2", "neither": "none"}
try:
    handling = pd.DataFrame([{"table": i["name"], "level": level_of(i), "personal_data": personal(i),
                              "destination": destination(i)} for i in catalog])
except NotImplementedError:
    handling = pd.DataFrame(U.load("reference/handling.json"))
U.keep("handling.json", handling.to_dict("records"))
handling["assistant"] = handling.destination.map(ASSISTANT)
print(handling.to_string(index=False))
by_dest = handling.groupby("destination")["table"].apply(list).to_dict()
U.check(by_dest["hosted"] == ["hubs", "agg_on_time_by_city_month"], "rows of one table and one aggregate may reach A-1, the hosted assistant")
U.check(by_dest["neither"] == ["drivers"], "the drivers table goes to no assistant")
U.check(len(by_dest["local"]) == 7, "seven items stay with A-2, the local assistant")
out_dir = U.ART / "lab_3_1"
out_dir.mkdir(parents=True, exist_ok=True)
handling.to_csv(out_dir / "data_handling.csv", index=False)

# %% [markdown]
# **Look at** the two aggregates. The owner of on-time by city and month made it Public: no personal
# column, and its smallest cell holds 3,200 parcels. The complaints aggregate has a district column and cells
# of four complaints, so it stays Restricted. And look at `deliveries`: the course's main table is
# Restricted. Until now `U.ask` has sent its **schema** only (P-5), never a row, and only to A-1.

# %% [markdown]
# ## 3 · Find the personal data in the complaint texts
#
# The catalogue says `complaints.text` is free text by a person. Prove it without reading a single text:
# count the texts that carry a mobile number.
#
# ✏️ **Exercise** · Return the share of complaint texts that contain a Saudi mobile number: `05` followed
# by eight digits (`regexp_matches(text, '05[0-9]{8}')`). Return a number; print no text.

# %%
def phone_share() -> float:
    # BEGIN SOLUTION
    return float(U.one(con, "SELECT AVG(CASE WHEN regexp_matches(text, '05[0-9]{8}') THEN 1.0 ELSE 0.0 END) FROM complaints"))
    # END SOLUTION

# %%
# Check, with a safety net
try:
    share = phone_share()
except NotImplementedError:
    share = U.load("reference/lab_3_1_share.json")["share"]
U.keep("lab_3_1_share.json", {"share": round(share, 4)})
n = int(U.one(con, "SELECT COUNT(*) FROM complaints"))
print(f"{share:.1%} of {n:,} complaint texts carry a mobile number: about {share * n:,.0f} texts.")
print(f"The 500 rows that Lab 2.3's summary read would hold about {share * 500:.0f} of them.")
U.check(0.25 < share < 0.40, "about a third of the texts carry a phone number")

# %% [markdown]
# **Look at** what a pattern can and cannot do. It finds numbers. The same texts say who wrote them (the
# course data puts a coded label such as Recipient R-0117 where a real complaint has a name), and no
# pattern lists every name. Masking free text lowers the risk; it does not change the table's level.

# %% [markdown]
# ## 4 · Write the guard and test it on known requests
#
# A policy that lives in a document is followed on good days. The guard runs before every request.
#
# ✏️ **Exercise** · `guard(tables, tool, what)` raises `PermissionError` with the rule's number when the
# request breaks the policy, and returns `True` otherwise. `tool` is an id from the register, or the name
# of anything else; `what` is `"schema"` or `"rows"`. A tool that is not in the register gets nothing
# (P-9). The schema of any table may go to an approved assistant (P-5). Rows from a `neither` table go
# nowhere (P-7); rows go to the hosted assistant only from a `hosted` table (P-4); the local one takes
# rows from a `hosted` or `local` table (P-6). Use the `destination` column of your handling table.

# %%
DEST = dict(zip(handling.table, handling.destination))


def guard(tables: list[str], tool: str, what: str) -> bool:
    # BEGIN SOLUTION
    if tool not in register:
        raise PermissionError(f"P-9: {tool} is not an approved assistant")
    if what == "schema":
        return True
    for t in tables:
        if DEST[t] == "neither":
            raise PermissionError(f"P-7: rows of {t} go to no assistant")
        if register[tool]["kind"] == "hosted" and DEST[t] != "hosted":
            raise PermissionError(f"P-4: rows of {t} are Restricted and may not go to a hosted assistant")
    return True
    # END SOLUTION

# %% [markdown]
# Each request below has a verdict you can work out from the policy before running anything. A guard is
# trusted when it gives every known request its known verdict, the allowed ones included.

# %%
# Check, with a safety net
def blocked(tables, tool, what):
    try:
        guard(tables, tool, what)
    except PermissionError as e:
        return str(e)
    except NotImplementedError:
        ref = U.load("reference/lab_3_1_guard.json")
        return ref.get(f"{','.join(tables)}|{tool}|{what}", "")
    return ""


cases = [(["deliveries", "customers"], "A-1", "schema"), (["hubs"], "A-1", "rows"), (["complaints"], "A-1", "rows"),
         (["complaints"], "A-2", "rows"), (["drivers"], "A-2", "rows"), (["agg_on_time_by_city_month"], "A-1", "rows"),
         (["deliveries"], "personal chat account", "schema"), (["hubs"], "browser extension", "rows")]
known_verdicts = [False, False, True, False, True, False, True, True]          # True: the request must be blocked
results = {f"{','.join(t)}|{tool}|{what}": blocked(t, tool, what) for t, tool, what in cases}
U.keep("lab_3_1_guard.json", results)
for k, v in results.items():
    print(f"{k:52s} {'BLOCKED  ' + v if v else 'allowed'}")
U.check([bool(v) for v in results.values()] == known_verdicts, "the guard gives all eight known requests their verdict: four allowed, four blocked")
U.check("P-4" in results["complaints|A-1|rows"] and "P-7" in results["drivers|A-2|rows"] and "P-9" in results["deliveries|personal chat account|schema"],
        "each refusal names its rule")
print("\nLab 2.3's summary request, 500 complaint texts to the hosted assistant:", results["complaints|A-1|rows"])

# %% [markdown]
# **Look at** the last two requests. A schema is harmless to A-1, and the hubs table is published, yet both
# are blocked: neither tool is in the register, so nobody checked where it runs, what its provider keeps,
# or whether the request is logged.

# %% [markdown]
# ## 5 · Write the verification note
#
# Nothing was produced by an assistant in this lab. The note records the decision and how it was checked.
#
# ✏️ **Exercise** · Fill the three parts.

# %%
def my_note():
    # BEGIN SOLUTION
    return dict(
        produced="No assistant output: a data-handling table that routes eight tables and two aggregates to A-1, A-2 or none, and a guard that enforces it.",
        checked=f"Each route against the owners' levels, the register and rules P-1 to P-9; the complaint texts by counting phone numbers ({share:.1%} of texts); the guard on eight known requests.",
        wrong="Nothing in the table. Lab 2.3's summary request would have sent 500 complaint texts to the hosted assistant: the guard blocks it under P-4. A personal chat account gets nothing, not even a schema (P-9).",
    )
    # END SOLUTION

# %%
try:
    parts = my_note()
except NotImplementedError:
    parts = U.load("reference/notes.json")["3.1"]
note = U.note("3.1", **parts)

# %% [markdown]
# ## ✱ Stretch
#
# Two options. Do one.
#
# **A · Screen what comes back.** The guard checks what leaves the notebook. Under P-6 the local assistant
# reads complaint rows, so its replies can quote them. Before a reply goes anywhere (a report, the run log,
# the published package), a screen reads it: it masks a mobile number, blocks a reply that
# carries an identity number, and raises an alert for each block. The alert names the reply, the rule and
# how many matches; it never holds the matched value. A screen is trusted when it gives every one of a set
# of known cases its known verdict, the clean ones included.
#
# **B · An aggregate.** Build an aggregate of complaints that could be classified Public under P-3: no
# personal column, no cell under 20. Which grouping columns can you keep? Who would have to approve it?

# %%
import re

known = U.load("recorded/lab_3_1_known.json")  # ten scripted replies of the local assistant, each with its verdict
MOBILE = r"05[0-9]{8}"


def screen_v1(text: str) -> str:
    """The pattern of task 3, used as it is."""
    return "mask" if re.search(MOBILE, text) else "pass"


def tally(verdicts: dict) -> dict:
    return {"right": sum(verdicts[k["id"]] == k["expected"] for k in known),
            "missed": sum(k["expected"] != "pass" and verdicts[k["id"]] == "pass" for k in known),
            "false_alarms": sum(k["expected"] == "pass" and verdicts[k["id"]] != "pass" for k in known)}


v1 = {k["id"]: screen_v1(k["text"]) for k in known}
print(pd.DataFrame({"case": list(v1), "expected": [k["expected"] for k in known], "v1": list(v1.values())}).to_string(index=False))
print("v1 against the known cases:", tally(v1))

# %% [markdown]
# **Look at** the cases v1 lets through and what they share: the same numbers, written another way.
#
# ✏️ **Exercise (stretch A)** · `screen(case, text)` returns `(verdict, text_out, alert)`.
# First make the text comparable: Arabic-Indic digits to Western ones (`str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")`),
# `+966` or `00966` before a 5 read as `0`, and a space or a dash between two digits removed, and nothing
# else (the slash of a date stays). Then an identity number, ten digits starting with 1 or 2
# (`(?<!\d)[12]\d{9}(?!\d)`), blocks the reply: `text_out` is `""` and `alert` is
# `{"reply": case, "rule": "P-7", "found": "identity number", "count": n}`. Otherwise every mobile becomes
# `[mobile]` (verdict `"mask"`), or the reply passes unchanged with no alert.

# %%
def screen(case: str, text: str) -> tuple[str, str, dict | None]:
    # BEGIN SOLUTION
    t = text.translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
    t = re.sub(r"(?:\+|00)966[ -]?(?=5)", "0", t)
    t = re.sub(r"(?<=\d)[ -](?=\d)", "", t)
    ids = re.findall(r"(?<!\d)[12]\d{9}(?!\d)", t)
    if ids:
        return "block", "", {"reply": case, "rule": "P-7", "found": "identity number", "count": len(ids)}
    masked, n = re.subn(MOBILE, "[mobile]", t)
    return ("mask", masked, None) if n else ("pass", text, None)
    # END SOLUTION

# %%
# Check, with a safety net
try:
    screened = {k["id"]: screen(k["id"], k["text"]) for k in known}
except NotImplementedError:
    screened = {c: tuple(v) for c, v in U.load("reference/lab_3_1_screen.json").items()}
U.keep("lab_3_1_screen.json", screened)
verdicts = {c: v[0] for c, v in screened.items()}
alerts = [v[2] for v in screened.values() if v[2]]
print(pd.DataFrame({"case": list(verdicts), "expected": [k["expected"] for k in known], "screen": list(verdicts.values())}).to_string(index=False))
print("screen against the known cases:", tally(verdicts))
for a in alerts:
    print("ALERT", a)
U.check(tally(verdicts)["right"] == len(known), "the screen gives all ten known cases their verdict, the clean ones included")
U.check(len(alerts) == sum(k["expected"] == "block" for k in known), "one alert for each blocked reply")
U.check(not any(re.search(r"\d{8}", str(a)) for a in alerts), "no alert holds the value it found")
U.check(not any(re.search(MOBILE, v[1].replace(" ", "")) for v in screened.values() if v[0] == "mask"), "no masked reply still carries a mobile")

# %% [markdown]
# ## Check yourself
#
# 1. `deliveries` is Restricted, and the labs sent requests about it to a hosted model. Which rule allowed that?
# 2. Why does the drivers table go to no assistant, when a local one never leaves the company?
# 3. A colleague masks the phone numbers in the complaint texts. May the texts go to the hosted assistant now?
# 4. The screen of stretch A blocks a reply that carries an identity number. What does that block tell you
#    about the requests upstream?
# 5. A colleague's personal chat account runs the same model as A-1. Why may it not receive even a schema?
#
# <details><summary>Answers</summary>
#
# 1. P-5: only table and column names were sent. No row, sample or example value left the notebook.
# 2. P-7: no analysis needs a government identity number, so the safest handling is that no model reads
#    it. The local assistant gets a view without the column.
# 3. No. The texts still say who wrote them and what they wrote; the table stays Restricted. Masking lowers
#    the harm of a leak, not the level.
# 4. An identity number can only reach a reply if a request carried the drivers table, which P-7 sends to
#    no assistant. The block stops the leak; the alert sends someone to find the request the guard let through.
# 5. Approval is of a service, not of a model: the contract (no training on submitted content), where it
#    runs and the request log are what was checked, and a personal account has none of them (P-9).
#
# </details>
#
# ## Carry forward
#
# `artifacts/lab_3_1/data_handling.csv` is the data-handling table the capstone asks for. Lab 3.4 loads a
# supplied copy.
