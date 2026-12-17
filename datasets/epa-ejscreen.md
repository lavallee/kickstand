# EPA EJScreen Environmental Justice Screening and Mapping Data (`epa-ejscreen`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/ejscreen)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Census block group / Annual (archived snapshots; EPA removed official web hosting in 2025)
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
EPA took official EJScreen portals and FTP downloads offline in early 2025 (leaving archived Zenodo/Dataverse mirrors as the active reference), and percentile indexes cannot be compared across versions because indicator formulas and Census vintages changed.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods rank in the top 5% nationally for both diesel particulate exposure and low-income population?
- **Policy / Nonprofit:** How do environmental burden percentiles overlap with proposed industrial siting permits at the Census block-group level?
- **Everyday / AI User:** How does my neighborhood's environmental pollution burden compare to the rest of my state?

## Contribute
Run `python3 scripts/workflow.py prompt epa-ejscreen` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
