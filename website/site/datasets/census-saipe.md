# Census Small Area Income and Poverty Estimates (SAIPE) (`census-saipe`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/saipe.html)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** National, state, county, school district / Annual (released December for prior year)
- **Anticipated v1 issue families:** statistics-and-safety, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
SAIPE estimates are model-based combinations of ACS, IRS tax returns, and SNAP data—not direct survey counts—so they differ from ACS 5-year tables and carry wide confidence intervals for small school districts.

## Civic questions this dataset answers
- **Journalist:** Which counties and school districts saw the sharpest single-year increases in child poverty after pandemic aid expired?
- **Policy / Nonprofit:** How do Title I child poverty counts compare across school districts within our state?
- **Everyday / AI User:** What is the current median household income and child poverty rate in my county or school district?

## Contribute
Run `python3 scripts/workflow.py prompt census-saipe` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
