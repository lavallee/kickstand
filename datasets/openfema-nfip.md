# OpenFEMA NFIP Redacted Flood Insurance Claims & Policies (`openfema-nfip`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Emergency Management Agency (FEMA) (https://www.fema.gov/openfema-data-page/fima-nfip-redacted-claims-v2)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** Census tract, ZIP code, county, and rounded lat/lon (0.1 degree) / Monthly refresh
- **Anticipated v1 issue families:** missing-and-suppression, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
Coordinates are intentionally truncated to 0.1 degrees (~7 miles) for privacy, and claims only reflect NFIP-insured properties—missing uninsured households and the growing private flood insurance market.

## Civic questions this dataset answers
- **Journalist:** How much has the National Flood Insurance Program paid out in claims outside official 100-year FEMA flood zones?
- **Policy / Nonprofit:** Where are NFIP policy counts dropping fastest following Risk Rating 2.0 premium adjustments?
- **Everyday / AI User:** How many flood insurance claims have been paid in my ZIP code, and what was the average payout?

## Contribute
Run `python3 scripts/workflow.py prompt openfema-nfip` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
