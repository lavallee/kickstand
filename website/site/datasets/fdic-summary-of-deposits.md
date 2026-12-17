# FDIC Summary of Deposits (SOD) (`fdic-summary-of-deposits`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Federal Deposit Insurance Corporation (FDIC) (https://banks.data.fdic.gov/bankfind-suite/)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Bank branch (lat/lon, address, ZIP, county, MSA, state) / Annual (as of June 30, released October)
- **Anticipated v1 issue families:** source-and-scope, geography-and-joins, rows-and-duplicates

## Initial caveat lead (unverified)
Online-only banks and large corporate/brokered deposits are booked to a single headquarters branch—massively inflating local county deposit totals—and credit unions are completely excluded.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods have become banking deserts after waves of physical branch closures over the past decade?
- **Policy / Nonprofit:** How concentrated is local bank deposit market share in our county, and which institutions hold the most local deposits for CRA advocacy?
- **Everyday / AI User:** How many bank branches have closed in my county over the last five years?

## Contribute
Run `python3 scripts/workflow.py prompt fdic-summary-of-deposits` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
