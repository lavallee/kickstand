# EPA AirNow Real-Time Air Quality Index (AQI) (`epa-airnow`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Environmental Protection Agency (https://docs.airnowapi.org/)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Reporting area, monitor point, and gridded contour / Hourly real-time
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, missing-and-suppression

## Initial caveat lead (unverified)
AirNow observations are preliminary, unvalidated real-time readings using NowCast weighting that regularly diverge from finalized AQS regulatory data after quality assurance.

## Civic questions this dataset answers
- **Journalist:** How fast did real-time AQI spike across school districts during today's wildfire smoke plume?
- **Policy / Nonprofit:** Where do low-cost Fire and Smoke Map sensors reveal hazardous smoke pockets missed by regulatory AQS monitors?
- **Everyday / AI User:** Is it safe to run outside right now, and what is driving today's AQI?

## Contribute
Run `python3 scripts/workflow.py prompt epa-airnow` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
