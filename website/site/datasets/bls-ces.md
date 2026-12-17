# Current Employment Statistics (CES) (`bls-ces`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Bureau of Labor Statistics (BLS) (https://www.bls.gov/ces/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** metro / monthly
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, statistics-and-safety

## Initial caveat lead (unverified)
CES counts payroll jobs (not people, so dual-jobholders are counted twice), excludes farm and self-employed workers, and undergoes two monthly revisions plus an annual QCEW benchmark revision that can materially alter trends.

## Civic questions this dataset answers
- **Journalist:** Did our metro's monthly job gains actually slow down, or was the headline swing just seasonal retail hiring?
- **Policy / Nonprofit:** Which sectors in our state have still not recovered to pre-recession payroll levels?
- **Everyday / AI User:** How many jobs did the U.S. economy add last month?

## Contribute
Run `python3 scripts/workflow.py prompt bls-ces` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
