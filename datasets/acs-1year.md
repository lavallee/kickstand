# American Community Survey (ACS) 1-Year Estimates (`acs-1year`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/acs/data.html)
- **Domain:** Demographics & Vital Stats
- **Geography / Cadence:** county / annual
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, missing-and-suppression

## Initial caveat lead (unverified)
ACS 1-Year covers only geographies with 65,000+ residents—silently dropping most rural counties—and the standard 2020 1-year release does not exist due to COVID-19 collection disruptions.

## Civic questions this dataset answers
- **Journalist:** How much did remote-work rates and median rents shift in major cities immediately after the pandemic?
- **Policy / Nonprofit:** Did child poverty in our county rise after federal tax credit expansions expired last year?
- **Everyday / AI User:** What was the average commute time and uninsured rate in Austin last year?

## Contribute
Run `python3 scripts/workflow.py prompt acs-1year` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
