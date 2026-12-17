# SSA OASDI & SSI Beneficiaries by County and ZIP (`ssa-oasdi-ssi-county-zip`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Social Security Administration (SSA) (https://www.ssa.gov/policy/docs/statcomps/)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** County, ZIP code, congressional district, state / Annual (December snapshot)
- **Anticipated v1 issue families:** geography-and-joins, missing-and-suppression, parsing-and-types

## Initial caveat lead (unverified)
ZIP-level tables use USPS mailing ZIPs (including PO boxes) rather than Census ZCTAs, suppress small cells with '*', and are distributed in formatted Excel sheets requiring header cleanup.

## Civic questions this dataset answers
- **Journalist:** Which counties rely most heavily on Social Security retirement and disability (SSDI/SSI) checks as a share of local household income?
- **Policy / Nonprofit:** Where are low-income elderly and disabled SSI recipients concentrated for legal aid and benefits-navigation outreach?
- **Everyday / AI User:** How many people in my county or ZIP code receive Social Security or SSI benefits?

## Contribute
Run `python3 scripts/workflow.py prompt ssa-oasdi-ssi-county-zip` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
