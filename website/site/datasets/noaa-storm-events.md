# NOAA Storm Events Database (`noaa-storm-events`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** NOAA National Centers for Environmental Information (NCEI) (https://www.ncdc.noaa.gov/stormevents/)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** County, NWS Forecast Zone, and event start/end lat/lon / Monthly (roughly 75–90 day lag after event month)
- **Anticipated v1 issue families:** parsing-and-types, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
Damage fields use string suffixes like 'K', 'M', and 'B' (with blanks meaning unestimated rather than zero), and pre-1996 records only consistently logged tornadoes, hail, and thunderstorm winds while mixing county FIPS with non-county NWS forecast zones.

## Civic questions this dataset answers
- **Journalist:** How much property damage and how many fatalities have severe convective storms caused in our state over the last decade?
- **Policy / Nonprofit:** Which counties face the highest frequency of flash floods and damaging hailstorms across seasons?
- **Everyday / AI User:** What were the most destructive storms to hit my county in the last ten years?

## Contribute
Run `python3 scripts/workflow.py prompt noaa-storm-events` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
