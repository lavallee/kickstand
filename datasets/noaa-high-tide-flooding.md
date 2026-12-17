# NOAA High Tide Flooding & Coastal Inundation Data (`noaa-high-tide-flooding`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** NOAA Center for Operational Oceanographic Products and Services (CO-OPS) (https://tidesandcurrents.noaa.gov/high-tide-flooding/)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Coastal tide gauge station (lat/lon, coastal county) / Monthly updates and annual meteorological-year outlook
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, missing-and-suppression

## Initial caveat lead (unverified)
Annual high-tide flood counts follow a May-to-April meteorological year rather than a calendar year and rely on station-specific minor flood thresholds tied to the 1983–2001 tidal epoch.

## Civic questions this dataset answers
- **Journalist:** How many sunny-day high-tide flood days did our coastal city record last year compared to 2000?
- **Policy / Nonprofit:** Which Atlantic and Gulf Coast tide gauges are accelerating fastest toward chronic nuisance flooding?
- **Everyday / AI User:** How many days per year does high-tide coastal flooding happen near my beach town?

## Contribute
Run `python3 scripts/workflow.py prompt noaa-high-tide-flooding` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
