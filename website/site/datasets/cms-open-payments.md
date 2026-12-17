# CMS Open Payments (Sunshine Act) (`cms-open-payments`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://openpaymentsdata.cms.gov/)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Recipient (NPI / teaching hospital), ZIP, state / Annual (published June 30, refreshed in January)
- **Anticipated v1 issue families:** rows-and-duplicates, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
General, research, and ownership payments live in separate files with different schemas, covered recipient types expanded in 2021 to include NPs and PAs, and disputed or delayed-publication records revise prior years.

## Civic questions this dataset answers
- **Journalist:** How much did pharmaceutical and device makers pay local physicians and teaching hospitals for speaking, consulting, and meals?
- **Policy / Nonprofit:** Is there a correlation between industry payments to specialists and prescribing volume for newly launched drugs?
- **Everyday / AI User:** Has my doctor or local hospital received payments from drug or medical device companies?

## Contribute
Run `python3 scripts/workflow.py prompt cms-open-payments` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
