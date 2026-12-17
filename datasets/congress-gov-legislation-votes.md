# Congress.gov Legislative & Roll Call Votes (`congress-gov-legislation-votes`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Library of Congress (with U.S. House Clerk & U.S. Senate) (https://api.congress.gov/)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Federal (by member, state, congressional district) / Daily / near real-time during congressional sessions
- **Anticipated v1 issue families:** parsing-and-types, rows-and-duplicates, time-and-releases

## Initial caveat lead (unverified)
Bill numbers reset every two-year Congress, companion House/Senate bills carry different IDs, and voice votes or unanimous-consent passages are absent from roll-call vote records.

## Civic questions this dataset answers
- **Journalist:** How often did our delegation break with their party caucus on key appropriations and procedural votes?
- **Policy / Nonprofit:** Which bipartisan bills advance out of committee versus stalling after introduction across recent Congresses?
- **Everyday / AI User:** How did my senators and representative vote on a specific bill, and what bills have they sponsored?

## Contribute
Run `python3 scripts/workflow.py prompt congress-gov-legislation-votes` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
