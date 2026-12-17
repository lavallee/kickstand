# BTS Local Area Transportation Characteristics for Households (LATCH) (`bts-latch`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Bureau of Transportation Statistics (https://www.bts.gov/latch)
- **Domain:** Transportation & Infrastructure
- **Geography / Cadence:** Census tract / Periodic (aligned with National Household Travel Survey waves)
- **Anticipated v1 issue families:** statistics-and-safety, time-and-releases, source-and-scope

## Initial caveat lead (unverified)
LATCH estimates are small-area statistical models combining the National Household Travel Survey (NHTS) with ACS covariates—not direct tract-level odometer or GPS measurements—and reflect the NHTS survey wave rather than post-pandemic real-time traffic.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods in our metro drive the most miles per household each day because transit alternatives are scarce?
- **Policy / Nonprofit:** How do modeled daily vehicle miles traveled and household trip counts vary across urban, suburban, and rural Census tracts?
- **Everyday / AI User:** How many miles does an average household drive per day in my neighborhood?

## Contribute
Run `python3 scripts/workflow.py prompt bts-latch` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
