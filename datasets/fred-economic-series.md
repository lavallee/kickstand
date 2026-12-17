# Federal Reserve Economic Data (FRED) (`fred-economic-series`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Reserve Bank of St. Louis (https://fred.stlouisfed.org/)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** national / rolling
- **Anticipated v1 issue families:** time-and-releases, source-and-scope, statistics-and-safety

## Initial caveat lead (unverified)
FRED is an aggregator of 800,000+ series with mixed frequencies, units (levels vs. annualized percent change), and seasonal adjustments, and historical values are silently overwritten unless queried via ALFRED vintages.

## Civic questions this dataset answers
- **Journalist:** How have 30-year mortgage rates, credit card delinquencies, and real median wages moved together over the past two years?
- **Policy / Nonprofit:** How do regional inflation, interest rates, and state coincident indexes track our local economic outlook?
- **Everyday / AI User:** What is the current 30-year fixed mortgage rate and Federal Funds rate?

## Contribute
Run `python3 scripts/workflow.py prompt fred-economic-series` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
