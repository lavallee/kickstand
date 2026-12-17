# Fair Market Rents (FMR) and Small Area Fair Market Rents (SAFMR) (`hud-fmr`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Housing and Urban Development (HUD) (https://www.huduser.gov/portal/datasets/fmr.html)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** zip / annual
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, geography-and-joins

## Initial caveat lead (unverified)
FMRs represent the 40th percentile gross rent (including utilities) for recent movers—not median market asking rent—and HUD's custom Metro FMR Areas do not always match standard Census CBSAs.

## Civic questions this dataset answers
- **Journalist:** Where did HUD's housing voucher rent ceilings lag furthest behind actual market rents this year?
- **Policy / Nonprofit:** How many two-bedroom apartments in our ZIP codes are actually affordable to Section 8 voucher holders under SAFMR?
- **Everyday / AI User:** What is the HUD Fair Market Rent for a two-bedroom apartment in my ZIP code?

## Contribute
Run `python3 scripts/workflow.py prompt hud-fmr` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
