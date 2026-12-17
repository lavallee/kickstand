# Civil Rights Data Collection (CRDC) (`ed-crdc`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Education Office for Civil Rights (OCR) (https://civilrightsdata.ed.gov/)
- **Domain:** Education
- **Geography / Cadence:** School, school district (LEA), state / Biennial (odd school years, with ~2-year publication lag)
- **Anticipated v1 issue families:** missing-and-suppression, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
Negative sentinel integers (-3, -5, -6, -8, -9) encode skipped, suppressed, or not-applicable cells inside numeric columns and must be recoded to null before summing or calculating rates.

## Civic questions this dataset answers
- **Journalist:** Which school districts have the starkest racial or disability disparities in out-of-school suspensions, school arrests, and restraint?
- **Policy / Nonprofit:** Do high-poverty high schools in our state offer equitable access to calculus, physics, AP courses, and school counselors?
- **Everyday / AI User:** How many suspensions, referrals to law enforcement, and AP classes were reported at my local high school?

## Contribute
Run `python3 scripts/workflow.py prompt ed-crdc` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
