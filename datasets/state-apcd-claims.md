# State All-Payer Claims Databases (APCD) [State Archetype] (`state-apcd-claims`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** State Health Data Agencies (tracked via APCD Council / NAHDO) (https://www.apcdcouncil.org/state/map)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** State, county, ZIP, provider (varies by state public release) / Quarterly to annual (varies by state)
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, geography-and-joins

## Initial caveat lead (unverified)
Following the 2016 Gobeille v. Liberty Mutual Supreme Court ruling, self-insured ERISA employer plans are exempt from mandatory state APCD reporting, leaving large, non-random gaps in commercial coverage.

## Civic questions this dataset answers
- **Journalist:** How much do commercial insurers pay different hospitals in the same city for identical procedures like C-sections or MRIs?
- **Policy / Nonprofit:** Where are out-of-pocket medical costs and low-value care concentrated across commercial, Medicaid, and Medicare Advantage plans?
- **Everyday / AI User:** What is the typical allowed price for an MRI or knee replacement at hospitals in my state?

## Contribute
Run `python3 scripts/workflow.py prompt state-apcd-claims` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
