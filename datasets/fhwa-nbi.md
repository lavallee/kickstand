# FHWA National Bridge Inventory (NBI) (`fhwa-nbi`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Highway Administration (U.S. DOT) (https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Bridge point (lat/lon, route, county, state) / Annual (released mid-year)
- **Anticipated v1 issue families:** parsing-and-types, time-and-releases, geography-and-joins

## Initial caveat lead (unverified)
Legacy NBI latitude/longitude fields are packed DDMMSSss integers without decimal points (often misparsed or sign-flipped), and FHWA is transitioning from legacy NBI coding to the new SNBI specification.

## Civic questions this dataset answers
- **Journalist:** Which heavily traveled bridges in our metro are rated in 'Poor' condition, and how many daily commuters cross them?
- **Policy / Nonprofit:** Are federal Infrastructure Investment and Jobs Act bridge funds reaching counties with the highest share of poor-condition bridges?
- **Everyday / AI User:** What is the inspection condition rating of the highway bridge I cross on my daily commute?

## Contribute
Run `python3 scripts/workflow.py prompt fhwa-nbi` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
