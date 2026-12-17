# EOIR / TRAC Immigration Court Proceedings (`eoir-trac-immigration-court`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Justice, Executive Office for Immigration Review (EOIR) / TRAC Syracuse (https://www.justice.gov/eoir/foia-library-0)
- **Domain:** Immigration & Civil Rights
- **Geography / Cadence:** Immigration court, hearing location, judge, state / Monthly (EOIR FOIA Library bulk dumps)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, source-and-scope

## Initial caveat lead (unverified)
The EOIR FOIA dump is a normalized multi-table relational archive with tab-delimited quoting quirks where one case (`idncase`) spawns multiple proceedings (`idnproceeding`) across venue transfers and reopenings.

## Civic questions this dataset answers
- **Journalist:** Why do asylum grant rates vary from under 10% to over 80% between judges in the same immigration court?
- **Policy / Nonprofit:** How strongly does legal representation predict asylum outcomes and in-absentia removal orders across nationalities?
- **Everyday / AI User:** How large is the current US immigration court backlog, and what is the average wait time for a hearing?

## Contribute
Run `python3 scripts/workflow.py prompt eoir-trac-immigration-court` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
