# NIFC WFIGS Interagency Wildfire Perimeters & Incident Locations (`nifc-wildfire-perimeters`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** National Interagency Fire Center (NIFC) (https://data-nifc.opendata.arcgis.com/)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** Fire perimeter polygons and ignition point (lat/lon, county, state) / Near-real-time (current incidents) and annual historical archive
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
Operational fire perimeters include overlapping multi-day snapshots, duplicate IRWIN incident records, and unburned interior islands that overstate actual burned area if naively dissolved or summed.

## Civic questions this dataset answers
- **Journalist:** How many acres burned within five miles of incorporated towns in our state this fire season?
- **Policy / Nonprofit:** How has the size and frequency of wildland-urban interface wildfires shifted over the last 20 years?
- **Everyday / AI User:** Where are the active wildfire perimeters near my area, and how many acres have they burned?

## Contribute
Run `python3 scripts/workflow.py prompt nifc-wildfire-perimeters` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
