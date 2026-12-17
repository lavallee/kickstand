# ACF TANF & Child Care (CCDF) Caseload Data (`acf-tanf-childcare`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Administration for Children and Families (ACF / HHS) (https://www.acf.hhs.gov/ofa/data)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** National, state, territory / Quarterly / annual
- **Anticipated v1 issue families:** source-and-scope, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
TANF caseloads include Separate State Program (SSP-MOE) families in some tables and exclude them in others, and spreadsheets mix fiscal-year and calendar-year monthly columns with frequent retroactive state revisions.

## Civic questions this dataset answers
- **Journalist:** What share of TANF block grant dollars actually goes to direct cash assistance for poor families versus other state budget lines?
- **Policy / Nonprofit:** How many low-income children receive federal CCDF child care subsidies in each state compared to eligible need?
- **Everyday / AI User:** How many families in my state receive TANF cash assistance and how has enrollment changed?

## Contribute
Run `python3 scripts/workflow.py prompt acf-tanf-childcare` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
