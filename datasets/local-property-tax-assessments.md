# Municipal Property Tax Assessments (Local Archetype) (`local-property-tax-assessments`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** County & Municipal Assessor Offices (e.g., NYC DOF, Cook County Assessor) (https://www.nyc.gov/site/finance/property/property-assessment-roll-archives.page)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** parcel/local / annual
- **Anticipated v1 issue families:** source-and-scope, parsing-and-types, geography-and-joins

## Initial caveat lead (unverified)
Assessed value is rarely equal to market value due to statutory assessment ratios, caps (like California Prop 13), and multi-year reassessment cycles, and parcel IDs change whenever lots split or merge.

## Civic questions this dataset answers
- **Journalist:** Are lower-value homes systematically over-assessed relative to luxury properties in our county's property tax roll?
- **Policy / Nonprofit:** Which LLCs own the largest portfolios of single-family rental parcels in gentrifying neighborhoods?
- **Everyday / AI User:** How does my home's assessed value compare to similar houses on my block?

## Contribute
Run `python3 scripts/workflow.py prompt local-property-tax-assessments` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
