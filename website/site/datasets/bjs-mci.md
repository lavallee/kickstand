# BJS Mortality in Correctional Institutions (MCI / Deaths in Custody) (`bjs-mci`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Bureau of Justice Statistics (BJS) (https://bjs.ojp.gov/data-collection/mortality-correctional-institutions-mci-formerly-deaths-custody-reporting-program)
- **Domain:** Crime, Policing & Courts
- **Geography / Cadence:** State prison systems and local jail jurisdictions (national/state tables) / Annual (multi-year release lag)
- **Anticipated v1 issue families:** time-and-releases, missing-and-suppression, source-and-scope

## Initial caveat lead (unverified)
BJS paused public MCI releases after 2019 data while transitioning Death in Custody Reporting Act collections, and jail mortality rates require average daily population rather than total admissions as the denominator.

## Civic questions this dataset answers
- **Journalist:** Have suicide and overdose mortality rates inside county jails risen faster than in state prisons?
- **Policy / Nonprofit:** How do age-adjusted mortality rates in correctional custody compare to the general population by cause of death?
- **Everyday / AI User:** What are the leading causes of death for people held in US jails and state prisons?

## Contribute
Run `python3 scripts/workflow.py prompt bjs-mci` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
