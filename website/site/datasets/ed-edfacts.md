# EDFacts Graduation & Assessment Rates (`ed-edfacts`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Department of Education (https://www.ed.gov/edfacts)
- **Domain:** Education
- **Geography / Cadence:** School, school district (LEA), state / Annual
- **Anticipated v1 issue families:** missing-and-suppression, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
Privacy blur rules replace exact percentages with range strings like '60-69' or 'GE90' for small cohorts, and state assessment proficiency rates cannot be compared across states because every state sets its own test and cut score.

## Civic questions this dataset answers
- **Journalist:** Which high schools have persistent gaps between overall graduation rates and graduation rates for English learners or students with disabilities?
- **Policy / Nonprofit:** How do statewide math and reading proficiency rates track across Title I schools over time?
- **Everyday / AI User:** What is the four-year graduation rate at my local high school?

## Contribute
Run `python3 scripts/workflow.py prompt ed-edfacts` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
