# Occupational Employment and Wage Statistics (OEWS) (`bls-oews`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Bureau of Labor Statistics (BLS) (https://www.bls.gov/oes/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** metro / annual
- **Anticipated v1 issue families:** time-and-releases, missing-and-suppression, rows-and-duplicates

## Initial caveat lead (unverified)
OEWS pools three years of semiannual survey panels—making year-over-year comparisons invalid—and includes detailed, broad, minor, and major SOC rollups in the same file alongside `*` and `#` suppression/top-code symbols.

## Civic questions this dataset answers
- **Journalist:** How does the median pay of nurses, teachers, and software engineers in our metro compare to peer cities?
- **Policy / Nonprofit:** Which high-demand local occupations pay above a living wage without requiring a four-year degree?
- **Everyday / AI User:** What is the typical salary range for a dental hygienist or electrician in my metro area?

## Contribute
Run `python3 scripts/workflow.py prompt bls-oews` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
