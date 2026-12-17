# CMS Medicare Part D Prescribers by Provider and Drug (`cms-medicare-part-d-prescribers`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://data.cms.gov/provider-summary-by-type-of-service/medicare-part-d-prescribers)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Provider (NPI), ZIP, city, state / Annual (approx. 18-month lag)
- **Anticipated v1 issue families:** missing-and-suppression, source-and-scope, statistics-and-safety

## Initial caveat lead (unverified)
Provider-drug rows with 10 or fewer claims are suppressed and total drug cost reflects gross point-of-sale prices before confidential manufacturer rebates.

## Civic questions this dataset answers
- **Journalist:** Which prescribers and specialties account for outlier opioid or high-cost brand-name drug spending in Medicare Part D?
- **Policy / Nonprofit:** How much could Medicare save if generic substitution rates in low-performing states matched national benchmarks?
- **Everyday / AI User:** What are the most prescribed and highest-cost Medicare Part D drugs in my state?

## Contribute
Run `python3 scripts/workflow.py prompt cms-medicare-part-d-prescribers` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
