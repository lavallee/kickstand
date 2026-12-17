# LEHD Origin-Destination Employment Statistics (LODES) (`census-lodes`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://lehd.ces.census.gov/data/)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** block / annual
- **Anticipated v1 issue families:** source-and-scope, statistics-and-safety, geography-and-joins

## Initial caveat lead (unverified)
LODES excludes military, self-employed, and most federal workers in older vintages, injects synthetic noise at the block level, and switched from 2010 to 2020 Census blocks in LODES8.

## Civic questions this dataset answers
- **Journalist:** Where do warehouse and hospitality workers in our downtown core actually commute from each morning?
- **Policy / Nonprofit:** Which low-wage residential neighborhoods lack direct transit links to major suburban job centers?
- **Everyday / AI User:** How many jobs are located within a 15-minute commute of this neighborhood?

## Contribute
Run `python3 scripts/workflow.py prompt census-lodes` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
