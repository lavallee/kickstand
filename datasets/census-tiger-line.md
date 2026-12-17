# TIGER/Line Shapefiles (`census-tiger-line`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.html)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** block / annual
- **Anticipated v1 issue families:** geography-and-joins, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
TIGER/Line polygons extend into coastal and Great Lakes water bodies—distorting maps and area calculations unless clipped or replaced with Cartographic Boundary files—and GEOIDs must remain zero-padded strings.

## Civic questions this dataset answers
- **Journalist:** Which census tracts fall inside our city's new flood-risk zone or congressional district?
- **Policy / Nonprofit:** What is the exact land area and boundary geometry for calculating population density across county subdivisions?
- **Everyday / AI User:** Which census tract, school district, and county FIPS code does this street address belong to?

## Contribute
Run `python3 scripts/workflow.py prompt census-tiger-line` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
