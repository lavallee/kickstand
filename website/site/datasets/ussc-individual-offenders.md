# U.S. Sentencing Commission Individual Offender Datafiles (`ussc-individual-offenders`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** United States Sentencing Commission (USSC) (https://www.ussc.gov/research/datafiles/commission-datafiles)
- **Domain:** Crime, Policing & Courts
- **Geography / Cadence:** Federal judicial district and circuit / Annual (by federal fiscal year)
- **Anticipated v1 issue families:** parsing-and-types, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
Judge identifiers are stripped from public datafiles, guideline variable definitions shift across amendment years, and life sentences are coded with sentinel values (e.g., 470 months) that distort naive averages.

## Civic questions this dataset answers
- **Journalist:** How wide are sentencing disparities between neighboring federal districts for identical drug or fraud guideline ranges?
- **Policy / Nonprofit:** How has the First Step Act affected mandatory minimum application and downward variance rates across circuits?
- **Everyday / AI User:** What is the average federal prison sentence for wire fraud or firearms offenses?

## Contribute
Run `python3 scripts/workflow.py prompt ussc-individual-offenders` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
