# FRA Rail Equipment Accidents & Highway-Rail Grade Crossing Incidents (`fra-rail-safety`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Railroad Administration (U.S. DOT) (https://safetydata.fra.dot.gov/OfficeofSafety/publicsite/on_the_fly_download.aspx)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Grade crossing ID (lat/lon, county, state) and railroad subdivision / Monthly (60–90 day lag)
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, source-and-scope

## Initial caveat lead (unverified)
Multi-railroad accidents generate separate filing rows from each involved carrier that must be deduplicated by accident ID, and FRA's monetary reporting threshold rises periodically for inflation, shifting long-run counts.

## Civic questions this dataset answers
- **Journalist:** Which freight railroads and rail corridors had the highest derailment and hazardous-materials release rates last year?
- **Policy / Nonprofit:** Which unguarded highway-rail grade crossings account for the most recurring vehicle collisions and fatalities?
- **Everyday / AI User:** Have there been train derailments or crossing crashes near my town in the last five years?

## Contribute
Run `python3 scripts/workflow.py prompt fra-rail-safety` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
