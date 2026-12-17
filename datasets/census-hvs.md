# Housing Vacancy Survey (HVS) (`census-hvs`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/housing/hvs/index.html)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** metro / quarterly
- **Anticipated v1 issue families:** source-and-scope, statistics-and-safety, time-and-releases

## Initial caveat lead (unverified)
HVS is a CPS supplement with large sampling margins of error at the metro level, and 'gross vacancy' includes seasonal/recreational units that are not available to local renters.

## Civic questions this dataset answers
- **Journalist:** Is our metro's rental vacancy rate tight enough to explain double-digit rent hikes, and how did homeownership rates shift?
- **Policy / Nonprofit:** How many vacant units in our region are actually available for rent versus held off-market as seasonal or second homes?
- **Everyday / AI User:** What is the current rental vacancy rate and homeownership rate in the U.S.?

## Contribute
Run `python3 scripts/workflow.py prompt census-hvs` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
