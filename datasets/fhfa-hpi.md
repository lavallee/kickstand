# FHFA House Price Index (HPI) (`fhfa-hpi`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Housing Finance Agency (FHFA) (https://www.fhfa.gov/data/hpi)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** zip / quarterly
- **Anticipated v1 issue families:** source-and-scope, time-and-releases, statistics-and-safety

## Initial caveat lead (unverified)
FHFA HPI is a repeat-sales index covering only single-family homes with conforming Fannie Mae/Freddie Mac mortgages—excluding cash sales, jumbo loans, and new construction—and index values cannot be compared as dollar prices across areas.

## Civic questions this dataset answers
- **Journalist:** Which suburban ZIP codes experienced the sharpest home price appreciation or correction since 2020?
- **Policy / Nonprofit:** How has local home-price appreciation outpaced wage growth over the last 10 years across our metro?
- **Everyday / AI User:** How much have home prices in my ZIP code risen over the past five years?

## Contribute
Run `python3 scripts/workflow.py prompt fhfa-hpi` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
