# SEC EDGAR Corporate Filings & XBRL Company Facts (`sec-edgar`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Securities and Exchange Commission (SEC) (https://www.sec.gov/edgar/sec-api-documentation)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Registrant (CIK), headquarters and state of incorporation / Continuous / real-time (10-K annual, 10-Q quarterly, 8-K event-driven)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
Company-specific XBRL extension tags, amended filings (10-K/A), restated prior-period facts, and staggered fiscal calendars mean naive queries on standard US-GAAP tags frequently misstate or duplicate figures.

## Civic questions this dataset answers
- **Journalist:** What CEO-to-median-worker pay ratios, material cybersecurity breaches, or political lobbying risks did local public companies disclose?
- **Policy / Nonprofit:** How much effective federal income tax did profitable Fortune 500 corporations actually pay relative to their reported pre-tax income?
- **Everyday / AI User:** What were this public company's revenue, net income, and executive compensation in its latest 10-K?

## Contribute
Run `python3 scripts/workflow.py prompt sec-edgar` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
