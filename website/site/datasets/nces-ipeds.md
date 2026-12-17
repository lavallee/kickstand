# Integrated Postsecondary Education Data System (IPEDS) (`nces-ipeds`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** National Center for Education Statistics (NCES) (https://nces.ed.gov/ipeds/)
- **Domain:** Education
- **Geography / Cadence:** Institution (UNITID), state / Annual (3 collection cycles: Fall, Winter, Spring)
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, time-and-releases

## Initial caveat lead (unverified)
Traditional IPEDS graduation rates only track first-time, full-time degree-seeking freshmen—omitting transfer and part-time students who make up the majority at community colleges—and multi-campus systems sometimes report under parent UNITIDs.

## Civic questions this dataset answers
- **Journalist:** Which colleges have raised net tuition fastest while seeing six-year graduation rates stagnate?
- **Policy / Nonprofit:** How do Pell Grant recipient graduation rates and instructional spending per student compare across public regional universities?
- **Everyday / AI User:** What is the acceptance rate, average net price, and graduation rate at this college?

## Contribute
Run `python3 scripts/workflow.py prompt nces-ipeds` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
