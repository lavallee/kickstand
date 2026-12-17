# SAM.gov Entity Registrations & Exclusions (`sam-gov-entities-exclusions`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. General Services Administration (GSA) (https://sam.gov/data-services)
- **Domain:** Government Spending & Operations
- **Geography / Cadence:** Entity address, ZIP, congressional district, state, country / Daily / monthly public extracts
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
Entities that opt out of public search are silently omitted from public SAM extracts, and historical joins before April 2022 require crosswalking retired DUNS numbers to Unique Entity Identifiers (UEI).

## Civic questions this dataset answers
- **Journalist:** Are any newly debarred or excluded contractors still receiving subawards or state pass-through funds?
- **Policy / Nonprofit:** How has the 2022 DUNS-to-UEI transition affected small-business and minority-owned vendor participation?
- **Everyday / AI User:** Is a specific company actively registered to do federal business or listed on the federal debarment list?

## Contribute
Run `python3 scripts/workflow.py prompt sam-gov-entities-exclusions` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
