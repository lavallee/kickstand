# EIA Natural Gas & Petroleum Supply, Prices and Storage Data (`eia-natural-gas-petroleum`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Energy Information Administration (U.S. DOE) (https://www.eia.gov/opendata/)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** State, PADD region, and pricing hub (Henry Hub, Cushing) / Weekly (storage, retail gasoline, refinery runs) and monthly
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, missing-and-suppression

## Initial caveat lead (unverified)
Weekly petroleum and storage series are preliminary survey estimates that get trued up in monthly Petroleum Supply Monthly releases, and state-level natural gas prices are occasionally withheld (`W`) for disclosure avoidance.

## Civic questions this dataset answers
- **Journalist:** Why did retail gasoline or residential heating gas prices spike faster in our PADD region than the national average?
- **Policy / Nonprofit:** How have U.S. LNG export volumes and Permian Basin crude production reshaped regional natural gas prices?
- **Everyday / AI User:** How do current gasoline and natural gas prices in my state compare to this time last year?

## Contribute
Run `python3 scripts/workflow.py prompt eia-natural-gas-petroleum` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
