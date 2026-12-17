# FTA National Transit Database (NTD) (`fta-ntd`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Federal Transit Administration (U.S. DOT) (https://www.transit.dot.gov/ntd/ntd-data)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Transit agency (NTD ID), urbanized area (UZA), and state / Monthly (ridership) and annual (full financial, fleet, and safety modules)
- **Anticipated v1 issue families:** time-and-releases, rows-and-duplicates, geography-and-joins

## Initial caveat lead (unverified)
Agencies report annual finances on their own differing fiscal years (not calendar years), and combining Directly Operated and Purchased Transportation mode rows without care double-counts or mismatches service metrics.

## Civic questions this dataset answers
- **Journalist:** How far has our local bus and rail ridership recovered compared to 2019, and how much did operating cost per trip rise?
- **Policy / Nonprofit:** Which U.S. transit agencies face the steepest fiscal cliff as federal pandemic relief funds expire?
- **Everyday / AI User:** Is ridership on my city's public transit system growing or shrinking this year?

## Contribute
Run `python3 scripts/workflow.py prompt fta-ntd` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
