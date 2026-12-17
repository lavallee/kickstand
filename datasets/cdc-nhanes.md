# National Health and Nutrition Examination Survey (NHANES) (`cdc-nhanes`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Disease Control and Prevention (CDC) / NCHS (https://www.cdc.gov/nchs/nhanes/)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** National only (public-use files) / Biennial (2-year cycles)
- **Anticipated v1 issue families:** statistics-and-safety, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
Joining interview, exam, and lab subfiles requires choosing the smallest subsample weight (WTINT2YR vs. WTMEC2YR vs. fasting weights), and the 2019–2020 cycle was disrupted by COVID-19 into a 2017–March 2020 pre-pandemic file.

## Civic questions this dataset answers
- **Journalist:** What share of U.S. adults have undiagnosed hypertension or elevated blood lead levels based on physical lab exams rather than self-reports?
- **Policy / Nonprofit:** How do dietary sodium intake and micronutrient deficiencies differ across income-to-poverty ratio brackets?
- **Everyday / AI User:** What is the nationally representative prevalence of obesity or elevated A1C among U.S. adults?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-nhanes` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
