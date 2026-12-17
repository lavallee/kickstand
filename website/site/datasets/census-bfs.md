# Business Formation Statistics (BFS) (`census-bfs`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Census Bureau (from IRS EIN applications) (https://www.census.gov/econ/bfs/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** county / monthly
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
Total Business Applications (`BA`) count IRS EIN filings—including shell LLCs, trusts, and gig sole proprietors that never hire anyone—so analysts must distinguish `BA` from High-Propensity (`HBA`) and actual employer transitions.

## Civic questions this dataset answers
- **Journalist:** Did the post-2020 surge in new business applications translate into actual employer startups in our state?
- **Policy / Nonprofit:** Which counties in our region are seeing the strongest growth in high-propensity new business filings?
- **Everyday / AI User:** How many new businesses were started in my county last year?

## Contribute
Run `python3 scripts/workflow.py prompt census-bfs` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
