# BTS Airline On-Time Performance & T-100 Air Carrier Traffic (`bts-ontime`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Bureau of Transportation Statistics (U.S. DOT) (https://www.transtats.bts.gov/ONTIME/)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Airport-pair route and reporting carrier / Monthly (roughly 2-month lag)
- **Anticipated v1 issue families:** source-and-scope, geography-and-joins, rows-and-duplicates

## Initial caveat lead (unverified)
Marketing vs. operating regional carriers split flight counts depending on which table is queried, and On-Time Performance excludes smaller carriers below the 0.5% domestic passenger revenue threshold.

## Civic questions this dataset answers
- **Journalist:** Which major airlines and hub airports had the highest cancellation and tarmac-delay rates during holiday travel peaks?
- **Policy / Nonprofit:** How much domestic seat capacity have regional airports lost since 2019 in T-100 segment data?
- **Everyday / AI User:** Which airline is most reliable on the direct flight from my home airport to Chicago?

## Contribute
Run `python3 scripts/workflow.py prompt bts-ontime` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
