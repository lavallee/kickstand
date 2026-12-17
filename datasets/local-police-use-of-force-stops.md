# Municipal Police Use-of-Force & Stops [Local Archetype] (`local-police-use-of-force-stops`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Municipal Police Departments / Police Data Initiative (https://www.policedatainitiative.org/datasets/)
- **Domain:** Crime, Policing & Courts
- **Geography / Cadence:** Incident coordinates, beat/precinct, municipality / Monthly to annual (varies by city)
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, missing-and-suppression

## Initial caveat lead (unverified)
Cities define reportable force inconsistently—some include pointing a firearm while others log only injuries—and one incident often spawns multiple rows across officers and subjects.

## Civic questions this dataset answers
- **Journalist:** Does a small fraction of officers account for a disproportionate share of serious use-of-force incidents in our city?
- **Policy / Nonprofit:** Did adopting a duty-to-intervene or chokehold ban measurably change force escalation levels?
- **Everyday / AI User:** How many use-of-force incidents did my local police department report last year, and what types of force were used?

## Contribute
Run `python3 scripts/workflow.py prompt local-police-use-of-force-stops` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
