# State Property Insurance Rate Filings (NAIC SERFF Filing Access) [State Archetype] (`state-property-insurance-rate-filings`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** State Departments of Insurance via NAIC SERFF Filing Access (https://filingaccess.serff.com/)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** State and insurer rating territory / ZIP code (varies by filing) / Rolling as insurers file rate changes
- **Anticipated v1 issue families:** source-and-scope, parsing-and-types, missing-and-suppression

## Initial caveat lead (unverified)
Because insurance is state-regulated, SERFF public access, redaction rules, and rate-impact fields vary widely across all 50 states, with key actuarial exhibits buried inside unstructured PDFs and Excel workbooks.

## Civic questions this dataset answers
- **Journalist:** Which homeowners insurers requested double-digit rate hikes in our state this year, and how much did regulators approve?
- **Policy / Nonprofit:** How strongly do requested property insurance rate increases correlate with county-level wildfire and hail risk?
- **Everyday / AI User:** Why did my homeowners insurance company raise rates in my state this year?

## Contribute
Run `python3 scripts/workflow.py prompt state-property-insurance-rate-filings` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
