# EPA Superfund Enterprise Management System (SEMS) & NPL Sites (`epa-superfund-sems`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/superfund/search-superfund-sites-where-you-live)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Site point and operable unit (county, state, Congressional district) / Monthly / rolling updates
- **Anticipated v1 issue families:** rows-and-duplicates, source-and-scope, geography-and-joins

## Initial caveat lead (unverified)
Site status distinguishes Proposed, Final, and Deleted NPL sites alongside non-NPL SEMS sites, and a single site is often represented as a centroid point even when groundwater plumes span multiple miles.

## Civic questions this dataset answers
- **Journalist:** Which National Priorities List Superfund sites in our state have remained under cleanup for more than 20 years?
- **Policy / Nonprofit:** How many active Superfund sites sit inside 100-year FEMA floodplains or wildfire hazard zones?
- **Everyday / AI User:** Are there any active or deleted Superfund hazardous waste sites near my address?

## Contribute
Run `python3 scripts/workflow.py prompt epa-superfund-sems` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
