# CMS Nursing Home Provider Info, Staffing & Deficiencies (`cms-nursing-home-compare`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://data.cms.gov/provider-data/topics/nursing-homes)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Facility (CCN), ZIP, county, state / Monthly (provider info & penalties); quarterly (PBJ staffing)
- **Anticipated v1 issue families:** rows-and-duplicates, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
Ownership and chain-affiliation strings are self-reported and inconsistent across facilities, and historical monthly snapshots are overwritten unless archived because current files only reflect active CCNs.

## Civic questions this dataset answers
- **Journalist:** Which nursing homes received immediate-jeopardy citations or federal fines while still advertising high nurse staffing levels?
- **Policy / Nonprofit:** Do private-equity-owned or for-profit chains have higher staff turnover and weekend RN staffing drops than nonprofit facilities?
- **Everyday / AI User:** What is the inspection history, staffing hours per resident, and fine total for this nursing home?

## Contribute
Run `python3 scripts/workflow.py prompt cms-nursing-home-compare` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
