# Changes

## 2027.3.0 (2026-12-15)

Track alignment: this course now owns AI-assisted analysis and reproducible assisted work in the Data
Science track; FN-106 owns classification and is recalled, not taught again.

- Day 1, session 2: verification capacity. `confidence-and-checking` replaced by `checking-time-is-planned`;
  Lab 1.2 gains a task that sets the checking time of the assisted steps (110 minutes) against the time
  available (90).
- Day 2, session 1: testing assistant-generated code on a case with a known result. New slide
  `known-case-first`; Lab 2.1 gains a task on seven parcels whose rate is worked out by hand (0.40; the
  code returns 0.75). `ways-to-recompute` folded into the notes of `what-makes-a-path-independent`.
- Day 3, session 1 re-aimed to "Approved assistants for confidential data": a register of approved
  assistants (A-1 hosted under contract, A-2 local; rule P-9: anything else receives nothing) in the
  policy and in `labs/data/register.json`; table levels are the owners', in `labs/data/catalog.json`.
  New slide `approved-assistants`; removed `levels-in-one-slide`, `a-table-takes-its-highest-column`,
  `an-aggregate-is-not-automatically-safe`, `screen-what-comes-back`, `known-cases-decide`,
  `an-alert-without-the-value` (their points moved to speaker notes; the screen stays as Lab 3.1 stretch A).
  Lab 3.1 now routes tables to A-1, A-2 or none and tests the guard on eight known requests.
- Day 3, session 2 retitled "Frozen inputs and run logs": `fingerprint-the-data` replaced by
  `freeze-the-inputs`; Lab 3.2 freezes the inputs to files named by SHA-256 and reruns from them.
  `freeze` and `open_frozen` added to the helper module; `capstone/package.py rerun` opens frozen inputs.
- Day 3, session 3: relative paths and data dictionaries. New slides `paths-relative-to-the-package` and
  `a-dictionary-for-every-column`; the README drift slide retitled; removed
  `probably-right-is-not-reproduced` and `the-peers-part` (to notes). The supplied package gains
  `config.json` and `data_dictionary.json`; Lab 3.3 gains a task that finds two bad paths and two
  undefined columns. The capstone starter gains `data_dictionary.md`; the package check asks for it and
  flags absolute paths.
- Day 3, session 4: `mark-assisted-code` folded into the notes of
  `an-unverified-step-has-two-honest-options`.
- Outcomes LO1, LO3, LO5 and LO6 reworded; capstone summary and submission name the data dictionary
  and relative paths.
- Practice questions: 16 new exam-style items.
- Pace: 2,543, 2,595 and 2,599 words on slides per teaching day (was 2,536, 2,709 and 3,245).
- Case names: the case organisation is described ("a fictional courier company"), the assistant has no
  name (recorded replies are labelled `recorded-assistant-1`), the four cities are coded City C1 to
  City C4 (hubs, districts and devices follow), and merchants carry coded labels (Merchant M-0001).
  The helper module is `labs/courier.py` (variables `COURIER_*`) and the supplied package is
  `labs/data/packages/c1_q3`. Data, recorded replies, package, references and the two Day 2 charts
  were regenerated; no number changed.
- Review fixes: Lab 2.1's introduction says seven parcels, as its task does; the notes of Lab 3.1 expect
  four of eight requests blocked, and those of the data dictionary slide fifteen columns read, as the
  solution runs print. The README's outcome table, capstone text and question count (49) follow
  `course.json`.

## 2027.2.0 (2026-11-24)

- Added: screening the local assistant's replies for personal data, with alerts on blocked replies,
  tested on known cases: `screen-what-comes-back`, `known-cases-decide`, `an-alert-without-the-value`
  (day 3, session 1).
- Added: Lab 3.1 stretch A, a screen for ten known replies with its reference solution and checks; the
  known cases are written by `labs/_tools/make_known_replies.py`.
- Added: a practice question on deciding whether a screen is ready to use (day 3, session 1).
- Tightened: `levels-in-one-slide`, and the notes of `the-data-handling-table` and
  `a-guard-before-every-request` (day 3).
