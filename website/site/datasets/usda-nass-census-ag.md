# USDA NASS Census of Agriculture (`usda-nass-census-ag`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** USDA National Agricultural Statistics Service (https://www.nass.usda.gov/AgCensus/)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** County, state, watershed, and ZIP code (selected tables) / Quinquennial (every 5 years: 2012, 2017, 2022)
- **Anticipated v1 issue families:** missing-and-suppression, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
County-level commodity totals are heavily suppressed with `(D)` (disclosure) and `(Z)` (less than half a unit) string tokens that break numeric parsers and cause summed county rows to fall far short of published state totals.

## Civic questions this dataset answers
- **Journalist:** How rapidly are small family farms disappearing and consolidating into mega-farms in our agricultural counties?
- **Policy / Nonprofit:** How have irrigated acreage, fertilizer spending, and conservation-tillage adoption shifted across the Corn Belt and Central Valley?
- **Everyday / AI User:** What are the top crops and livestock produced in my county, and how many farms remain?

## Contribute
Run `python3 scripts/workflow.py prompt usda-nass-census-ag` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
