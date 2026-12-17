# EPA Toxics Release Inventory (TRI) (`epa-tri`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-data-files-calendar-years-1987-present)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Facility point (lat/lon, county, ZIP, watershed) / Annual (preliminary release in summer, final in spring)
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
TRI is self-reported only by covered industries above employee and chemical thresholds, so total pounds cannot be summed across chemicals with vastly different toxicities without RSEI hazard weighting.

## Civic questions this dataset answers
- **Journalist:** Which local industrial plants released the most carcinogenic air or water pollutants last year, and did their emissions rise?
- **Policy / Nonprofit:** How do cumulative toxic release volumes vary by racial and income demographics within three miles of reporting facilities?
- **Everyday / AI User:** What industrial chemical releases were reported near my ZIP code in the most recent year?

## Contribute
Run `python3 scripts/workflow.py prompt epa-tri` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
