# Job Openings and Labor Turnover Survey (JOLTS) (`bls-jolts`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Bureau of Labor Statistics (BLS) (https://www.bls.gov/jlt/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** state / monthly
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
JOLTS job openings are a point-in-time stock on the last business day of the month while hires and separations are monthly flows—so they cannot be subtracted directly—and state estimates are noisy and lagged by one month relative to CES.

## Civic questions this dataset answers
- **Journalist:** Are healthcare and hospitality workers quitting at elevated rates in our state, or has worker turnover cooled?
- **Policy / Nonprofit:** How many open jobs exist per unemployed worker in our state to gauge labor market tightness?
- **Everyday / AI User:** Which industries currently have the most job openings and layoffs in the U.S.?

## Contribute
Run `python3 scripts/workflow.py prompt bls-jolts` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
