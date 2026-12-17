# USGS Protected Areas Database of the United States (PAD-US) (`usgs-pad-us`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Geological Survey (Gap Analysis Project) (https://www.usgs.gov/programs/gap-analysis-project/science/pad-us-data-overview)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** Parcel / management-unit polygons (national, state, local, tribal, marine) / Periodic major releases (roughly every 1–2 years)
- **Anticipated v1 issue families:** geography-and-joins, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
PAD-US intentionally contains overlapping polygons across fee lands, easements, proclamations, and designations, so summing polygon areas without dissolving or using the flattened Combined layer severely double-counts protected acreage.

## Civic questions this dataset answers
- **Journalist:** How much public land in our state is strictly protected for conservation versus open to oil, gas, and mining leases?
- **Policy / Nonprofit:** What share of U.S. land area meets GAP Status 1 and 2 conservation standards toward 30x30 biodiversity targets?
- **Everyday / AI User:** Who owns and manages the public park or forest land bordering my town?

## Contribute
Run `python3 scripts/workflow.py prompt usgs-pad-us` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
