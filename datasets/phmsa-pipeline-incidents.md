# PHMSA Pipeline Incident, Flagged Safety & Annual Mileage Data (`phmsa-pipeline-incidents`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Pipeline and Hazardous Materials Safety Administration (U.S. DOT) (https://www.phmsa.dot.gov/data-and-statistics/pipeline/distribution-transmission-gathering-lng-and-liquid-accident-and-incident-data)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** Incident point (lat/lon, county, state) and operator system mileage / Rolling incident filings and annual operator mileage reports
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, parsing-and-types

## Initial caveat lead (unverified)
PHMSA changed incident reporting forms and dollar-damage thresholds sharply in 2010 (and periodically adjusts thresholds for inflation), so pre-2010 and post-2010 counts cannot be directly trended without applying PHMSA's 'Significant Incident' filter.

## Civic questions this dataset answers
- **Journalist:** Which gas distribution or hazardous-liquid pipeline operators have the highest rate of leaks, explosions, and spills per 1,000 miles?
- **Policy / Nonprofit:** How many significant pipeline incidents occurred in High Consequence Areas near dense residential neighborhoods?
- **Everyday / AI User:** Have there been any major natural gas or oil pipeline leaks in my county?

## Contribute
Run `python3 scripts/workflow.py prompt phmsa-pipeline-incidents` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
