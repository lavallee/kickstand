# USGS Comprehensive Earthquake Catalog (ComCat) (`usgs-earthquake-catalog`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Geological Survey (https://earthquake.usgs.gov/fdsnws/event/1/)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** Epicenter point (lat/lon, depth, seismic network) / Real-time (minutes after event) with ongoing seismic review
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
ComCat mixes non-earthquake seismic events (quarry blasts, mine collapses) unless filtered by event type, and lower-magnitude completeness varies dramatically by region and decade as seismic networks expanded.

## Civic questions this dataset answers
- **Journalist:** How has induced seismicity in oil-and-gas wastewater injection regions changed over the past five years?
- **Policy / Nonprofit:** What is the historical frequency of M4.0+ earthquakes near critical bridges and pipelines?
- **Everyday / AI User:** Was there an earthquake near me just now, and what was its magnitude?

## Contribute
Run `python3 scripts/workflow.py prompt usgs-earthquake-catalog` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
