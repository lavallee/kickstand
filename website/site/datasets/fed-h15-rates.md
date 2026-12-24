# Federal Reserve H.15 Selected Interest Rates (Treasury Constant Maturity) (`fed-h15-rates`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Board of Governors of the Federal Reserve System (https://www.federalreserve.gov/releases/h15/)
- **Domain:** Economy & Labor
- **Geography / Cadence:** National (daily, weekly, monthly, annual benchmarks) / Daily (business days)
- **Anticipated v1 issue families:** parsing-and-types, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
Daily H.15 series encode market holidays as 'ND' (no data) strings, mix nominal Treasury Constant Maturity yields with TIPS real yields, and require explicit business-day vs. calendar-month averaging choices.

## Civic questions this dataset answers
- **Journalist:** How do today's 10-year Treasury and prime borrowing rates compare to the pre-2022 decade for municipal and home borrowers?
- **Policy / Nonprofit:** How should we align daily H.15 benchmark yields with monthly housing or municipal-bond issuance series?
- **Everyday / AI User:** What was the 10-year Treasury interest rate on a specific date or year?

## Contribute
Run `python3 scripts/workflow.py prompt fed-h15-rates` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
