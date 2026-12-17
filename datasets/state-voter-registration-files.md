# State Voter Registration Files [State Archetype] (`state-voter-registration-files`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** State Secretaries of State / State Boards of Elections (https://www.ncsl.org/elections-and-campaigns/access-to-and-use-of-voter-registration-lists)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Individual voter address, precinct, district, county, state / Monthly to quarterly (varies by state)
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, parsing-and-types

## Initial caveat lead (unverified)
States differ sharply in access fees, PII redaction, party-registration fields, and whether inactive voters are retained in the main file, causing stale-roll denominators to distort turnout math.

## Civic questions this dataset answers
- **Journalist:** Are voter-roll purges disproportionately flagging young, newly registered, or urban voters as inactive?
- **Policy / Nonprofit:** How do turnout rates among newly registered voters differ by age cohort and mail-ballot enrollment?
- **Everyday / AI User:** How many active versus inactive registered voters are in my county by party affiliation?

## Contribute
Run `python3 scripts/workflow.py prompt state-voter-registration-files` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
