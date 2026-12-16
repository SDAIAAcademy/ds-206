---
course: "Analysis with AI Assistants: Delegate, Verify, Reproduce"
code: "DS-206"
version: "2027.4.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-206/"
---

# Analysis with AI Assistants: Delegate, Verify, Reproduce

Delegate analysis steps to an assistant, prove every number another way, and hand over work a peer can rerun

Participants analyse data with a coding assistant or agent in a notebook and stay accountable for every number. For a fictional courier company they decide which steps to delegate, brief the assistant with acceptance checks, prove results by recomputing key numbers another way, measure how answers vary between runs, decide which data may go to which assistant, and package an analysis that a peer reruns from logged prompts, code and data.

- **Audience:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.
- **Prerequisites:** FN-101 Python for Data and AI Work; FN-104 SQL and Data Wrangling; FN-106 Responsible Data and AI Practice in the Kingdom; Writes SQL joins and dataframe group-bys without assistance; Has completed one analysis end to end, from raw table to chart; Setup: a laptop with uv, or Google Colab. A key for a free hosted model (OpenRouter by default) is optional: every lab also runs on recorded replies. Nothing downloads a model. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A fictional courier company: The case organisation is a fictional courier company in four Saudi cities (City C1 to City C4) whose operations director asks why late deliveries jumped in April and which city to fix first. Participants answer with a coding assistant in the notebook, on 500,000 synthetic deliveries over a year with attempt scans, driver shifts, route plans and 20,000 complaint texts in Arabic and English. The data is generated with a fixed seed and carries planted traps: a changed on-time definition, duplicated scans, UTC scan times, test shipments, plan versions that fan out a join, and a complaint export sorted so that a sample misstates one city and one language.

## Outcomes

- LO1 (Awareness): Identify which analysis steps suit delegation and which need the analyst's own judgement, with a reason for each and the checking time each delegated step needs, given a ten-step plan for the courier's late-delivery question
- LO2 (Applied): Prepare a delegation brief stating question, data, definitions, constraints and acceptance checks before the assistant runs, given the operations director's request and the delivery tables
- LO3 (Applied): Test assisted analyses by running their code on cases with known results, recomputing headline numbers another way and checking joins, filters, denominators and chart encodings, given three assisted analyses with seeded errors
- LO4 (Applied): Measure run-to-run variability by repeating one request five times and comparing code, numbers and conclusions, given a fixed prompt, dataset and model settings
- LO5 (Applied): Route each table of an analysis to an approved local assistant, an approved hosted assistant or none, and enforce the routing before any request leaves, given the owners' classification levels, the register of approved assistants and the organisation's assistant policy
- LO6 (Performance): Deliver an assisted analysis package that another analyst can rerun and audit from logged prompts, parameters, code, metrics, frozen inputs referenced by checksum, relative paths, a data dictionary and verification notes, given a new question and a two-hour budget

## Day 1: Delegate with intent

What an assistant decides for you when you do not, which steps to hand over, and how to brief them

#### [day1#title] Delegate with intent

*SDAIA Academy · Analysis with AI Assistants: Delegate, Verify, Reproduce*

Day 1: What an assistant decides for you when you do not, which steps to hand over, and how to brief them

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-206

#### [day1#agenda] Delegate with intent

*Today*

- **Session 1 · What assistants get wrong in analysis**: Assisted analysis fails quietly: the code runs, and the choices nobody stated decide the number
- **Session 2 · Delegate, assist or keep**: Three questions sort the steps of a plan: is it cheap to check, is judgement the product, are the stakes high
- **Session 3 · The delegation brief**: A brief states the question, the data, the definitions, the constraints and the checks before the assistant runs
- **Session 4 · Context files for a project**: A context file carries what holds for every request in a project; it lowers the number of errors and finds none

#### [day1#course-map] The course at a glance

*Analysis with AI Assistants: Delegate, Verify, Reproduce*

### Session 1: What assistants get wrong in analysis

#### [day1#s1] What assistants get wrong in analysis

*Session 1*

- Name the five places where an assisted analysis goes wrong without an error
- List the assumptions in an assistant's code, line by line
- Test an assumption by changing it and reading how far the number moves

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] Three ideas this course takes as known

*A refresher*

- The grain of a table is what one row stands for; every count and average rests on it.
- When a join key repeats on one side, one row becomes several: a fan-out.
- Stored times are often in Coordinated Universal Time (UTC), three hours behind Saudi local time.

#### [day1#it-ran-is-all-you-know] The code ran. That is all you know

*The case*

**Analyst:** What is our on-time delivery rate?

**Assistant (weak example):** Your on-time delivery rate is 85.3%. I joined deliveries to their delivery scans and averaged the on-time flag.

**79.4%** the rate under the courier company's own written definition

- **No error was raised.** Valid SQL, a number between 0 and 1, a confident sentence. Six points from the answer.

#### [day1#five-quiet-places] An analysis goes wrong quietly in five places

*Where to look*

| Place | The silent choice | At the courier company |
| --- | --- | --- |
| **Definition** | What the measure means | The on-time rule changed on 1 April 2026; the system flag follows whichever was in force |
| **Grain** | What one row is, after each join | A scan can be uploaded twice; a route has several plan versions |
| **Filter** | Which rows left, and why | Test shipments, cancelled orders, the last day of a period |
| **Denominator** | Out of what | Delivered parcels, or every parcel that left a hub? |
| **Time** | Which clock, which calendar | Scan times are UTC, promises are local: three hours apart |

#### [day1#one-question-six-numbers] One question, six numbers

*Six readings*

D-1 is the on-time rule before 1 April 2026; D-2 is the rule since.

| Item | Value |
| --- | --- |
| D-1 all year, delivered only | 89.2% |
| The reply: flag, joined to scans | 85.3% |
| Flag, one row per parcel | 83.9% |
| Flag, tests removed | 83.8% |
| D-2 all year, delivered only | 81.9% |
| D-2 all year, dispatched | 79.4% |

> **Every row runs, 9.7 points apart.** Each is "the on-time rate" under some reading. Only the last follows the written definition.

#### [day1#april-jump-is-the-ruler] What made the April jump?

*The director's question, first look*

| On-time rate | March 2026 | April 2026 |
| --- | --- | --- |
| Dashboard tile (system flag) | 89.4% | 80.0% |
| D-2 applied to both months | 79.9% | 79.8% |

- **What changed on 1 April.** On time now means by the promised hour, and a parcel never delivered counts as late.
- **What an assistant sees.** A column named `on_time_flag`. Nothing in its name says it holds two rules.

#### [day1#agents-on-analysis-benchmarks] Where do assistants fail most on analysis?

*Beyond one case*

An assistant that runs its own code, reads the output and goes on alone is an agent.

**14.55%** accuracy of the best agent on DABstep's hardest tasks, from over 450 multi-step analysis tasks of a financial analytics platform

- **BLADE, 12 research datasets.** Compared with expert analysts, the models tested were "often limited to basic analyses".
- **What the hard tasks share.** Several steps, documentation that must be read, and one precise answer.

#### [day1#read-the-code-as-choices] Read the reply as a list of choices, not as an answer

*A reading method*

1. **1 · The measure** Which column or expression is averaged or counted?
2. **2 · Each join** What is one row before it, and after it?
3. **3 · Each filter** Which rows left? Which should have left and stayed?
4. **4 · The pool** Which periods and groups are folded into one number?

> **Then test.** Change one choice and rerun: a choice that moves the number is an assumption to state.

#### [day1#check-it-ran] What do you know when the reply runs?

*Checkpoint*

**Question:** The assistant returns a query for "share of parcels with a second delivery attempt". It runs without error and prints 0.11. What has been established?

- A. That 11% is about right, since the value is plausible
- B. That the query is valid SQL on these tables
- C. That the denominator is dispatched parcels
- D. That a second run would print 0.11 again

#### [day1#lab-1-1] One line in, six assumptions out

Lab 1.1 · 25 min

Give an assistant a one-line request; list every assumption it made, then test three of them with one query each.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D1_1_one_line_request.ipynb)

- [ ] Send the one-line request and run the reply (5 min)
- [ ] List every assumption in the reply's code (8 min)
- [ ] Test three assumptions with one query each (8 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Send the same line to your own assistant and compare its assumptions

### Session 2: Delegate, assist or keep

#### [day1#s2] Delegate, assist or keep

*Session 2*

- Distinguish delegating a step, being assisted on it and keeping it
- Sort the steps of an analysis plan with a reason for each
- Plan the checking time that assisted drafts need against the time available

Course map: Day 1 of 3, session 2 of 4

#### [day1#three-modes] Each step of a plan goes one of three ways

*Sharing the work*

- **Delegate.** The assistant does the step. You check the result with a light check: a count, the axes, a diff. **Profile the tables.**
- **Assist.** The assistant drafts. You do the part that decides the number, or you recompute it another way. **The monthly on-time rate.**
- **Keep.** You do it. The assistant may criticise your draft; it does not decide. **What "late" means this year.**

#### [day1#three-questions-sort] Three questions sort most steps

*A rule of thumb*

1. **Is judgement the product?** A definition, a causal claim, a recommendation. Then keep.
2. **Is the result cheap to check?** A count against the source, a chart you can read.
3. **Are the stakes high?** Would a wrong result reach a decision before anyone noticed?

```python
# file: Lab 1.2 · suggest
def suggest(step):
    if step["judgement_is_the_product"]:
        return "keep"
    if step["cheap_to_check"] and not step["high_stakes"]:
        return "delegate"
    return "assist"
```

> **The rule moves the judgement, it does not remove it.** Someone still decides what is cheap to check and what is high stakes.

#### [day1#ten-steps-sorted] The ten steps of the late-delivery plan, sorted

*One analyst's sort*

| # | Step | Mode | # | Step | Mode |
| --- | --- | --- | --- | --- | --- |
| 1 | Decide what late means | keep | 6 | Join route plans, long against short | assist |
| 2 | Load and profile the tables | delegate | 7 | Cause or coincidence in City C1 | keep |
| 3 | Remove tests and duplicate scans | assist | 8 | Summarise complaint categories | assist |
| 4 | Monthly on-time rate | assist | 9 | Tidy the notebook | delegate |
| 5 | Chart from the checked table | delegate | 10 | Recommend which city first | keep |

#### [day1#skill-formation-evidence] Learning a new library with and without an assistant

*Evidence on learning*

- **52** developers, assigned at random to work with or without one
- **17%** lower quiz score for the assisted group: understanding, code reading, debugging
- **3 of 6** ways of using the assistant kept scores up: asking for explanations, or writing the code yourself

> **The skill that erodes is the one supervision needs:** reading code and finding what is wrong with it, the work of Day 2.

#### [day1#felt-faster-measured-slower] How did AI tools change developers' speed?

*Your own sense of it*

| Item | Value |
| --- | --- |
| Forecast before the tasks | 24% faster |
| Belief after the tasks | 20% faster |
| Measured | 19% slower |

Sixteen experienced open-source developers, 246 tasks in their own projects, each task assigned at random to allow or forbid AI tools (early 2025).

#### [day1#checking-time-is-planned] Plan the checking time before you delegate

*Time to check*

| This week's assisted drafts | Drafts | Minutes each | Minutes |
| --- | --- | --- | --- |
| Profiles and charts: a count, the axes | 8 | 5 | 40 |
| Rates: recomputed another way | 5 | 25 | 125 |
| Text summaries: each claim queried | 3 | 30 | 90 |
| Checks needed, against 3 hours set aside |  |  | 255 |

- The checking you can do in the time you have is your verification capacity: 180 minutes here, 75 short.
- A faster draft does not shorten its check.
- Close the gap honestly: more time, fewer drafts, or say what is unchecked; never by relabelling a step "delegated".

#### [day1#keep-is-not-a-ban] On a kept step the assistant argues; you decide

*Using it on a kept step*

**You:** I will apply D-2 to the whole year. Give me the three strongest objections a board member could raise.

**Assistant (good example):** 1. The dashboard showed D-1 numbers for six months. 2. Staff were measured on D-1 then. 3. D-2 needs the promised hour, which older exports may lack.

- **Ask for objections**, missing cases, a second reading.
- **Do not ask** "which definition should I use?"
- The decision and its reason are written by you, in your words.
- If you cannot defend it without the assistant, it was not kept.

#### [day1#check-which-to-keep] Which step does the analyst keep?

*Checkpoint*

**Question:** The customer care lead asks whether express parcels get more complaints. Four steps follow. Which one is kept?

- A. Counting complaints and parcels per service
- B. Drawing a bar chart of the two rates
- C. Drafting the query for complaints per 1,000 parcels
- D. Deciding whether complaints are counted per parcel or per customer

#### [day1#lab-1-2] Delegate, assist or keep

Lab 1.2 · 25 min

Sort a ten-step plan into delegate, assist or keep, with reasons, and set the checking time the assisted steps need against the time available.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D1_2_delegate_assist_keep.ipynb)

- [ ] Read the plan and the three questions (4 min)
- [ ] Mark the ten steps, with a reason each (8 min)
- [ ] Write the rule as a function and compare (6 min)
- [ ] Plan the checking time against the time you have (4 min)
- [ ] Write the note: the check for each delegated step (3 min)
- [ ] ✱ Stretch: Sort the steps of an analysis you did last month

### Session 3: The delegation brief

#### [day1#s3] The delegation brief

*Session 3*

- Write the five parts of a delegation brief
- Write acceptance checks that a reviewer can apply without asking the author
- Turn a failed check into a precise follow-up request

Course map: Day 1 of 3, session 3 of 4

#### [day1#brief-five-parts] A delegation brief states five things before the assistant runs

*The brief*

Prompt for Notebook assistant:

```text
For the operations director: the monthly on-time rate, October 2025 to September 2026, as a table and one chart.
Use deliveries (one row per parcel) and customers. Month is the month of created_at. Do not join scans.
On time is D-2 for every month: delivered_at at or before promised_by; a dispatched parcel never delivered is late.
One query per step. No test shipments, no cancelled orders. Stop after each step and show its row count.
Twelve rows, 2025-10 to 2026-09. Deliveries sum to the dispatched, non-test parcels. No month moves more than 5 points.
```

Question · Data · Definitions · Constraints · Checks

Its last part, the acceptance checks, says when the result is right.

#### [day1#check-or-wish] An acceptance check names a number, a count or a condition

*The fifth part*

| A wish | A check a reviewer can apply |
| --- | --- |
| The numbers should look reasonable | Every rate is between 0 and 1; no month differs from the one before by more than 5 points |
| Make sure nothing is double counted | The working table has one row per `delivery_id` |
| Cover the whole year | Exactly 12 rows, 2025-10 to 2026-09 |
| Use the right parcels | Deliveries sum to the dispatched, non-test parcels, counted by me |

> **The test of a check.** Could a colleague apply it to the output without asking you a question?

#### [day1#expected-comes-from-you] The expected total comes from your query, never from the reply

*Independence*

```python
# file: Lab 1.3 · check_total
def check_total(result):
    expected = U.one(con, """
        SELECT COUNT(*)
        FROM deliveries d
        JOIN customers c
          ON c.customer_id = d.customer_id
        WHERE c.segment <> 'TEST'
          AND d.status <> 'cancelled'""")
    got = int(result["deliveries"].sum())
    return got == expected, (got, expected)
```

- **A check that cannot fail.** "Ask the assistant to confirm its total" compares the answer with itself.
- **Small, and yours.** Five lines of SQL you wrote and understand are worth more than fifty you read.

#### [day1#small-steps-with-checkpoints] Small steps with a stop after each catch errors early

*Constraints that pay*

1. **Step 1 · Working table** stop: rows, tests removed, cancelled removed
2. **Step 2 · Monthly rate** stop: 12 rows, the total, the range
3. **Step 3 · Chart** stop: axis from zero, rates not counts

- **Stepwise.** An error is found one step after it is made, with one query to read.
- **All at once.** An agent that runs ten steps hands you ten steps of code and one number.

#### [day1#first-reply-fails-one-check] The first reply against its three checks

*The first reply*

| Check | First reply | After one follow-up |
| --- | --- | --- |
| Total equals dispatched parcels | *496,046 against 486,078* | 486,078 |
| Twelve months | pass | pass |
| Rates in range, no 5-point jump | pass | pass |
| Yearly on-time rate | 77.8% | 79.4% |

> **Its sentence was correct.** "Under D-2, without test shipments." The 9,968 cancelled orders in the denominator were visible only to the check.

#### [day1#follow-up-names-the-check] A follow-up names the check, the number it saw and the rule

*When a check fails*

**Vague:** This looks too low. Are you sure? Please double-check everything.

**Assistant (weak example):** You are right to question it. I have reviewed the query and it is correct. The rate is 77.8%.

**Precise:** Check 1 failed: the deliveries add up to more than the dispatched parcels. Cancelled orders are in no rate. Fix step 2.

**Assistant (good example):** I had left cancelled orders in the denominator. They are removed; the total equals the dispatched parcels.

#### [day1#check-acceptance] Which line is an acceptance check?

*Checkpoint*

**Question:** A brief asks for late deliveries per city for the year. Which line can the analytics lead apply to the result without asking the author anything?

- A. Four rows, one per city, and the late counts sum to my own count of late dispatched parcels
- B. Be careful not to double count parcels with several scans
- C. Use one query per step and stop after each step
- D. Have the assistant confirm that its totals are correct

#### [day1#lab-1-3] A brief with acceptance checks

Lab 1.3 · 25 min

Write a brief with acceptance checks for three steps and run it: one check fails, one follow-up fixes it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D1_3_delegation_brief.ipynb)

- [ ] Complete the brief until it has no gaps (8 min)
- [ ] Write three acceptance checks as functions (8 min)
- [ ] Run the brief, apply the checks, follow up once (5 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Add a check that would have caught the flag's two definitions

### Session 4: Context files for a project

#### [day1#s4] Context files for a project

*Session 4*

- Decide what belongs in a project context file and what belongs in a brief
- Write the definitions, checks and prohibitions of an analysis project as rules
- Compare two runs of one brief on code, numbers and checks

Course map: Day 1 of 3, session 4 of 4

#### [day1#context-file-is-a-readme-for-agents] A context file tells every request what the project already knows

*Project context*

- A plain text file in the project that the assistant reads **before every request**.
- One open convention is `AGENTS.md`: "a README for agents".
- Written for software projects; an analysis project needs other sections.

| Section | For an analysis project |
| --- | --- |
| Data | Tables, what one row is, what the assistant may see |
| Definitions | Measures, denominators, exclusions, time |
| Conventions | Engine, style, what a result looks like |
| Checks | What to run and show before answering |
| Do not | Joins and outputs that are never right here |

#### [day1#file-or-brief] The file holds what is true for every request; the brief holds this one

*What goes where*

- **In the context file.**
  - On time is D-2 for every month
  - Cancelled orders and test shipments are in no rate
  - Scan times are UTC
  - Never join scans to count parcels
- **In the brief.**
  - The director's question and her deadline
  - The steps of this task
  - The acceptance checks of this result
  - What to stop and show

> **Neither holds rows or secrets.** A context file is sent with every request, to whatever model is configured.

#### [day1#rules-not-essays] Write rules a reply can be held to, not explanations

*How to write it*

```markdown
<!-- file: AGENTS.md · Lab 1.4 -->
## Definitions
- On time is D-2 for every month:
  delivered_at <= promised_by.
- A dispatched parcel never delivered is late.
- Never use on_time_flag across months.
- Denominator: dispatched parcels
  (delivered, failed or returned).
- A parcel belongs to the month of created_at.

## Do not
- Do not join scans to count parcels.
```

- One fact per line, in the words of the columns.
- Each line can be checked against a reply.
- Short: long files are followed less well, and every request carries them.
- It has an owner and a date, like any definition.

#### [day1#same-brief-two-runs] One short brief, with and without the file

*What the file changed*

| "Monthly on-time rate for the operations director, whole year." | Yearly rate | Off by | Checks passed |
| --- | --- | --- | --- |
| Without the context file | 86.7% | 7.3 points | 2 of 3 |
| With the context file | 81.9% | 2.5 points | 2 of 3 |
| Written definition, recomputed | 79.4% | 0 | 3 of 3 |

- **Without.** UTC scan times against local promises, test shipments kept, a join to scans.
- **With.** All of that fixed. One rule of the file ignored: delivered parcels only.

#### [day1#context-is-not-verification] A context file lowers the number of errors. It finds none

*The limit*

- **What it did.** Three of four errors did not happen. That is real, and cheap.
- **What it cannot do.** Tell you whether a given reply followed it. The file stated the denominator rule; the reply broke it.

> **Close the loop.** Every error that verification finds becomes a line in the file, or a check in the brief, or both. The file is the project's memory of its own mistakes.

#### [day1#check-context-file] What does the context file change?

*Checkpoint*

**Question:** Your project's context file states the on-time definition and the denominator. A reply arrives that says it followed both. What do you do with the reply's number?

- A. Report it, since the file was in place and the reply cites it
- B. Add a stricter line to the file, then report the number
- C. Apply the acceptance checks to it, exactly as without the file
- D. Discard it and write the query yourself from the start

#### [day1#lab-1-4] A project context file

Lab 1.4 · 25 min

Add a project context file, rerun a brief and compare the outputs on code, numbers and acceptance checks.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D1_4_context_file.ipynb)

- [ ] Read the starting context file and find its gaps (4 min)
- [ ] Write the three missing sections (8 min)
- [ ] Rerun the brief without and with the file; compare (9 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Add the check the remaining error would fail by name

#### [day1#wrap-up] Decide before the run what you hand over and how you will know

*Day 1 recap*

- **Read for choices.** A reply that runs proves its syntax. Its measure, grain, filters and denominator are choices to list and test.
- **Delegate, assist, keep.** Sort steps by whether you can check them cheaply, whether judgement is the product and what is at stake.
- **Brief and context.** State definitions and acceptance checks first. A context file lowers errors; only a check on the output finds them.

#### [day1#next] Verify: the errors that got through

*Tomorrow · Day 2*

Recompute a headline rate in SQL without the assistant and reconcile the gap, find four seeded errors in an assisted analysis, check a chart and a complaint summary against the data, and run one request five times.

## Day 2: Verify

Recompute the headline another way, count rows around every join, read charts and summaries against the data, and ask twice

#### [day2#title] Verify

*SDAIA Academy · Analysis with AI Assistants: Delegate, Verify, Reproduce*

Day 2: Recompute the headline another way, count rows around every join, read charts and summaries against the data, and ask twice

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-206

#### [day2#agenda] Verify

*Today*

- **Session 1 · Recompute it another way**: A number is verified when a second, independent path reaches it, and every point of the gap has a named cause
- **Session 2 · Joins, filters and denominators**: Most wrong numbers in assisted SQL come from rows that were multiplied, rows that were dropped, and a denominator nobody stated
- **Session 3 · Charts and words**: A chart is a set of encodings and a summary is a list of claims: each one is checked against a query
- **Session 4 · Ask it twice**: The same request gives different code and different numbers on different runs: only conclusions that hold in every run are reported as found

#### [day2#check-day1-review] What was missing from the one-line request?

*Review · Day 1*

**Question:** "What is our on-time delivery rate?" returned 85.3%; the written definition gives 79.4%. Which part of a brief would have prevented most of the gap?

- A. A longer statement of the question
- B. Constraints on the engine and the number of queries
- C. A more capable model
- D. The definitions: which on-time rule, and out of which parcels

### Session 1: Recompute it another way

#### [day2#s1] Recompute it another way

*Session 1*

- Test an assistant's code on a small case whose answer you worked out by hand
- Recompute a headline rate in SQL without an assistant
- Reconcile two numbers by applying one difference at a time

Course map: Day 2 of 3, session 1 of 4

#### [day2#two-stories-one-city] Two analyses of one city tell two stories

*City C1, by quarter*

| On-time rate, City C1 | 2025 Q4 | 2026 Q1 | 2026 Q2 | 2026 Q3 | The story |
| --- | --- | --- | --- | --- | --- |
| The assistant, in pandas | 86.9% | 87.1% | 87.1% | 84.3% | "Steady, a dip of under three points" |
| You, in SQL from the definitions | 79.6% | 80.0% | 79.7% | 72.3% | A fall of 7.4 points |

> **Two numbers that differ are not yet a finding:** one is wrong, or both, and until the gap is explained you do not know which.

#### [day2#what-makes-a-path-independent] A second path verifies only what it does not share with the first

*Recompute another way*

- **Independent.**
  - Starts from the written definitions
  - Starts from the base table, one row per parcel
  - Written by you, before reading the first path closely
- **Not independent.**
  - The same query, translated to another engine
  - The same joined table, aggregated differently
  - The assistant asked to "double-check" its own answer

> **Share the question and the data. Share nothing else.**

#### [day2#known-case-first] Run the assistant's code on a case whose answer you know

*Before the recomputation*

| Seven City C1 parcels, promised by 18:00 | D-2 |
| --- | --- |
| 1 and 2: delivered at 17:00 and 18:00 | on time |
| 3 and 4: delivered two and five hours late | late |
| 5: failed, never delivered | late |
| 6: cancelled before dispatch | out |
| 7: delivered in May | other quarter |
| By hand: 2 of 5. The code returns 3 of 4 | 40% / 75% |

- A known case: a few rows whose answer you work out by hand first.
- Parcel 3 looks on time in UTC. Parcel 5 left the denominator.
- Keep it; rerun it after every code change.

#### [day2#reconcile-one-cause-per-row] Reconcile the gap one cause at a time

*Explaining the gap*

| City C1, third quarter of 2026 | On-time rate | Change |
| --- | --- | --- |
| The assistant's method | 84.28% |  |
| + compare in local time, not UTC | 74.73% | −9.54 |
| + quarter of `created_at`, not of the scan | 74.78% | +0.04 |
| + every dispatched parcel, undelivered ones late | 72.46% | −2.31 |
| + no test shipments | 72.26% | −0.21 |
| Your SQL | 72.26% | 0 left |

- A table that moves from their number to yours, one changed choice per row, is a bridge.
- The changes sum to the gap: 12.0 points.
- A remainder is an error not yet found, possibly yours.

#### [day2#the-error-hid-the-finding] One time-zone error hid the one thing the director needed

*Why it mattered here*

- **−7.4 points** City C1's on-time rate, second to third quarter of 2026, under D-2
- **−2.8 points** the same change in the assisted analysis

- **The mechanism.** Comparing a UTC scan time with a local promise makes parcels up to three hours late look on time.
- **The coincidence.** City C1's new problem is evening deliveries just after the cut-off: the very parcels the error hides.

#### [day2#first-recomputation-is-yours] The first recomputation is done without the assistant

*The assistant closed*

- **Independence.** A second query from the same assistant shares its reading of the columns and its habits.
- **Skill.** Finding what is wrong in code is the skill that erodes when unused.
- **Accountability.** In the capstone defence you recompute a number with the assistant closed. Practise here.

> **After that** the assistant is welcome: to explain a measured gap, or draft the rows of your bridge.

#### [day2#check-independent] Which recomputation is independent?

*Checkpoint*

**Question:** An assistant reports 3.1 failed parcels per 100 dispatched in City C2, from a query that joins deliveries to scans. Which second path tells you most?

- A. Rewriting the same query in pandas and comparing
- B. Asking the assistant to review its query for mistakes
- C. Counting failed and dispatched parcels from deliveries alone, by status
- D. Running the same query for City C4 and checking it is similar

#### [day2#lab-2-1] Recompute and reconcile

Lab 2.1 · 25 min

Run an assistant's code on seven parcels whose answer you know, then recompute its on-time rate in SQL and reconcile the gap, one cause per row.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D2_1_recompute_in_sql.ipynb)

- [ ] Run the assisted analysis and read its number (3 min)
- [ ] Run the code on a small case whose answer you know (5 min)
- [ ] Recompute the rate yourself in SQL, without an assistant (7 min)
- [ ] Reconcile the gap, one cause per row (7 min)
- [ ] Write the verification note (3 min)
- [ ] ✱ Stretch: Recompute a third time in pandas from the parquet file

### Session 2: Joins, filters and denominators

#### [day2#s2] Joins, filters and denominators

*Session 2*

- Count rows before and after each join to find a fan-out
- Find the rows a filter dropped with an anti-join
- State the denominator of a rate in one sentence and test the code against it

Course map: Day 2 of 3, session 2 of 4

#### [day2#reading-someone-elses-joins] You can write a safe join. Today you audit one you did not write

*From writing to auditing*

- **When you write the join.**
  - You chose the grain
  - You know which keys repeat
  - You placed each filter
  - You tested as you went
- **When an assistant writes it.**
  - The query arrives complete and fluent
  - You did not make its choices
  - It joins tables you would have left out
  - Its sentence describes the intent, not the code

#### [day2#count-rows-around-each-join] Count rows and distinct keys after every join

*Check 1 · Rows and keys*

| Stage of the assisted query | Rows | Distinct parcels | Reading |
| --- | --- | --- | --- |
| deliveries, with its filters | 21,158 | 21,158 | One row is one parcel |
| + join `route_plans` | 22,699 | 21,158 | 1,541 extra rows: plan versions |
| + left join `driver_shifts` | 23,778 | 21,158 | More rows: split shifts |
| + `AND s.hours >= 8` | 21,620 | 20,164 | 994 parcels gone |

> **If rows and distinct keys differ,** a parcel has become several rows, and every later average is weighted wrongly.

#### [day2#pick-the-row-you-mean] Several rows per key, and the join took them all

*Two fan-outs, one cause*

```sql
-- file: The plan in force is the highest version
WITH plan AS (
  SELECT *
  FROM route_plans
  QUALIFY version = MAX(version) OVER (
    PARTITION BY hub_id, plan_date, route_id)
)
FROM scope s
JOIN plan p
  ON p.hub_id = s.hub_id
 AND p.plan_date = s.route_date
 AND p.route_id = s.route_id
```

- **route_plans.** One row per version; a replanned route has two or three.
- **driver_shifts.** One row per shift. A split shift is two rows that day.
- **Ask of every join.** What is one row on the right, and is the key unique there?

#### [day2#left-join-made-inner] A condition on the right table turns a left join into an inner join

*A filter in the wrong place*

```sql
-- file: From the assisted query
LEFT JOIN driver_shifts s
  ON s.driver_id = d.driver_id
 AND s.shift_date = d.route_date
WHERE d.city = 'City C1'
  AND d.status = 'delivered'
  AND s.hours >= 8
```

- **What it did.** Dropped every parcel whose driver had no eight-hour shift: 994 parcels on split-shift days.
- **What nobody asked.** The reply said "kept full shifts". The request never mentioned shifts.

#### [day2#anti-join-finds-the-missing] Which parcels never reached the result?

*Check 2 · Missing rows*

> **Recap.** An anti-join keeps the rows of one table that have no match in another.

The scope: every row the request's sentence covers, whatever the query's filters kept.

```sql
-- file: Scope rows not in the result
WITH scope AS (...),   -- from the sentence
     j AS (SELECT DISTINCT delivery_id
           FROM (...))  -- their joined rows
SELECT reason, COUNT(*) AS parcels
FROM scope
LEFT JOIN j
  ON j.delivery_id = scope.delivery_id
WHERE j.delivery_id IS NULL
GROUP BY reason
```

| Missing | Parcels |
| --- | --- |
| Driver on a split shift | 994 |
| Never delivered: failed or returned | 688 |
| Created on the last day | 236 |
| Of 22,082 in scope | 1,918 |

#### [day2#say-the-denominator] Say the denominator as a sentence, then test the code against it

*Check 3*

- **The sentence.** Dispatched City C1 parcels created in the three months, each counted once, classified by the plan in force on its route and day.

| Words of the sentence | What the code must show |
| --- | --- |
| dispatched | delivered, failed and returned; not cancelled |
| created in the three months | from 1 July up to, not including, 1 October |
| each counted once | rows equal distinct parcels |
| the plan in force | the highest version only |

> **No sentence, no rate:** it goes in the report, under the number.

#### [day2#conclusion-survived-numbers-did-not] What survived the repair?

*Long routes against short*

| City C1, July to September 2026 | Short routes | Long routes | Gap | Counted |
| --- | --- | --- | --- | --- |
| Assisted query, four errors | 81.4% | 70.3% | 11.1 points | 21,620 rows |
| Corrected | 79.0% | 68.1% | 11.0 points | 22,082 parcels |

- **What to say.** Parcels on routes above 60 planned stops are on time 11 points less often: 68.1% against 79.0%.
- **What not to say.** "The direction was right." A report quotes rates; both were over two points high.

#### [day2#check-fan-out] Which check finds it first?

*Checkpoint*

**Question:** An assisted query joins complaints to deliveries to scans and reports "complaints per late parcel". You suspect a fan-out. What do you run first?

- A. Rows against distinct complaint ids after each join
- B. The final total, compared with last month's report
- C. An anti-join of complaints against the result
- D. A careful read of the join conditions

#### [day2#lab-2-2] Four seeded errors

Lab 2.2 · 25 min

Find the seeded join and filter errors in an assisted analysis, and name the check that found each.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D2_2_joins_filters.ipynb)

- [ ] Run the assisted analysis and read its claim (4 min)
- [ ] Count rows before and after each join (7 min)
- [ ] Find the rows each filter dropped (6 min)
- [ ] State the denominator and recompute (4 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Repair the query and confirm the corrected comparison

### Session 3: Charts and words

#### [day2#s3] Charts and words

*Session 3*

- Read a chart's axis, measure and time window against the table behind it
- Split a written summary into claims and test each with a query
- Check that a summary does not misstate one city or language group

Course map: Day 2 of 3, session 3 of 4

#### [day2#a-chart-is-three-encodings] Three choices decide what a chart says

*Reading a chart you did not draw*

- **The measure.** What is on the y axis: a count or a rate? Of what, out of what?
- **The axis.** Where does it start? Is the scale the same for every series?
- **The window.** Which periods are shown, and is each one complete?

How numbers become marks (measure and axis) is the chart's encoding. The plot call states all three: read the code, not the picture.

#### [day2#same-data-two-charts] Same parcels, same weeks, two charts

*Two charts, one query*

Figure: The assistant's chart: counts, an axis from 300, two partial weeks.

Figure: Redrawn: rates, an axis from 0, complete weeks.

#### [day2#count-or-rate] Which city is the problem?

*The measure*

| Complete weeks since July | City C4 | City C1 |
| --- | --- | --- |
| Late parcels per week | 847 | 464 |
| Share of dispatched parcels late | 20.3% | 27.7% |

- The director asked **which city to fix first**.
- A count answers "where are most of the late parcels?" A rate answers "where is the service worst?"
- Both are legitimate; the chart says which it shows, and its title claims nothing else.

#### [day2#a-summary-is-a-list-of-claims] A summary is a list of claims, and each claim has a query

*Checking words*

| The assistant's sentence | Verdict | All 20,000 complaints say |
| --- | --- | --- |
| Damaged parcels are the most common complaint, about half | fails | Late is first at 36%; damaged is 23% |
| Most complaints are written in English | fails | 56% are in Arabic |
| City C3 has the fewest complaints, so it needs the least attention | fails | Fewest by count, most per 1,000 parcels: 60.3 |
| Late-delivery complaints from City C1 rose after June | holds | From 94 to 144 a month |
| Arabic and English complaints raise the same issues | fails | Late: 40% of Arabic, 32% of English |

#### [day2#what-the-summary-was-written-from] What was the summary written from?

*Read the code before the words*

```python
# file: From the assistant's reply
sample = con.sql("""
    SELECT city, language, category, text
    FROM complaints LIMIT 500
""").df()
```

The export is sorted by channel, email first.

| Item | Value |
| --- | --- |
| English, first 500 | 92% |
| English, all complaints | 44% |
| Damaged, first 500 | 51% |
| Damaged, all complaints | 23% |

> **A model cannot read 20,000 texts in one request, so something chose which ones it read.** Find out what.

#### [day2#who-the-summary-misstated] Whom did the summary misstate?

*Whose complaints counted*

- **City C3.** Fewest complaints by count: 3,239. Most per 1,000 parcels: **60.3**, against 38 to 40 in the other three cities. The summary: "needs the least attention".
- **Customers who write in Arabic.** 56% of all complaints. Late delivery is 40% of what they raise, against 32% for English. The summary: "the same issues in the same proportions".

> **Break every claim down by city and by language** before it leaves your notebook.

#### [day2#check-claim] Which sentence needs a different query?

*Checkpoint*

**Question:** An assistant writes: "Refund complaints are rare in City C2 (742 of 5,573), so cash on delivery works well there." What do you check?

- A. That 742 of 5,573 is the right count for City C2
- B. The count, and refund complaints per 1,000 cash-on-delivery parcels by city
- C. A further 500 complaint texts from City C2, read by the assistant
- D. The share of refunds among City C2's complaints against other cities

#### [day2#lab-2-3] A chart and a summary against the data

Lab 2.3 · 25 min

Check an assistant's chart and complaint summary against the data, claim by claim.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D2_3_charts_and_words.ipynb)

- [ ] Recompute the charted series and read its encodings (8 min)
- [ ] Redraw the chart from the checked table (4 min)
- [ ] Test each sentence of the complaint summary (9 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Compute complaints per 1,000 parcels by city and language

### Session 4: Ask it twice

#### [day2#s4] Ask it twice

*Session 4*

- Explain why one request yields different analyses between runs
- Tabulate the analytic choices, numbers and conclusions of repeated runs
- Separate the conclusions that held in every run from those that did not

Course map: Day 2 of 3, session 4 of 4

#### [day2#one-request-five-answers] One request, one context file, the same settings, five runs

*Asking five times*

| Run | What it measured | Worst city | City C1 since July | Cities "worse" | Code like run 1 |
| --- | --- | --- | --- | --- | --- |
| 1 | D-2, dispatched parcels | City C1 | 72.3% | 1 | 1.00 |
| 2 | D-2, delivered parcels | City C1 | 74.6% | 1 | 0.82 |
| 3 | Late parcels per month | City C4 | 2,042 a month | 4 | 0.37 |
| 4 | The system flag | City C1 | 72.3% | 4 | 0.73 |
| 5 | D-2, against April to June only | City C1 | 72.3% | 1 | 0.73 |

> **Asked once,** you would hold one of these five and not know which.

#### [day2#why-runs-differ] Why do five runs of one request differ?

*Sources of variation*

- **Random draws.** The reply is drawn at random, a word at a time. Its temperature setting widens or narrows the draw; a seed fixes it, where the service allows.
- **Room in the request.** "Got worse" allows several measures and baselines. Each run picks one.
- **A moving service.** A provider's model can change behind the same name: next month's run is another run.

> **You control the middle one:** a brief that fixes measure and baseline removes most of the spread.

#### [day2#many-analysts-one-dataset] Twenty-nine teams, one data set, one question

*Not only models*

- **0.89 to 2.93** range of the teams' estimated effects, where 1 means no effect
- **20 and 9** teams that found an effect beyond chance, and teams that did not
- **21** different sets of factors adjusted for, among 29 analyses

> **The difference:** an analyst can be asked why. The assistant makes new choices on every run, silently.

#### [day2#which-conclusions-held] Report as found only what held in every run

*Five runs, three conclusions*

A variability table counts, for each conclusion, the runs that support it.

| Item | Value |
| --- | --- |
| City C1 got worse | 5 of 5 |
| City C1 is the worst city since July | 4 of 5 |
| No other city got worse | 3 of 5 |

- **Held in every run.** Robust to the choices the assistant varies. Still to be verified once.
- **Held in some.** Depends on a choice: find it before the conclusion goes anywhere.

#### [day2#disagreement-is-not-a-vote] Three of five is not "60% true"

*Reading the disagreement*

| Run | Why it departed | Under the definitions |
| --- | --- | --- |
| 3 | Counted late parcels per month | A growing company has more of everything |
| 4 | Averaged the system flag | Two definitions before and after April |

- A choice is right or wrong under the definitions, not outvoted; both departing runs broke a rule of the context file.
- Variability told you **where to look**; the definitions told you who was right. Then verify the run you keep.

#### [day2#stable-is-not-verified] Five identical answers can be identically wrong

*The limit*

- **What repetition shows.** How much the answer depends on the model's own variation.
- **What it cannot show.** An error every run shares: a column all five misread, a rule none was told.

- **Record what was repeated.**
  - The request and context file, word for word
  - The model's name and version
  - Temperature, and a seed if supported
  - Every run, not the best one

#### [day2#check-five-same] Five runs agree. What do you know?

*Checkpoint*

**Question:** You send one request five times with the same settings. All five replies report 31.2% of City C3's complaints about late delivery. What has been established?

- A. That 31.2% is correct, since five independent runs agree
- B. That any later run of the request will also give 31.2%
- C. That the number does not depend on this model's run-to-run variation
- D. That the five replies used the same code

#### [day2#lab-2-4] Five runs of one request

Lab 2.4 · 25 min

Repeat one request five times; tabulate differences in code, numbers and conclusions.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-206/blob/main/labs/D2_4_ask_it_twice.ipynb)

- [ ] Run five replies to one fixed request (5 min)
- [ ] Tabulate choices, code and numbers per run (8 min)
- [ ] Decide which conclusions held in every run (8 min)
- [ ] Write the verification note (4 min)
- [ ] ✱ Stretch: Run the request five times live at temperature 0 and compare

#### [day2#wrap-up] A number is yours when a second path reaches it and the gap is explained

*Day 2 recap*

- **Test** on a known case, **recompute** without the assistant, **reconcile** one cause per row.
- **Count** rows after each join; **anti-join** the scope; **say** the denominator.

- **Charts:** measure, axis, window. **Summaries:** one query per claim.
- **Ask five times:** report only what held in every run.

> **For the director:** the April jump was the definition. City C1 fell 7.4 points from July, on long routes.

#### [day2#next] Reproduce and disclose

*Tomorrow · Day 3*

Decide which tables may reach a hosted assistant, a local one or neither; log one assisted analysis so it can be rerun; rerun a colleague's work from its log; say in writing what the assistant did; and choose your capstone question.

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

## Capstone: Capstone: the assisted analysis package and its defence

A new question, a two-hour budget, a package a peer reruns, and eight minutes to defend it without an assistant

#### [capstone#title] Capstone: the assisted analysis package and its defence

*SDAIA Academy · Analysis with AI Assistants: Delegate, Verify, Reproduce*

Capstone: A new question, a two-hour budget, a package a peer reruns, and eight minutes to defend it without an assistant

Data Science Track · 3 teaching days + capstone day · 8 min talk and demo · DS-206

#### [capstone#agenda] How the day runs

*Capstone*

- **Build the package**: two hours, with the assistant: brief, delegate, verify, five runs, log, disclose
- **Peer rerun**: thirty minutes on a colleague's package, from its log alone
- **Defences**: eight minutes each, without the assistant, one number recomputed live
- **Review and closing**: what the packages showed, the follow-up task

#### [capstone#the-package] One question, one package, in a public repository

*What you hand over*

- **Start from** `labs/capstone/starter` and your choice from Lab 3.4.
- **Route first:** fill `data_handling.md` before the first request.
- **Log as you go:** every assisted step, with its transcript.
- **Recompute** each headline number without the assistant, and write its note.
- **Five runs** of one request, compared.
- **README:** numbers written from `headline.json`, and the disclosure paragraph.

- **Never in the repository.** A key, or a row or example value of a Restricted table, in any file or transcript.
- **Before you hand it over.** Run `capstone/package.py check`. It lists what the package still lacks.

#### [capstone#rubric] The rubric

*How packages are scored*

| Item | Value |
| --- | --- |
| Brief and delegation choices | 15% |
| Verification notes | 30% |
| Variability and reproducibility | 25% |
| Data handling and disclosure | 15% |
| Findings | 15% |

> **Findings are 15 of 100.** A smaller question with every headline number recomputed scores above a larger one that nobody checked.

#### [capstone#build] Two hours

*Build the package*

Commit as you go: the history is part of the evidence. Stop analysing when forty minutes remain.

#### [capstone#final-prep] Peer rerun · 30 minutes

*Before the first defence*

Clone your colleague's repository. Run `capstone/package.py rerun`. Ask nothing. Commit the rerun log to their repository.

#### [capstone#format] 8 minutes for each defence, without the assistant

*Format*

- **1 · Choices · 2 minutes.** The question. What you delegated, what you kept, and where the data went.
- **2 · Evidence · 3 minutes.** What verification found, which conclusion held in five runs, what your peer's rerun said.
- **3 · One number, live · 3 minutes.** The assessor chooses a headline number. You recompute it in SQL and explain any difference.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#running-order] Who defends when

*Running order*

| # | Presenter | Question |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#now-presenting] Defence and live recomputation

*Now presenting*

#### [capstone#review] What the packages showed

*Trainer review*

- **Strongest patterns.** Checks that found something, and disclosures that said what was not verified.
- **Common gaps.** Numbers with no step, denominators left unstated, steps logged from memory.
- **One surprise.** A conclusion that did not hold in five runs, or a finding of no difference that did.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** one assisted analysis at work or on open data, with a verification note for each headline number, sent to your trainer
- **Your package stays yours:** its layout is the template for the next analysis you sign
- **At work:** your organisation's own classification and assistant policy decide what may go where; the course's policy was written for a fictional company
- **Next in the Academy:** the other courses of the Data Science track at level 200, which lead to the DS Assistant badge

#### [capstone#thanks] Thank you

*SDAIA Academy*

Analysis with AI Assistants: Delegate, Verify, Reproduce
