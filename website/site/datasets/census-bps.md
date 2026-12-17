# Building Permits Survey (BPS) (`census-bps`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/construction/bps/)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** place / monthly
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, missing-and-suppression

## Initial caveat lead (unverified)
Permits measure authorized units—not completed homes—and monthly place-level files mix reported counts with Census-imputed estimates for non-responding jurisdictions that are later revised in annual files.

## Civic questions this dataset answers
- **Journalist:** Which municipalities in our metro are approving multifamily housing permits versus blocking new construction?
- **Policy / Nonprofit:** Is permitted housing supply keeping pace with household growth across our county's cities and unincorporated areas?
- **Everyday / AI User:** How many new apartments and houses were permitted in my city last year?

## Contribute
Run `python3 scripts/workflow.py prompt census-bps` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
