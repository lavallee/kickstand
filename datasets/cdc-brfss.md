# Behavioral Risk Factor Surveillance System (BRFSS) (`cdc-brfss`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Disease Control and Prevention (CDC) (https://www.cdc.gov/brfss/)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** National, state, selected MSA/MMSA / Annual
- **Anticipated v1 issue families:** statistics-and-safety, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
Unweighted row counts are meaningless because BRFSS requires complex survey raking weights (_LLCPWT), and individual states occasionally fail to collect enough data to be included in a given year's file.

## Civic questions this dataset answers
- **Journalist:** How do state-level rates of binge drinking, mental distress, and healthcare avoidance due to cost compare nationwide?
- **Policy / Nonprofit:** What demographic groups within a state report the highest rates of food insecurity or delayed medical care?
- **Everyday / AI User:** What percentage of adults in my state report frequent mental distress or no leisure-time physical activity?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-brfss` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
