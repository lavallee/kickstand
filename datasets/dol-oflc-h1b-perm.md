# DOL OFLC H-1B & PERM Labor Certification Disclosures (`dol-oflc-h1b-perm`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Labor, Office of Foreign Labor Certification (OFLC) (https://www.dol.gov/agencies/eta/foreign-labor/performance)
- **Domain:** Immigration & Civil Rights
- **Geography / Cadence:** Worksite city/county/state/ZIP, employer headquarters / Quarterly (cumulative by federal fiscal year)
- **Anticipated v1 issue families:** source-and-scope, parsing-and-types, rows-and-duplicates

## Initial caveat lead (unverified)
H-1B LCA certifications measure employer demand—including multi-worker filings, renewals, and lottery non-selects—rather than actual USCIS visa approvals, and wage units mix hourly, monthly, and annual figures.

## Civic questions this dataset answers
- **Journalist:** Which staffing firms and tech companies file the most H-1B applications at Level 1 entry-level prevailing wages?
- **Policy / Nonprofit:** How do offered wages for H-1B and PERM workers compare to local OEWS median wages by occupation and metro?
- **Everyday / AI User:** Which employers sponsor the most H-1B and green-card PERM roles in my metro area, and what salaries do they offer?

## Contribute
Run `python3 scripts/workflow.py prompt dol-oflc-h1b-perm` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
