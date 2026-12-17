# EPA Greenhouse Gas Reporting Program (GHGRP) (`epa-ghgrp`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/ghgreporting/data-sets)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Facility point (county, state, NAICS sector) / Annual (released in autumn for prior calendar year)
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, statistics-and-safety

## Initial caveat lead (unverified)
GHGRP only covers large direct emitters above 25,000 metric tons CO2e per year (excluding agriculture and most small sources) and reports both direct emitters and fuel suppliers whose emissions double-count if summed together.

## Civic questions this dataset answers
- **Journalist:** Which refineries, power plants, and landfills are the ten largest greenhouse gas emitters in our state?
- **Policy / Nonprofit:** How much have reported methane emissions from onshore oil and gas basins changed since 2015?
- **Everyday / AI User:** What are the biggest carbon-emitting industrial facilities in my county?

## Contribute
Run `python3 scripts/workflow.py prompt epa-ghgrp` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
