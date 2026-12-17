# MobilityData GTFS Public Transit Feeds Catalog (`mobility-database`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** MobilityData (https://mobilitydatabase.org/)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Transit stop point, route polyline, and agency bounding box / Rolling catalog (feeds update daily to quarterly)
- **Anticipated v1 issue families:** geography-and-joins, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
GTFS stop and route IDs are not guaranteed stable across feed versions, and schedule expansion requires parsing both `calendar.txt` and `calendar_dates.txt` exceptions plus post-midnight timestamps like `25:30:00`.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods lost frequent bus service after the transit agency's latest schedule cut?
- **Policy / Nonprofit:** What percentage of low-income residents in our metro live within a 10-minute walk of 15-minute-headway transit?
- **Everyday / AI User:** How often does the nearest bus route to my home actually run on weekday mornings?

## Contribute
Run `python3 scripts/workflow.py prompt mobility-database` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
