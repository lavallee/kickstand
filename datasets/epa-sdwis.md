# EPA Safe Drinking Water Information System (SDWIS) (`epa-sdwis`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/ground-water-and-drinking-water/safe-drinking-water-information-system-sdwis-federal-reporting)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Public water system (PWSID, county served, state) / Quarterly snapshot
- **Anticipated v1 issue families:** geography-and-joins, source-and-scope, rows-and-duplicates

## Initial caveat lead (unverified)
SDWIS lacks native service-area polygons (requiring crosswalks from PWSIDs to counties or states) and mixes health-based MCL violations with far more common administrative monitoring-and-reporting violations.

## Civic questions this dataset answers
- **Journalist:** Which local water utilities have recurring health-based violations for lead, nitrates, or disinfection byproducts?
- **Policy / Nonprofit:** How many residents in small rural water systems face unresolved Maximum Contaminant Level violations compared to urban systems?
- **Everyday / AI User:** Has my municipal water utility had any drinking water safety violations in the last three years?

## Contribute
Run `python3 scripts/workflow.py prompt epa-sdwis` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
