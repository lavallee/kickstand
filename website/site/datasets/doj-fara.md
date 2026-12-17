# DOJ FARA Foreign Agents Registration (`doj-fara`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Department of Justice, National Security Division (FARA Unit) (https://www.justice.gov/nsd-fara)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Federal / foreign principal country / Continuous (6-month supplemental statements and short-form filings)
- **Anticipated v1 issue families:** parsing-and-types, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
Bulk CSV tables cover registration metadata while actual disbursements, political contacts, and contracts are largely trapped in unstructured PDF supplemental statements.

## Civic questions this dataset answers
- **Journalist:** Which US PR and law firms are registered to represent foreign governments, and how much were they paid?
- **Policy / Nonprofit:** How do foreign-principal lobbying outlays under FARA compare to domestic LDA filings on trade and sanctions?
- **Everyday / AI User:** Which registered foreign agents represent a given country in the United States?

## Contribute
Run `python3 scripts/workflow.py prompt doj-fara` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
