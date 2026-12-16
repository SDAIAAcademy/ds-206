---
course: "Analysis with AI Assistants: Delegate, Verify, Reproduce"
code: "DS-206"
version: "2027.4.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-206/slides/day2.html"
---

# Analysis with AI Assistants: Delegate, Verify, Reproduce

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
