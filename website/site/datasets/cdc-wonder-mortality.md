# CDC WONDER Underlying Cause of Death (`cdc-wonder-mortality`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Disease Control and Prevention (CDC) / NCHS (https://wonder.cdc.gov/ucd-icd10.html)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** National, state, county / Annual (final); monthly/quarterly provisional releases
- **Anticipated v1 issue families:** missing-and-suppression, statistics-and-safety, time-and-releases

## Initial caveat lead (unverified)
Counts under 10 are suppressed and rates based on fewer than 20 deaths are flagged unreliable, causing naive sums of county rows to undercount state totals.

## Civic questions this dataset answers
- **Journalist:** How have age-adjusted overdose and suicide mortality rates changed across rural versus urban counties over the past decade?
- **Policy / Nonprofit:** Which counties show widening racial disparities in preventable cardiovascular or maternal mortality?
- **Everyday / AI User:** What are the leading causes of death in this county over the last five years?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-wonder-mortality` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
