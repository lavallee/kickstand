# OSHA Severe Injury Reports (SIR) (`osha-severe-injury`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Occupational Safety and Health Administration (OSHA) (https://www.osha.gov/severeinjury)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** facility / rolling
- **Anticipated v1 issue families:** source-and-scope, parsing-and-types, rows-and-duplicates

## Initial caveat lead (unverified)
Federal OSHA's SIR database excludes establishments in State Plan states (such as California, Washington, and Michigan), and unstandardized employer names split a single company across dozens of spelling variants.

## Civic questions this dataset answers
- **Journalist:** Which employers in our state reported the most amputations and hospitalizations over the past three years?
- **Policy / Nonprofit:** What machinery or heat-related hazards are driving severe workplace injuries in local manufacturing and logistics?
- **Everyday / AI User:** Have there been any serious workplace hospitalizations or amputations reported at this facility?

## Contribute
Run `python3 scripts/workflow.py prompt osha-severe-injury` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
