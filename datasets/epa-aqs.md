# EPA Air Quality System (AQS) Pre-Generated Data Files (`epa-aqs`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://aqs.epa.gov/aqsweb/airdata/download_files.html)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Monitoring site (lat/lon, county, CBSA) / Semi-annual full refresh (rolling annual files)
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
A single monitoring site often hosts multiple collocated instruments (POCs) and differing Pollutant Standards or Event Types, so naive averaging or summing silently double-counts days and mixes exceptional-event exclusions.

## Civic questions this dataset answers
- **Journalist:** How many days per year has our county exceeded federal PM2.5 and ozone standards over the past decade?
- **Policy / Nonprofit:** How have wildfire smoke episodes shifted seasonal PM2.5 distributions across Western and Midwestern monitors?
- **Everyday / AI User:** What was the worst air quality day recorded in my city over the last five years?

## Contribute
Run `python3 scripts/workflow.py prompt epa-aqs` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
