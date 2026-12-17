# Local Area Unemployment Statistics (LAUS) (`bls-laus`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Bureau of Labor Statistics (BLS) (https://www.bls.gov/lau/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** county / monthly
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
Sub-state LAUS figures are model-based estimates by place of residence (not workplace), are NOT seasonally adjusted at the county/city level, and are revised annually in spring benchmarking.

## Civic questions this dataset answers
- **Journalist:** Which rural counties still have unemployment rates double the state average despite a tight national labor market?
- **Policy / Nonprofit:** Did our county's unemployment rate drop because residents found jobs or because workers left the labor force?
- **Everyday / AI User:** What is the current unemployment rate in my county?

## Contribute
Run `python3 scripts/workflow.py prompt bls-laus` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
