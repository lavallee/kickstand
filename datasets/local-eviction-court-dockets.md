# Local Eviction Court Dockets (Local Archetype) (`local-eviction-court-dockets`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** State & County Civil/Housing Courts (Reference: National Center for State Courts) (https://www.ncsc.org/consulting-and-research/areas-of-expertise/access-to-justice/eviction-resources)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** parcel/local / rolling
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, missing-and-suppression

## Initial caveat lead (unverified)
Court dockets often have multiple rows per case (one per named tenant or filing event), inconsistent landlord LLC spellings, and non-standardized disposition codes that make distinguishing dismissals from writs error-prone.

## Civic questions this dataset answers
- **Journalist:** What share of tenants in local housing court have legal representation compared to landlords, and how often do cases end in default judgment?
- **Policy / Nonprofit:** Which apartment complexes generate recurring eviction dockets and code violations each month?
- **Everyday / AI User:** Has my prospective landlord filed an unusually high number of evictions in local court?

## Contribute
Run `python3 scripts/workflow.py prompt local-eviction-court-dockets` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
