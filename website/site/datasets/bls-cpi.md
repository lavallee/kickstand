# Consumer Price Index (CPI) (`bls-cpi`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Bureau of Labor Statistics (BLS) (https://www.bls.gov/cpi/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** metro / monthly
- **Anticipated v1 issue families:** statistics-and-safety, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
Regional CPI indices measure price change over time—not price level differences between cities—and many metro CPI series are published only bimonthly or semiannually with different base periods.

## Civic questions this dataset answers
- **Journalist:** How much faster have grocery, electricity, and shelter costs risen in our metro area compared to the national average?
- **Policy / Nonprofit:** What is the right CPI-U deflator to adjust our city's 2015–2025 municipal budget and wage series into constant dollars?
- **Everyday / AI User:** What is $50,000 in 2015 worth in today's dollars?

## Contribute
Run `python3 scripts/workflow.py prompt bls-cpi` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
