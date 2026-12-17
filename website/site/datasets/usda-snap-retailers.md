# USDA SNAP Retailer Locator & Historical Data (`usda-snap-retailers`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Department of Agriculture Food and Nutrition Service (USDA FNS) (https://www.fns.usda.gov/snap/retailer/historicaldata)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** Point (latitude/longitude), street address, ZIP, county, state / Monthly (historical archive updated periodically)
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
Store authorization records include expired/inactive rows and re-authorizations under ownership changes, and store-type classifications (e.g., Small Grocery vs. Convenience Store) are noisy and lack sales volume.

## Civic questions this dataset answers
- **Journalist:** Are SNAP recipients in low-income neighborhoods increasingly dependent on dollar stores and convenience stores rather than full-service supermarkets?
- **Policy / Nonprofit:** Where are farmers markets and independent grocers accepting SNAP located relative to high-poverty tracts?
- **Everyday / AI User:** Which grocery stores and farmers markets near me accept SNAP/EBT benefits?

## Contribute
Run `python3 scripts/workflow.py prompt usda-snap-retailers` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
