# Federal Audit Clearinghouse (FAC) Single Audits (`fac-single-audits`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. General Services Administration (GSA) (https://www.fac.gov/)
- **Domain:** Government Spending & Operations
- **Geography / Cadence:** Auditee entity (state/local government, tribe, university, nonprofit) by state/ZIP / Continuous (per auditee fiscal year)
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, rows-and-duplicates

## Initial caveat lead (unverified)
The mandatory Single Audit threshold rose from $750,000 to $1,000,000 for fiscal years starting October 1, 2024, creating a coverage break, and Census-to-GSA migration split pre-2016 archives from the modern API.

## Civic questions this dataset answers
- **Journalist:** Which local school districts or nonprofits receiving millions in federal grants had repeat material weaknesses or questioned costs?
- **Policy / Nonprofit:** What share of pass-through federal grant recipients experience audit findings across HUD or HHS Assistance Listing Numbers?
- **Everyday / AI User:** Did my city government or local university have any federal audit findings in its latest Single Audit?

## Contribute
Run `python3 scripts/workflow.py prompt fac-single-audits` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
