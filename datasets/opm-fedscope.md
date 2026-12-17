# OPM Federal Workforce Data (formerly FedScope) (`opm-fedscope`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Office of Personnel Management (OPM) (https://data.opm.gov/)
- **Domain:** Government Spending & Operations
- **Geography / Cadence:** Duty station state/CBSA, agency, sub-agency / Monthly / quarterly snapshots
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
OPM workforce data excludes the U.S. Postal Service, uniformed military, intelligence agencies, and many legislative/judicial employees, and masks duty stations for sensitive law-enforcement occupations.

## Civic questions this dataset answers
- **Journalist:** Which federal agencies and regional offices saw the sharpest headcount losses or retirement surges this year?
- **Policy / Nonprofit:** How do federal civilian pay grades, tenure, and STEM occupational shares vary across agencies and states?
- **Everyday / AI User:** How many federal civilian employees work in my state, and which agencies are the largest employers?

## Contribute
Run `python3 scripts/workflow.py prompt opm-fedscope` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
