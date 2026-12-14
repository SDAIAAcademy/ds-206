# Package: why Dammam is late since July

Analyst: the operations analyst, Hudhud Parcel. Reviewed by: nobody yet. Rerun by: nobody yet.

## Headline numbers

| Number | Value |
|---|---|
| Dammam on-time rate, third quarter of 2026 | 72.3% |
| Dammam on-time rate, second quarter of 2026 | 79.7% |
| On-time rate on long routes, Dammam, July to September | 68.4% |
| Late-delivery complaints from Dammam per month since July | 144 |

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
