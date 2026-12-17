# Senate LDA Lobbying Disclosure Database (`senate-lda-lobbying`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Secretary of the U.S. Senate / Clerk of the U.S. House (https://lda.gov/)
- **Domain:** Elections, Finance & Lobbying
- **Geography / Cadence:** Federal (with registrant/client addresses) / Quarterly (LD-2) and semiannual (LD-203)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
Quarterly filings include both original reports and superseding amendments that must be deduplicated, and spending amounts are rounded to the nearest $10,000 with sub-$5,000 quarters reported as zero.

## Civic questions this dataset answers
- **Journalist:** Which defense contractors and AI firms ramped up federal lobbying spending ahead of major legislation?
- **Policy / Nonprofit:** How often do former congressional staffers register as lobbyists under the revolving-door disclosures?
- **Everyday / AI User:** How much did a specific corporation spend on federal lobbying last year, and which bills did it target?

## Contribute
Run `python3 scripts/workflow.py prompt senate-lda-lobbying` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
