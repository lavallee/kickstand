# NOAA Tides & Currents (CO-OPS) Water Levels & Meteorological Data (`noaa-co-ops`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** NOAA Center for Operational Oceanographic Products and Services (CO-OPS) (https://api.tidesandcurrents.noaa.gov/api/prod/)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** Coastal and Great Lakes gauge station (lat/lon) / Real-time (6-minute intervals) and verified monthly/hourly
- **Anticipated v1 issue families:** parsing-and-types, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
Water levels depend entirely on the requested vertical datum (MLLW, MHHW, NAVD88, or Station Datum) and timezone (GMT vs. LST/LDT), making unaligned comparisons across stations off by several feet.

## Civic questions this dataset answers
- **Journalist:** How high did storm surge peak at local harbor gauges during the hurricane compared to prior record storms?
- **Policy / Nonprofit:** What are the long-term relative sea-level rise trends across Gulf and Mid-Atlantic tide stations?
- **Everyday / AI User:** How far above normal high tide did water levels rise during last night's coastal storm?

## Contribute
Run `python3 scripts/workflow.py prompt noaa-co-ops` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
