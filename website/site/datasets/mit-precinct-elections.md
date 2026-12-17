# MIT Election Data + Science Lab Precinct Returns (`mit-precinct-elections`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** MIT Election Data and Science Lab (MEDSL) (https://electionlab.mit.edu/data)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Voting precinct, county, congressional/legislative district, state / Biennial (post-election releases)
- **Anticipated v1 issue families:** geography-and-joins, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
Many counties report mail-in, absentee, and provisional ballots in countywide pseudo-precincts rather than geographic precincts, breaking joins to VTD shapefiles and understating precinct turnout.

## Civic questions this dataset answers
- **Journalist:** How did suburban precincts swing between the 2020 and 2024 presidential elections?
- **Policy / Nonprofit:** Where is ticket-splitting between presidential and down-ballot Senate or House races most pronounced?
- **Everyday / AI User:** How did my neighborhood precinct vote in the last presidential and congressional elections?

## Contribute
Run `python3 scripts/workflow.py prompt mit-precinct-elections` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
