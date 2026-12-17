# U.S. Department of Education College Scorecard (`ed-college-scorecard`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Education (https://collegescorecard.ed.gov/data/)
- **Domain:** Education
- **Geography / Cadence:** Institution (UNITID / OPEID), field-of-study (CIP), state / Annual
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, rows-and-duplicates

## Initial caveat lead (unverified)
Earnings and debt metrics cover only Title IV federal financial aid recipients—not all students—and are frequently reported at the 6-digit OPEID level, which merges branch campuses that have distinct UNITIDs.

## Civic questions this dataset answers
- **Journalist:** Which for-profit and nonprofit degree programs leave graduates with median debt exceeding their post-graduation earnings?
- **Policy / Nonprofit:** How do median earnings four years after completion vary by major and institution type for federal aid recipients?
- **Everyday / AI User:** What do graduates of this university typically earn and how much student debt do they carry?

## Contribute
Run `python3 scripts/workflow.py prompt ed-college-scorecard` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
