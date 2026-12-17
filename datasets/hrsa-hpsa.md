# HRSA Health Professional Shortage Areas (HPSA) (`hrsa-hpsa`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Health Resources and Services Administration (HRSA) (https://data.hrsa.gov/topics/health-workforce/shortage-areas)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** County, county subdivision, census tract, facility / Daily/ongoing updates (quarterly snapshots archived)
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
Geographic, population-group, and facility HPSAs overlap spatially in the same table and include withdrawn or proposed designations, so summing designated populations across rows severely overcounts residents.

## Civic questions this dataset answers
- **Journalist:** Which rural and urban communities face the most severe primary care, dental, and mental health provider shortages?
- **Policy / Nonprofit:** How many residents live in active mental health HPSAs that qualify for National Health Service Corps loan repayment?
- **Everyday / AI User:** Is my county or neighborhood designated as a doctor or mental health shortage area?

## Contribute
Run `python3 scripts/workflow.py prompt hrsa-hpsa` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
