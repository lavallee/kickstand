# Population Estimates Program (PEP) (`census-pep`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/popest.html)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** county / annual
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, geography-and-joins

## Initial caveat lead (unverified)
Each annual vintage revises the entire post-censal series back to the decennial base, so splicing 2020-vintage and 2024-vintage files creates artificial jumps—especially after the 2020 blended base shift.

## Civic questions this dataset answers
- **Journalist:** Which Sun Belt counties grew fastest last year from domestic migration versus international migration or natural increase?
- **Policy / Nonprofit:** How many residents did our county gain or lose since the 2020 Census for municipal budget and per-capita rate denominators?
- **Everyday / AI User:** Is my county's population currently growing or shrinking, and why?

## Contribute
Run `python3 scripts/workflow.py prompt census-pep` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
