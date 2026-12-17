# NCUA Credit Union Call Reports (Form 5300) (`ncua-call-reports`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** National Credit Union Administration (NCUA) (https://ncua.gov/analysis/credit-union-corporate-call-report-data/quarterly-data)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Credit union (Charter Number), headquarters city/state/ZIP / Quarterly
- **Anticipated v1 issue families:** parsing-and-types, time-and-releases, source-and-scope

## Initial caveat lead (unverified)
Quarterly ZIP archives split accounts across dozens of relational CSVs keyed by opaque numeric ACCT_XXXX codes whose definitions and availability change across quarters and asset-size tiers.

## Civic questions this dataset answers
- **Journalist:** Which credit unions have rising auto-loan delinquencies or are paying high executive compensation while charging overdraft fees?
- **Policy / Nonprofit:** How well are Low-Income Designated and CDFI credit unions serving underbanked communities compared to commercial banks?
- **Everyday / AI User:** How large is my credit union and what are its loan delinquency and net worth ratios?

## Contribute
Run `python3 scripts/workflow.py prompt ncua-call-reports` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
