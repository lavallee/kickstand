# EEOC Charge & EEO-1 Workforce Statistics (`eeoc-charges-eeo1`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Equal Employment Opportunity Commission (EEOC) (https://www.eeoc.gov/data)
- **Domain:** Immigration & Civil Rights
- **Geography / Cadence:** State, CBSA, NAICS industry, national / Annual
- **Anticipated v1 issue families:** rows-and-duplicates, missing-and-suppression, source-and-scope

## Initial caveat lead (unverified)
A single EEOC charge can allege multiple statutory bases so base counts sum to more than total charges, and public EEO-1 aggregates suppress small industry-geography cells and cover only private employers with 100+ workers.

## Civic questions this dataset answers
- **Journalist:** Which industries have the widest representation gaps in executive roles or the steepest rise in retaliation and ADA charges?
- **Policy / Nonprofit:** What share of workplace discrimination charges filed with the EEOC result in monetary relief versus no-cause findings?
- **Everyday / AI User:** What are the most common types of workplace discrimination complaints filed in my state?

## Contribute
Run `python3 scripts/workflow.py prompt eeoc-charges-eeo1` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
