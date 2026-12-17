# USGS National Water Information System (NWIS) (`usgs-nwis`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Geological Survey (https://waterdata.usgs.gov/nwis)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Streamgage, groundwater well, and water-quality station (lat/lon, HUC watershed) / Real-time (15-minute intervals) and daily/annual approved series
- **Anticipated v1 issue families:** time-and-releases, parsing-and-types, missing-and-suppression

## Initial caveat lead (unverified)
Real-time NWIS readings are provisional and frequently revised months later after rating-curve corrections, while legacy tab-delimited RDB files mix comment headers, qualifier flags, and negative sentinel codes.

## Civic questions this dataset answers
- **Journalist:** How close did our river reach historic flood stage during this week's storm compared to the 50-year record?
- **Policy / Nonprofit:** Which Western groundwater basins show accelerating multi-decade water-table declines?
- **Everyday / AI User:** Is the river near my town running abnormally high or low for this time of year?

## Contribute
Run `python3 scripts/workflow.py prompt usgs-nwis` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
