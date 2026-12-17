# CFPB Consumer Complaint Database (`cfpb-consumer-complaints`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Consumer Financial Protection Bureau (CFPB) (https://www.consumerfinance.gov/data-research/consumer-complaints/)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** ZIP code (first 3–5 digits), state / Daily
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, geography-and-joins

## Initial caveat lead (unverified)
Complaints are unverified consumer submissions without customer-base denominators—making raw totals favor large firms—and the last two digits of ZIP codes are masked ('XX') in sparse areas while product taxonomies changed in 2017.

## Civic questions this dataset answers
- **Journalist:** Which credit bureaus, mortgage servicers, or fintech apps are generating sudden spikes in consumer complaints and untimely responses?
- **Policy / Nonprofit:** What debt collection and credit reporting problems are most commonly reported by residents in majority-minority ZIP codes?
- **Everyday / AI User:** What are the most common consumer complaints filed against this bank or lender?

## Contribute
Run `python3 scripts/workflow.py prompt cfpb-consumer-complaints` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
