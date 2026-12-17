# Nonemployer Statistics (NES) (`census-nes`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/nonemployer-statistics.html)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** county / annual
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
NES counts tax-filing businesses with no paid employees (often side gigs earning as little as $1,000/year), cannot be treated as full-time jobs, and lags publication by roughly two years.

## Civic questions this dataset answers
- **Journalist:** How fast has the gig-economy and solo-freelancer workforce grown in rideshare, delivery, and consulting across our metro?
- **Policy / Nonprofit:** What share of our county's small-business ecosystem consists of solo entrepreneurs who are invisible in QCEW payroll data?
- **Everyday / AI User:** How many self-employed solo businesses operate in my county and what is their average revenue?

## Contribute
Run `python3 scripts/workflow.py prompt census-nes` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
