# EPA National Emissions Inventory (NEI) (`epa-nei`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/air-emissions-inventories/national-emissions-inventory-nei)
- **Domain:** Environment & Health
- **Geography / Cadence:** Point facility, county, and source-category (point, nonpoint, onroad, nonroad, events) / Triennial (every 3 years: 2014, 2017, 2020, 2023)
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, statistics-and-safety

## Initial caveat lead (unverified)
NEI combines facility-reported point data with modeled mobile/nonpoint estimates and episodic wildfire 'event' emissions; methodology changes across triennial cycles (especially MOVES mobile models and wildfire accounting) make naive multi-year trend comparisons misleading.

## Civic questions this dataset answers
- **Journalist:** What share of our county's PM2.5 and nitrogen-oxide air pollution comes from highways and wildfires versus industrial smokestacks?
- **Policy / Nonprofit:** How do cumulative criteria-pollutant emissions across point, mobile, and event sources shift across triennial NEI releases?
- **Everyday / AI User:** What are the biggest sources of air pollution in my county?

## Contribute
Run `python3 scripts/workflow.py prompt epa-nei` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
