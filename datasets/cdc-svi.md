# CDC/ATSDR Social Vulnerability Index (SVI) (`cdc-svi`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** CDC / Agency for Toxic Substances and Disease Registry (ATSDR) (https://www.atsdr.cdc.gov/placeandhealth/svi/index.html)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Census tract, county / Biennial (2000, 2010, 2014, 2016, 2018, 2020, 2022)
- **Anticipated v1 issue families:** missing-and-suppression, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
Missing or zero-population tracts are coded as -999 in numeric columns, which silently corrupts averages and rankings if not filtered, and percentile ranks shift between national and state-specific downloads.

## Civic questions this dataset answers
- **Journalist:** Did federal disaster recovery funds or heat-mitigation grants reach the highest-vulnerability census tracts after recent storms?
- **Policy / Nonprofit:** Which tracts in our service area rank in the top decile for both housing/transportation vulnerability and socioeconomic vulnerability?
- **Everyday / AI User:** What is the Social Vulnerability Index score for this neighborhood and which theme drives it?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-svi` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
