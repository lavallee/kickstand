# Regional Economic Accounts (GDP & Personal Income by County/Metro) (`bea-regional-accounts`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Bureau of Economic Analysis (BEA) (https://www.bea.gov/data/by-place-county-metro-local)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** county / annual
- **Anticipated v1 issue families:** geography-and-joins, missing-and-suppression, source-and-scope

## Initial caveat lead (unverified)
BEA combines Virginia independent cities with surrounding counties into custom FIPS codes that fail standard Census joins, and personal income includes non-cash transfers like Medicare/Medicaid.

## Civic questions this dataset answers
- **Journalist:** How much of our county's personal income comes from government transfer receipts versus wages and investment income?
- **Policy / Nonprofit:** Which sectors contribute the largest share of real GDP growth in our metropolitan statistical area?
- **Everyday / AI User:** What is the GDP and per-capita personal income of my county?

## Contribute
Run `python3 scripts/workflow.py prompt bea-regional-accounts` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
