# U.S. Census Gazetteer Files (Land/Water Area & Internal Points) (`census-gazetteer`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html)
- **Domain:** Demographics & Housing
- **Geography / Cadence:** Nation, state, county, tract, ZCTA, place, school district, congressional district / Annual
- **Anticipated v1 issue families:** parsing-and-types, geography-and-joins, statistics-and-safety

## Initial caveat lead (unverified)
Gazetteer files separate ALAND (land area) from AWATER (water area) in both square meters and square miles, use tab-delimited text with trailing spaces in column headers, and preserve leading zeroes in GEOIDs—dividing by total area or dropping leading zeroes corrupts coastal densities and FIPS joins.

## Civic questions this dataset answers
- **Journalist:** What is the true population density per square mile of land (excluding lakes and bays) across neighborhoods in our city?
- **Policy / Nonprofit:** Which Census tracts or ZCTAs changed land area or internal-point centroids between decennial boundary vintages?
- **Everyday / AI User:** What is the land area and population density of my ZIP code or county?

## Contribute
Run `python3 scripts/workflow.py prompt census-gazetteer` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
