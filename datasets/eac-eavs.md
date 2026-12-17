# EAC Election Administration and Voting Survey (EAVS) (`eac-eavs`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Election Assistance Commission (EAC) (https://www.eac.gov/research-and-data/datasets-codebooks-and-surveys)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Local election jurisdiction (county or municipality), state / Biennial (even-year federal general elections)
- **Anticipated v1 issue families:** missing-and-suppression, geography-and-joins, parsing-and-types

## Initial caveat lead (unverified)
New England and Midwest states report at the town/municipality level rather than county level, and sentinel codes (-88, -99, -999) for 'Not Applicable' or 'Data Not Available' will corrupt sums if left as integers.

## Civic questions this dataset answers
- **Journalist:** Which counties had the highest mail-ballot rejection rates and provisional ballot rejections in the last election?
- **Policy / Nonprofit:** How do voter-roll removal rates and polling-place closures vary across jurisdictions covered by former VRA preclearance?
- **Everyday / AI User:** What percentage of mail-in ballots were rejected in my county during the last federal election?

## Contribute
Run `python3 scripts/workflow.py prompt eac-eavs` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
