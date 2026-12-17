# Decennial Census of Population and Housing (`decennial-census`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/decennial-census.html)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** block / decennial
- **Anticipated v1 issue families:** statistics-and-safety, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
2020 Decennial Census counts use differential privacy noise injection that can produce impossible block-level ratios (e.g., occupied housing units with zero population), and 2010-to-2020 tract boundaries changed substantially.

## Civic questions this dataset answers
- **Journalist:** How did redistricting maps split fast-growing Hispanic and Asian neighborhoods across legislative districts?
- **Policy / Nonprofit:** What is the exact voting-age population by race and ethnicity in each municipal ward for Voting Rights Act analysis?
- **Everyday / AI User:** How many people lived in my city in 2020 compared to 2010?

## Contribute
Run `python3 scripts/workflow.py prompt decennial-census` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
