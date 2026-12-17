# NHTSA Fatality Analysis Reporting System (FARS) (`nhtsa-fars`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** National Highway Traffic Safety Administration (U.S. DOT) (https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Crash point (lat/lon, roadway, county, state) / Annual (roughly 11–15 month lag; preliminary + final file)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
FARS is a relational multi-table schema (Accident, Vehicle, Person) where joining tables without aggregating causes fatal crash counts to multiply by vehicle or occupant count, and numeric codes like 99 or 999 signify unknown values.

## Civic questions this dataset answers
- **Journalist:** Which arterial corridors in our city have seen the sharpest rise in pedestrian and cyclist deaths over the past decade?
- **Policy / Nonprofit:** How do fatal crash rates involving SUVs and pickup trucks compare to sedans in urban pedestrian collisions?
- **Everyday / AI User:** How many fatal traffic crashes happened in my county last year, and how many involved pedestrians?

## Contribute
Run `python3 scripts/workflow.py prompt nhtsa-fars` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
