# FDA Adverse Event Reporting System (FAERS) (`fda-faers`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Food and Drug Administration (FDA) (https://www.fda.gov/drugs/drug-approvals-and-databases/fda-adverse-event-reporting-system-faers-public-dashboard)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Country / reporter country (no sub-national US geography) / Quarterly
- **Anticipated v1 issue families:** rows-and-duplicates, statistics-and-safety, source-and-scope

## Initial caveat lead (unverified)
FAERS contains unverified, duplicate follow-up case versions without a denominator of total patients exposed, so raw report counts cannot be used to calculate drug incidence rates or prove causation.

## Civic questions this dataset answers
- **Journalist:** What serious adverse events are being reported most frequently for newly approved weight-loss or immunotherapy drugs?
- **Policy / Nonprofit:** How do consumer-submitted versus healthcare-professional-submitted adverse event reports differ for generic drug safety signals?
- **Everyday / AI User:** What side effects have been reported to the FDA for this prescription medication?

## Contribute
Run `python3 scripts/workflow.py prompt fda-faers` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
