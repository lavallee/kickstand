# State School Performance & Accountability Reports [State Archetype] (`state-school-performance-reports`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** State Education Agencies (SEAs, e.g., NJDOE, NYSED, TEA, CDE) (https://eddataexpress.ed.gov/)
- **Domain:** Education
- **Geography / Cadence:** School, school district, state / Annual
- **Anticipated v1 issue families:** parsing-and-types, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
Each state uses different school IDs, suppression symbols ('*', 'N', '<10'), and workbook layouts that change across school years, and state-specific accountability grades cannot be compared across state lines.

## Civic questions this dataset answers
- **Journalist:** Which local schools show surging chronic absenteeism alongside flat or declining state test scores?
- **Policy / Nonprofit:** Which schools were newly identified for ESSA Comprehensive Support and Improvement (CSI) and what indicators triggered it?
- **Everyday / AI User:** What is my neighborhood elementary school's chronic absenteeism rate and state proficiency score?

## Contribute
Run `python3 scripts/workflow.py prompt state-school-performance-reports` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
