# County Business Patterns (CBP) (`census-cbp`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/cbp.html)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** zip / annual
- **Anticipated v1 issue families:** missing-and-suppression, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
Starting with the 2017 release, CBP drops cells with fewer than 3 establishments completely instead of publishing range flags, and NAICS revisions every five years break longitudinal industry series.

## Civic questions this dataset answers
- **Journalist:** How many independent bookstores, grocery stores, or local newspapers disappeared from our county over the last decade?
- **Policy / Nonprofit:** Which ZIP codes lack childcare centers or pharmacies relative to local family population?
- **Everyday / AI User:** How many small businesses and restaurants operate in my ZIP code?

## Contribute
Run `python3 scripts/workflow.py prompt census-cbp` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
