# CDC Environmental Public Health Tracking (Heat-Related Illness) (`cdc-epht-heat`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Disease Control and Prevention (https://ephtracking.cdc.gov/)
- **Domain:** Health & Safety
- **Geography / Cadence:** County and state (participating Tracking states) / Annual
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, statistics-and-safety

## Initial caveat lead (unverified)
CDC Tracking heat-illness hospitalization and ED data cover only participating states (not all 50 states), suppress small county counts for privacy, and mix crude vs. age-adjusted rates across years.

## Civic questions this dataset answers
- **Journalist:** How many emergency-department visits for heat-related illness happened in our county over the past five summers?
- **Policy / Nonprofit:** Which counties show rising age-adjusted heat hospitalization rates, and where are state hospital discharge data missing?
- **Everyday / AI User:** How common are heat-related ER visits in my county during summer?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-epht-heat` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
