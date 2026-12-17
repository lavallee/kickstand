# FDIC Institution Directory & Bank Call Reports (FFIEC 031/041/051) (`fdic-institution-call-reports`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Federal Deposit Insurance Corporation (FDIC) / FFIEC (https://banks.data.fdic.gov/bankfind-suite/)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Institution (CERT / RSSD ID), headquarters state/county / Quarterly (financials); weekly/ongoing (institution directory)
- **Anticipated v1 issue families:** time-and-releases, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
Income statement items are reported year-to-date cumulative rather than standalone quarterly—requiring Q-over-Q differencing—and dollar amounts are reported in thousands while mergers break single-CERT time series.

## Civic questions this dataset answers
- **Journalist:** Which regional banks have the highest exposure to commercial real estate loans, uninsured deposits, or unrealized bond losses?
- **Policy / Nonprofit:** How has community bank consolidation affected small-business and agricultural lending volumes?
- **Everyday / AI User:** Is my local bank financially healthy, and how large are its assets and uninsured deposits?

## Contribute
Run `python3 scripts/workflow.py prompt fdic-institution-call-reports` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
