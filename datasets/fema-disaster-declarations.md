# OpenFEMA Disaster Declarations Summaries (`fema-disaster-declarations`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Emergency Management Agency (FEMA) (https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** County / parish / tribal area and state / Rolling (updated upon each federal declaration)
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
Each row represents one designated county or tribal area per declaration rather than one disaster event, and Fire Management Assistance Grants (FMAG) inflate raw counts if not filtered separately from Major Disasters (DR).

## Civic questions this dataset answers
- **Journalist:** Which U.S. counties have received the most federal disaster declarations since 2000?
- **Policy / Nonprofit:** How has the share of wildfire and severe-storm declarations grown relative to hurricanes and floods?
- **Everyday / AI User:** How many federal disasters have been declared in my county over the past 20 years?

## Contribute
Run `python3 scripts/workflow.py prompt fema-disaster-declarations` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
