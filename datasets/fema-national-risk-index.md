# FEMA National Risk Index (NRI) (`fema-national-risk-index`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Emergency Management Agency (FEMA) (https://hazards.fema.gov/nri/data-resources)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** Census tract and county / Periodic major releases (roughly every 1–2 years)
- **Anticipated v1 issue families:** statistics-and-safety, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
NRI scores are backward-looking modeled composites combining 18 hazards with CDC SVI and BRIC resilience scores, so they omit forward-looking climate projections and cannot be directly compared across major version updates.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods in our metro combine the highest Expected Annual Loss from natural hazards with the highest social vulnerability?
- **Policy / Nonprofit:** How does wildfire, heatwave, and riverine flood risk distribute across federally subsidized housing tracts?
- **Everyday / AI User:** What are the biggest natural disaster risks facing my Census tract?

## Contribute
Run `python3 scripts/workflow.py prompt fema-national-risk-index` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
