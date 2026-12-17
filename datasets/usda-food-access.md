# USDA Food Access Research Atlas (`usda-food-access`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Agriculture Economic Research Service (USDA ERS) (https://www.ers.usda.gov/data-products/food-access-research-atlas/)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** Census tract / Periodic (2010, 2015, 2019 editions)
- **Anticipated v1 issue families:** geography-and-joins, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
The latest 2019 edition still uses 2010 census tract boundaries—requiring a crosswalk to join with post-2020 ACS data—and leading zeros on 11-digit tract GEOIDs are frequently stripped in CSV/Excel.

## Civic questions this dataset answers
- **Journalist:** Which urban and rural census tracts remain designated as both low-income and low-access ('food deserts')?
- **Policy / Nonprofit:** How many zero-vehicle households live more than half a mile from a supermarket in our regional food bank's service area?
- **Everyday / AI User:** Is this neighborhood classified by the USDA as a low-income, low-food-access area?

## Contribute
Run `python3 scripts/workflow.py prompt usda-food-access` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
