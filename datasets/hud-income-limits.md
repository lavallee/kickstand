# HUD Income Limits (Area Median Income / 30%, 50%, 80% AMI) (`hud-income-limits`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Housing and Urban Development (https://www.huduser.gov/portal/datasets/il.html)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** HUD Metro FMR Area (HMFA) & nonmetropolitan county (by household size 1–8) / Annual (spring fiscal-year release)
- **Anticipated v1 issue families:** source-and-scope, geography-and-joins, statistics-and-safety

## Initial caveat lead (unverified)
HUD caps annual Income Limit increases/decreases (e.g., 5% floor / max(10%, 2x national median change) cap) and uses custom HMFAs rather than raw Census CBSAs, so HUD's '80% AMI' often does not equal 80% of raw ACS median family income.

## Civic questions this dataset answers
- **Journalist:** How much can a four-person family earn in our metro and still qualify for affordable housing or Section 8 vouchers—and did HUD's cap jump faster than local wages?
- **Policy / Nonprofit:** How do HUD's 30%, 50%, and 80% AMI thresholds compare to actual renter household incomes across split HUD Metro FMR Areas?
- **Everyday / AI User:** What is the 80% Area Median Income limit for a family of four in my county this year?

## Contribute
Run `python3 scripts/workflow.py prompt hud-income-limits` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
