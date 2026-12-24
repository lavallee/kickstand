# USDA Census of Agriculture & NASS Quick Stats (`usda-nass-census`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Agriculture (NASS) (https://www.nass.usda.gov/AgCensus/)
- **Domain:** Economy & Labor
- **Geography / Cadence:** County, state, watershed, and ZIP code / Every 5 years (years ending in 2 and 7; Quick Stats annual/monthly)
- **Anticipated v1 issue families:** missing-and-suppression, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
USDA suppresses county cells with '(D)' (withheld to avoid disclosing individual farms) and '(Z)' (less than half the unit shown); treating '(D)' as zero understates concentrated agricultural counties, and the $1,000 sales farm definition is not inflation-adjusted across decades.

## Civic questions this dataset answers
- **Journalist:** How many small family farms disappeared in our county over the past decade, and how much farmland consolidated into large operations?
- **Policy / Nonprofit:** How do county crop acreage, irrigation water use, and producer demographics shift between the 2017 and 2022 Censuses of Agriculture?
- **Everyday / AI User:** How many farms and acres of farmland are in my county?

## Contribute
Run `python3 scripts/workflow.py prompt usda-nass-census` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
