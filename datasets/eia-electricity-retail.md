# EIA Electricity Retail Sales, Revenue & Average Price (Form EIA-861 / 861M) (`eia-electricity-retail`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Energy Information Administration (U.S. DOE) (https://www.eia.gov/electricity/data/eia861/)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** Electric utility service territory (utility ID, state, customer sector) / Monthly (861M) and annual final (861)
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, statistics-and-safety

## Initial caveat lead (unverified)
In deregulated retail-choice states, bundled utilities, energy-only marketers, and delivery-only utilities appear in separate rows, so dividing revenue by sales without separating delivery and energy charges misstates effective retail rates.

## Civic questions this dataset answers
- **Journalist:** Which electric utilities raised residential electricity rates the fastest over the past five years?
- **Policy / Nonprofit:** How do residential electricity prices and reliability metrics (SAIDI/SAIFI) compare between investor-owned utilities and rural co-ops?
- **Everyday / AI User:** How does my electric utility's average residential rate compare to the state and national average?

## Contribute
Run `python3 scripts/workflow.py prompt eia-electricity-retail` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
