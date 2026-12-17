# FCC National Broadband Map (Broadband Data Collection) (`fcc-broadband-map`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Communications Commission (FCC) (https://broadbandmap.fcc.gov/data-download/nationwide-data)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Broadband serviceable location (BSL), census block, county, state / Semi-annual (as of June 30 and December 31)
- **Anticipated v1 issue families:** source-and-scope, geography-and-joins, rows-and-duplicates

## Initial caveat lead (unverified)
Availability records are ISP-advertised maximum speeds rather than measured speeds, multiple technologies overlap per location ID, and the underlying CostQuest location fabric coordinates require a separate license to join.

## Civic questions this dataset answers
- **Journalist:** Which rural counties and low-income neighborhoods lack wired 100/20 Mbps broadband despite ISPs claiming coverage?
- **Policy / Nonprofit:** How many unserved and underserved locations in our state are eligible for federal BEAD broadband infrastructure grants?
- **Everyday / AI User:** Which internet providers and maximum speeds are actually available at my address or in my town?

## Contribute
Run `python3 scripts/workflow.py prompt fcc-broadband-map` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
