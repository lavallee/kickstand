# Local School District Budgets & Financial Reports [Local Archetype] (`local-school-district-budgets`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Local School Districts & State Departments of Education (federal counterpart: Census F-33) (https://www.census.gov/programs-surveys/school-finances.html)
- **Domain:** Education
- **Geography / Cadence:** School district (LEA), municipality / Annual (fiscal year)
- **Anticipated v1 issue families:** parsing-and-types, source-and-scope, geography-and-joins

## Initial caveat lead (unverified)
Local budget documents mix proposed, revised, and audited actual figures—often excluding capital debt service or state-paid pension contributions—and district boundaries rarely align cleanly with municipal borders.

## Civic questions this dataset answers
- **Journalist:** How much of a district's proposed budget increase is driven by health insurance, special education, or administrative overhead versus classroom instruction?
- **Policy / Nonprofit:** How do local property tax levies, state equalization aid, and per-pupil expenditures compare across neighboring districts?
- **Everyday / AI User:** How much does my local school district spend per student and where does the funding come from?

## Contribute
Run `python3 scripts/workflow.py prompt local-school-district-budgets` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
