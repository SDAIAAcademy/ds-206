---
course: "Analysis with AI Assistants: Delegate, Verify, Reproduce"
code: "DS-206"
version: "2027.4.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-206/slides/day3.html"
---

# Analysis with AI Assistants: Delegate, Verify, Reproduce

## Day 3: Reproduce and disclose

Which table may reach which assistant, what a rerun needs from a log, and what a report says about the assistance

#### [day3#title] Reproduce and disclose

*SDAIA Academy · Analysis with AI Assistants: Delegate, Verify, Reproduce*

Day 3: Which table may reach which assistant, what a rerun needs from a log, and what a report says about the assistance

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-206

#### [day3#agenda] Reproduce and disclose

*Today*

- **Session 1 · Approved assistants for confidential data**: The owner sets a table's level; the register of approved assistants and the policy decide which assistant may see it, if any
- **Session 2 · Frozen inputs and run logs**: A rerun needs the request, context, model, parameters, code, metrics and the inputs frozen under a checksum
- **Session 3 · The peer rerun**: Reproducible: a peer reaches the headline numbers from the package alone, with every path relative and every column defined
- **Session 4 · Disclosing assistance**: A report says which steps were assisted, by what, on which data, how they were verified and who answers for the numbers

#### [day3#check-day2-review] Which check finds which error?

*Review · Day 2*

**Question:** An assisted query reports 91% on time for City C3 in September. Its last line filters `created_at BETWEEN '2026-09-01' AND '2026-09-30'`. Which check shows what that filter did?

- A. An anti-join of the September scope against the query's rows
- B. Rows against distinct parcels after each join
- C. Running the request five times and comparing
- D. Reading the y axis of the chart

### Session 1: Approved assistants for confidential data

#### [day3#s1] Approved assistants for confidential data

*Session 1*

- Check an assistant against the organisation's register before it receives anything
- Route each table, at the level its owner set, to an approved assistant or to none
- Enforce the routing with a guard tested on requests whose verdict is known

Course map: Day 3 of 3, session 1 of 4

#### [day3#approved-assistants] Which assistant may see which table?

*Before any request*

> **Recap.** Each table's owner gives it a classification level, a decision about handling made once: Public, Restricted, Secret or Top Secret.

An approved assistant is a service the company's register clears for a level, after checking where it runs and what it keeps.

| Register | Runs on | Rows up to |
| --- | --- | --- |
| A-1 hosted, under contract | the provider, in the Kingdom | Public |
| A-2 local | The courier company's machines | Restricted |
| Anything else | unknown | *nothing, not even column names* |

> **Approval is of a service, not a model.** The same model under a personal account is not A-1.

#### [day3#the-data-handling-table] Ten items: A-1, A-2 or no assistant

*One analyst's routing*

> **Recap.** Personal data is anything that can identify a person, directly or not.

| Item | Level | Personal | Rows to | Item | Level | Personal | Rows to |
| --- | --- | --- | --- | --- | --- | --- | --- |
| hubs | Public | no | A-1 | deliveries | Restricted | yes | A-2 |
| customers | Restricted | yes | A-2 | scans | Restricted | yes | A-2 |
| drivers | Restricted | yes | none | complaints | Restricted | yes | A-2 |
| driver_shifts | Restricted | yes | A-2 | on-time by city and month | Public | no | A-1 |
| route_plans | Restricted | no | A-2 | complaints by district | Restricted | yes | A-2 |

#### [day3#schema-is-not-rows] The assistant wrote code about data it never saw

*What leaves the notebook*

- **What left the notebook in every lab.**
  - The request
  - The context file
  - The schema: table and column names with their types
- **What sends rows unnoticed.**
  - "Here are the first five rows, what is wrong?"
  - An error message that quotes a value
  - An example in the context file
  - An agent that runs queries and reads the output

> **An agent with a database connection reads rows by design:** for Restricted tables it is A-2, or has no connection.

#### [day3#free-text-carries-people] How many complaint texts carry a phone number?

*Text written by customers*

- **31.5%** of 20,000 complaint texts contain a mobile number: about 6,300
- **155** of them in the 500 texts that the summary of Lab 2.3 read

- A pattern finds numbers. **No pattern lists every name.**
- Masking, hiding a value behind a placeholder, lowers the harm of a leak, not the table's level.
- Texts written by customers stay with **A-2**, or are read by people.

#### [day3#a-guard-before-every-request] A guard runs before every request, tested on known verdicts

*From document to code*

```python
# file: Lab 3.1 · guard
def guard(tables, tool, what):
    if tool not in register:
        raise PermissionError("P-9")
    if what == "schema":
        return True                        # P-5
    for t in tables:
        if DEST[t] == "neither":
            raise PermissionError(f"P-7: {t}")
        if register[tool]["kind"] == "hosted" \
                and DEST[t] != "hosted":
            raise PermissionError(f"P-4: {t}")
    return True
```

| Known request | Verdict |
| --- | --- |
| Schema of deliveries, to A-1 | allowed |
| Rows of complaints, to A-1 | *blocked, P-4* |
| Rows of complaints, to A-2 | allowed |
| Rows of drivers, to A-2 | *blocked, P-7* |
| Schema, to a personal chat account | *blocked, P-9* |

#### [day3#check-destination] What may each assistant receive?

*Checkpoint*

**Question:** You want an assistant to help explain why split-shift drivers have more failed deliveries. Under the courier company's policy and register, what may you send, and where?

- A. Rows of driver_shifts, since driver_id is not a name
- B. Twenty sample rows of deliveries joined to shifts
- C. The schema of both tables, to your personal account of the same model
- D. The schema of both tables to A-1, and an aggregate its owner classified Public

#### [day3#lab-3-1] Approved assistants, routed and guarded

Lab 3.1 · 25 min

Route ten tables and aggregates to an approved hosted assistant, an approved local one or none, prove one decision on the data and enforce all of them with a guard tested on known requests.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D3_1_which_data_where.ipynb)

- [ ] Read the register of approved assistants and the table catalogue (5 min)
- [ ] Route each table to an approved assistant, or to none (7 min)
- [ ] Find the personal data in the complaint texts (4 min)
- [ ] Write the guard and test it on known requests (5 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Screen the local assistant's replies on ten known cases, or build a Public aggregate of complaints

### Session 2: Frozen inputs and run logs

#### [day3#s2] Frozen inputs and run logs

*Session 2*

- List what a log record must hold for a step to be rerun
- Freeze a step's inputs to files and reference each by its checksum
- Rerun a logged step from the log line and the frozen files alone

Course map: Day 3 of 3, session 2 of 4

#### [day3#what-a-rerun-needs] A rerun needs nine things from every assisted step

*What a rerun needs*

| Field | Why a peer needs it | Field | Why a peer needs it |
| --- | --- | --- | --- |
| **step** | Matches it to a number in the report | **code** | What is rerun |
| **request** | Word for word: what was asked | **data** | Each frozen input: a copy saved once, never edited |
| **context** | The context file's version in force | **metrics** | What the step produced then |
| **model** | Name and version: services change | **verified by** | The check, or its absence |
| **parameters** | Temperature, a seed if supported |  |  |

> Together they make the run log, **written by the notebook as each step runs.**

#### [day3#a-log-that-cannot-be-rerun] Each line made sense on the day it was written

*A log from a normal week*

| Step | What the log says | What a rerun lacks |
| --- | --- | --- |
| monthly_rate | A request, a query, "the notebook assistant" | Parameters, context, the data, any check |
| by_city | The request is "same but by city" | The code, context, the data; verified by "looked right" |
| chart | The code is "see notebook cell 14" | Request, context, parameters, data, metrics, check |

> **"Same but by city" means something only inside one conversation.** A log line stands alone.

#### [day3#freeze-the-inputs] Freeze the inputs, and name each file by its bytes

*Was it this data?*

```python
# file: Lab 3.2 · freeze
def freeze(tables, folder):
    out = {}
    for t in tables:
        path = folder / "inputs" / f"{t}.parquet"
        con.sql(f"COPY (SELECT * FROM {t} ORDER BY 1)"
                f" TO '{path.as_posix()}' (FORMAT parquet)")
        out[t] = {"file": f"inputs/{t}.parquet",
                  "sha256": sha256(path.read_bytes())[:16]}
    return out
```

A checksum, or fingerprint, is a short code computed from the data: change one value and it changes.

| The peer's rerun | Checksum | So |
| --- | --- | --- |
| Same number | same | The step repeats |
| Another number | same | The code or the environment differs |
| Does not start | different | Not the data the step ran on |

#### [day3#one-log-record] One line per step, complete on its own

*One record*

```json
// file: run_log.jsonl · one line, shown on several
{"step": "monthly_rate",
 "request": "Follow the brief below. Do step 2: the monthly on-time rate.",
 "context_sha": "a699f7c0c555",
 "model": "google/gemma-4-31b-it:free",
 "settings": {"temperature": 0.7},
 "code": "result = con.sql(\"\"\"SELECT strftime(d.created_at, '%Y-%m') AS month, ...",
 "data": {"deliveries": {"file": "inputs/deliveries.parquet", "rows": 500000, "sha256": "8b454d4a0d8ee18c"},
          "customers": {"file": "inputs/customers.parquet", "rows": 3005, "sha256": "bd32d5424335cb71"}},
 "headline": {"on_time_rate": 0.7942},
 "verified_by": "three acceptance checks passed (3 of 3): total, months, rates"}
```

#### [day3#rerun-from-the-line-alone] Prove the log by rerunning from the line and the frozen files alone

*The test of a log*

1. **1 · Read the line** back from the file, not from memory
2. **2 · Open the inputs** checksums first, or stop
3. **3 · Run its code** on the frozen files
4. **4 · Compare metrics** 0.7942 and 0.7942

> **You are your own first peer:** if you cannot rerun your step from its line today, nobody will next month.

#### [day3#a-log-is-published] A log must be safe to publish

*The log leaves with the package*

- **In the log.**
  - Requests and replies, as sent
  - Code
  - Input checksums and metrics
  - What was sent: "schema only"
- **Never in the log.**
  - Rows or example values of Restricted data
  - Keys and tokens
  - A transcript in which a row was pasted
  - Outputs that print personal data

> **The capstone repository is public,** transcripts included.

#### [day3#check-log] What does this log line lack?

*Checkpoint*

**Question:** A log line holds the step name, the full request, the model, temperature 0.2, the code and the metrics. The step read the live deliveries table. A month later a peer reruns the code and gets a different number. What can the peer not decide?

- A. Whether the model's settings were the same
- B. Whether the data changed or the computation did
- C. Whether the request was the one the report describes
- D. Whether the right code was rerun

#### [day3#lab-3-2] Frozen inputs and a run log

Lab 3.2 · 25 min

Freeze the inputs of one assisted step to files named by checksum, log its request, parameters, code and metrics, and rerun it from the log alone.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D3_2_run_log.ipynb)

- [ ] Read an incomplete log and list what a rerun lacks (4 min)
- [ ] Freeze the inputs and write the log record (10 min)
- [ ] Run one analysis through the logger and rerun it from the frozen files (7 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Change one row of a frozen file and show that the rerun refuses to start

### Session 3: The peer rerun

#### [day3#s3] The peer rerun

*Session 3*

- Rerun a package from its log without asking its author
- Classify each headline number as matched, drifted from the README or without a step
- Find the paths and undefined columns that stop a rerun on another computer

Course map: Day 3 of 3, session 3 of 4

#### [day3#reproduced-means] Reproduced: a peer reaches the headline numbers from the package alone

*A definition*

- **A peer.** Someone who did not do the work or share your notebook.
- **The headline numbers.** Those in the README and report: what a reader will quote.
- **From the package alone.** The log, the code and the data. No question to the author, no "run cell 14 first".

> **Reproduced is not correct.** A rerun shows where the numbers come from; verification notes argue they are right.

#### [day3#anatomy-of-a-package] The package of an assisted analysis

*What is in the repository*

| File | Holds | From |
| --- | --- | --- |
| `README.md` | The question, the headline numbers, what the assistant did | Today |
| `brief.md`, `AGENTS.md` | What was delegated and under which rules | Day 1 |
| `run_log.jsonl`, `transcripts/` | Every assisted step; the conversations | Today |
| `inputs/`, `config.json` | Frozen inputs and where each one is | Today |
| `data_dictionary.md` | Meaning and unit of each column the code reads | Today |
| `headline.json` | Each headline number with its step and key | Today |
| `notes.md`, `variability.md` | Verification notes; five runs of one request | Day 2 |
| `data_handling.md`, `rerun_log.md` | Each table's assistant; the peer's rerun | Today |

#### [day3#three-outcomes-for-a-number] Every headline number ends in one of three states

*Tracing*

- **Matched.** A logged step produces it, and the rerun gives the same value.
- **Drifted.** A logged step claims to produce it, and the rerun gives another value. The text and the code have parted.
- **No step.** Nothing in the log produces it: it was typed, copied or computed elsewhere.

> **Trace each quoted number back** to the log line that made it.

#### [day3#the-rerun-of-the-c1-package] Which README numbers does the rerun reach?

*Tracing the README*

| Headline number in the README | Claimed | Rerun | Status |
| --- | --- | --- | --- |
| City C1 on-time rate, third quarter of 2026 | 72.26% | 72.26% | matched |
| City C1 on-time rate, second quarter of 2026 | 79.67% | 79.67% | matched |
| On-time rate on long routes, July to September | 68.41% | 68.05% | *drifted* |
| Late complaints from City C1 per month since July | 144 |  | *no step* |

> **All three logged steps reran to their logged values, on matching fingerprints.** Still not reproduced: readers quote the README.

#### [day3#numbers-in-text-come-from-the-log] Numbers in the README are written by the log, not typed

*Preventing README drift*

```json
// file: headline.json · one entry
{"name": "On-time rate on long routes",
 "value": 0.6805,
 "step": "long_short",
 "key": "long"}
```

- Each headline number names its **step** and **key**; one with no step cannot be entered.
- The README table is generated from this file.
- A changed query changes the README with it.

> **Drift is a process problem.** Remove the typing and the drift goes with it.

#### [day3#paths-relative-to-the-package] A path must work on the peer's computer, not only on yours

*Paths*

| Input | Path in the package | On the peer's computer |
| --- | --- | --- |
| deliveries | `D:/ops-share/courier/exports/…` | *fails: a drive on the author's machine* |
| customers | `inputs/customers_2026-10-12.parquet` | opens |
| route_plans | `../../shared/route_plans_….parquet` | *fails: outside the package* |

A path from the root of a drive is an absolute path; a relative path starts from a folder, here the package's top folder.

> **Every path is relative to the package and stays inside it.** Only a fresh copy finds it.

#### [day3#a-dictionary-for-every-column] Define every column the logged code reads

*Column meanings*

| Column the code reads | The dictionary says |
| --- | --- |
| `delivered_at` | local time (UTC+3) |
| `promised_by` | *no unit* |
| `segment` | TEST is excluded from every rate |
| `planned_stops` | *no entry* |

- A data dictionary gives each column its meaning and unit, or its allowed values.
- `promised_by`: local time or UTC? Lab 2.1's question.
- `planned_stops` decides a long route, more than 60. No file says so.

#### [day3#check-rerun] Is this package reproduced?

*Checkpoint*

**Question:** A peer reruns a package. Every logged step runs and gives its logged headline. The README's main number, 18.2%, appears in no step's headline; the nearest is 18.9%. What does the rerun log say?

- A. Reproduced: all steps rerun to their logged values
- B. Reproduced within tolerance: 18.2% and 18.9% are close
- C. Not reproduced: the main number does not come from any logged step
- D. Reproduced after the peer corrected the README to 18.9%

#### [day3#lab-3-3] Rerun a supplied package

Lab 3.3 · 25 min

Rerun a supplied package from its logs, check that the numbers match its README, and check its paths and data dictionary.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D3_3_peer_rerun.ipynb)

- [ ] Read the package's README and its log (3 min)
- [ ] Rerun every logged step on your data (6 min)
- [ ] Compare with the claimed numbers and trace each one (7 min)
- [ ] Check the paths and the data dictionary (5 min)
- [ ] Write the rerun log as the note (4 min)
- [ ] ✱ Stretch: Write the missing step and log it so the package passes

### Session 4: Disclosing assistance

#### [day3#s4] Disclosing assistance

*Session 4*

- Derive the assisted steps of an analysis from its log
- Write a method and disclosure paragraph that the log supports
- Choose a capstone question and route its tables before starting

Course map: Day 3 of 3, session 4 of 4

#### [day3#why-a-report-says-so] What does a reader need to know about the assistant's part?

*Saying what the assistant did*

- Which numbers did an assistant touch? What was it shown?
- How was each one checked, and which were not? Who answers for them?
- The report's disclosure answers these, so readers know how far to trust each part.

- **For government entities.** National guidelines ask them to be open about content made with generative AI.
- **For anyone who writes code with it.** Guidelines for the public advise marking generated code, and verifying it.

#### [day3#five-parts-of-a-disclosure] Five things, in one paragraph

*What it states*

| Part | The question it answers | From |
| --- | --- | --- |
| **Tool** | Which assistant, which model, which settings? | The log |
| **Steps** | What did it draft or produce? | The log |
| **Data seen** | Schema, aggregates or rows, and of what level? | The data-handling table |
| **Verification** | How was each step checked? Which was not? | The verification notes |
| **Accountability** | Who decided, and who signs? | You |

> **Four of the five come from files you have.**

#### [day3#the-draft-against-the-log] Where does this draft fail?

*A draft to check*

**The draft (weak example):** AI tools were used for minor formatting in this analysis. All numbers were verified by the analyst.

- Names no assistant and no model
- Names no step
- Does not say what the assistant saw
- Does not say who is accountable
- Calls assistance on headline numbers "minor"
- Claims all numbers verified: the chart step has no check

> **The second sentence is false, and the log proves it.**

#### [day3#a-paragraph-the-log-supports] A paragraph the log supports

*The reference paragraph*

Prompt for Method and disclosure:

```text
Three steps of this analysis were drafted by an AI coding assistant (recorded-assistant-1, temperature 0.2):
the quarterly on-time rate for City C1, the comparison of long and short routes, and the weekly chart.
The assistant was shown table and column names only; no rows and no personal data left the notebook.
The quarterly rate was recomputed in SQL without the assistant and reconciled; the route comparison was checked with row counts, an anti-join and a stated denominator. The weekly chart was not independently verified and is illustrative.
The definition of on time, the reading of the results and the recommendation are the analyst's, who is accountable for every number in this report.
```

#### [day3#an-unverified-step-has-two-honest-options] An unverified step has two honest options

*When the log shows a gap*

- **Verify it before the report goes out.** Recompute the series, read the encodings, write the note. Fifteen minutes for a chart.
- **Say that it was not verified.** Name the step and say how to read it: illustrative, not a source for numbers.

> **There is no third option.** Leaving the step out, or folding it into "all numbers were verified", is what the defence looks for.

#### [day3#choosing-the-capstone-question] Choose a question you can verify in two hours

*Tomorrow*

1. Cash on delivery and second attempts, by city
2. Split shifts and failed deliveries
3. Express against standard, each on its own cut-off
4. Complaint categories after late and after on-time parcels
5. Replanned routes against routes planned once
6. Failed and returned parcels by merchant segment

- **Before you choose.** Which tables, and which assistant may see them? One rate, out of what?
- **Smaller and verified.** beats larger and unchecked. Verification is 30 of 100.

#### [day3#check-disclosure] Which disclosure is honest?

*Checkpoint*

**Question:** A log shows two assisted steps: a rate that was recomputed by hand, and a summary of complaint categories that was not checked. Which sentence belongs in the report?

- A. The rate was recomputed without the assistant; the summary was not verified and is indicative
- B. All assisted results were verified by the analyst
- C. AI assistance was used in parts of this analysis
- D. The rate was drafted by an assistant and recomputed by hand

#### [day3#lab-3-4] Method, disclosure and the capstone question

Lab 3.4 · 25 min

Write the method and disclosure paragraph from the log, test it against the log, and choose the capstone question.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D3_4_disclosure.ipynb)

- [ ] List the assisted steps from the log (5 min)
- [ ] Write the method and disclosure paragraph (8 min)
- [ ] Test the paragraph against the log; write the note (5 min)
- [ ] Choose the capstone question and route its tables (7 min)
- [ ] ✱ Stretch: Rewrite the paragraph in Arabic for an Arabic report

#### [day3#wrap-up] Leave behind what a colleague needs to stand where you stood

*Day 3 recap*

- **Route first:** the owner sets the level, the register names the assistant, a guard enforces both.
- **Freeze and log:** inputs by checksum; request, model, parameters, code, metrics, check.

- **Reproduced:** a peer reaches the README's numbers from the package alone.
- **Disclose** the tool, the steps, the data seen, the checks and who signs.

> **Delegate, verify, reproduce.** The assistant drafts; you own what you sign.

#### [day3#next] Two hours to build the package, eight minutes to defend it

*Tomorrow · Capstone*

Start from labs/capstone. Brief, delegate, verify, repeat five times, log, disclose. A peer reruns your package. In the defence, with the assistant closed, you recompute a headline number the assessor picks.
