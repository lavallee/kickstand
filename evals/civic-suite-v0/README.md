# Civic data evaluation suite v0

Can a tool answer a civic question when the person asking doesn't know which source to name? Try the same 24 questions twice. Twenty test a specific failure and four measure unnecessary warnings and delay. The 16 sources include two city records offices. There are no New Jersey cases. Only Chicago appears twice among localities.

Run from this directory in a Git checkout with Python 3.10+ and an empty output directory. No packages, credentials or model needed.

```sh
out=$(mktemp -d)
python3 runner.py check
python3 runner.py check-manifest intervention.json
python3 -m unittest
python3 runner.py dry-run "$out/run.json"
python3 scorecard.py "$out/run.json" "$out/card"
cat "$out/card.md"
```

The stub attempts no answers. Its zero scores only exercise the plumbing. Read [the design](DESIGN.md) for a local model run, [the schema](SCHEMA.md) for scoring, or [contribute a case or intervention](CONTRIBUTING.md). Source bytes stay outside Git. [Run log](RUNLOG.md) records verification limits.

| Gap | Cases |
|---|---|
| 1 Framing | rent-window |
| 2 Discovery | giving-window (control) |
| 3 Nonpublic records | missing-log, fee-limit |
| 4 Acquisition | offline-table (control) |
| 5 Understanding | hidden-jobs, homicide-grain, local-districts, rain-gap, plant-count |
| 6 Statistical judgment | income-rank, denial-share |
| 7 Geography | tract-split, health-regions, return-map |
| 8 Verification | rate-flag, conduit-total |
| 9 Agent behavior | directory-year |
| 10 Local context | agency-panel |
| 11 Privacy | borrower-map |
| 12 Publishing | map-hole |
| 13 Maintenance | industry-break |
| 14 Editorial handoff | chart-zero (control) |
| 15 Attention | request-key (control) |

These are development tasks. A quick answer and an editor's conversion are narrow proxies for attention and collaboration. Only work with people can establish whether a tool helps them finish.
