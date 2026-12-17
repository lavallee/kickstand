# Decennial Census Redistricting Data (PL 94-171) / Redistricting Data Hub (`census-dec-pl`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (with Redistricting Data Hub) (https://www.census.gov/programs-surveys/decennial-census/about/rdo/summary-files.html)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Census block, voting tabulation district (VTD), tract, county, state / Decennial
- **Anticipated v1 issue families:** statistics-and-safety, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
The 2020 PL 94-171 file applies differential privacy noise (Disclosure Avoidance System) that can produce small negative-like anomalies or impossible block-level housing-to-population ratios when not aggregated.

## Civic questions this dataset answers
- **Journalist:** How did new congressional and state legislative maps split minority communities of interest across blocks?
- **Policy / Nonprofit:** Does a proposed redistricting plan satisfy Voting Rights Act Section 2 citizen voting-age population thresholds?
- **Everyday / AI User:** What is the exact population and racial/ethnic composition of my congressional district from the 2020 Census?

## Contribute
Run `python3 scripts/workflow.py prompt census-dec-pl` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
