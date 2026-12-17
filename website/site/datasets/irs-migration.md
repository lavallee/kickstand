# IRS SOI County-to-County Migration Data (`irs-migration`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Internal Revenue Service (Statistics of Income) (https://www.irs.gov/statistics/soi-tax-stats-migration-data)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** county / annual
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, rows-and-duplicates

## Initial caveat lead (unverified)
The file includes aggregate summary rows (Total Migration, US, Foreign, Non-migrants) mixed directly with county pairs, suppresses flows under 20 returns, and covers only tax filers matched across two consecutive years.

## Civic questions this dataset answers
- **Journalist:** How much adjusted gross income flowed from high-tax coastal counties into Florida and Texas last filing year?
- **Policy / Nonprofit:** Are higher-income or lower-income households driving net out-migration from our county?
- **Everyday / AI User:** Where are most people moving from when they relocate to my county?

## Contribute
Run `python3 scripts/workflow.py prompt irs-migration` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
