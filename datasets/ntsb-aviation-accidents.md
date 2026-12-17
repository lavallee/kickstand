# NTSB CAROL Aviation Accident & Incident Database (`ntsb-aviation-accidents`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** National Transportation Safety Board (https://data.ntsb.gov/carol-main-public/basic-search)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Accident site (lat/lon, city, state, airport) / Rolling (preliminary within weeks; final probable cause 12–24 months later)
- **Anticipated v1 issue families:** time-and-releases, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
Recent accidents remain in preliminary status for a year or more without finalized probable cause, and multi-aircraft collisions produce multiple aircraft rows sharing one NTSB event ID.

## Civic questions this dataset answers
- **Journalist:** How many fatal general aviation or charter crashes involved a specific aircraft model or operator over the last decade?
- **Policy / Nonprofit:** What share of U.S. aviation fatalities occur in Part 121 commercial airlines versus Part 91 general aviation?
- **Everyday / AI User:** What were the most recent NTSB-investigated plane crashes in my state?

## Contribute
Run `python3 scripts/workflow.py prompt ntsb-aviation-accidents` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
