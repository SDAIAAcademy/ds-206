# Package: why City C1 is late since July

Analyst: the operations analyst of the courier company. Reviewed by: nobody yet. Rerun by: nobody yet.

## Headline numbers

| Number | Value |
|---|---|
| City C1 on-time rate, third quarter of 2026 | 72.3% |
| City C1 on-time rate, second quarter of 2026 | 79.7% |
| On-time rate on long routes, City C1, July to September | 68.4% |
| Late-delivery complaints from City C1 per month since July | 144 |

## Files

- `run_log.jsonl`: one line per assisted step: request, model, settings, code, data fingerprints, headline, how it was verified.
- `headline.json`: the numbers above, each with the logged step and key it comes from.
- `notes.md`: the verification notes.
- `config.json`: where the inputs and outputs of the steps are.
- `data_dictionary.json`: the meaning and unit of each column the logged code reads.

## How to rerun

Run each line of `run_log.jsonl` against the tables named in `config.json` and compare with `headline.json`.
Lab 3.3 does this.

All data is synthetic.
