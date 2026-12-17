# FERC Electric Quarterly Reports (EQR) & Hydropower Project Inventory (`ferc-eqr-hydropower`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** Federal Energy Regulatory Commission (https://www.ferc.gov/electric-quarterly-reports-eqr)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** Wholesale trading hub / balancing authority and dam project point (state, river) / Quarterly (EQR) and rolling updates (Hydropower)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
EQR transaction tables contain hundreds of millions of rows with unstandardized contract-product strings and refilings that supersede earlier quarterly submissions, while ERCOT (most of Texas) is outside FERC's wholesale jurisdiction.

## Civic questions this dataset answers
- **Journalist:** Which wholesale power marketers charged the highest electricity prices during extreme heatwaves or winter grid emergencies?
- **Policy / Nonprofit:** Which FERC-licensed hydroelectric dams are approaching 30-to-50-year relicensing deadlines on major fish-bearing rivers?
- **Everyday / AI User:** Which hydroelectric dams operate on rivers in my state, and when do their federal licenses expire?

## Contribute
Run `python3 scripts/workflow.py prompt ferc-eqr-hydropower` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
