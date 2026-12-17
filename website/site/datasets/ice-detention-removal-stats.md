# ICE Detention & Removal Statistics (`ice-detention-removal-stats`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Immigration and Customs Enforcement (ICE), Enforcement and Removal Operations (https://www.ice.gov/detain/detention-management)
- **Domain:** Immigration & Civil Rights
- **Geography / Cadence:** Detention facility, ERO area of responsibility (AOR), state, national / Biweekly (detention spreadsheets) and annual (ERO reports)
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
ICE spreadsheets publish fiscal year-to-date cumulative averages rather than clean monthly series, and 'criminality' categories group minor traffic or immigration-only offenses alongside serious convictions.

## Civic questions this dataset answers
- **Journalist:** What share of people held in private ICE detention centers have no criminal conviction?
- **Policy / Nonprofit:** How have Alternatives to Detention (ATD) monitoring enrollments grown relative to physical detention bed averages?
- **Everyday / AI User:** How many people are currently in ICE immigration detention, and where are the largest detention facilities located?

## Contribute
Run `python3 scripts/workflow.py prompt ice-detention-removal-stats` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
