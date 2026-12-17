# Municipal Building Permits & Code Enforcement [Local Archetype] (`local-building-permits-code-enforcement`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Municipal Building & Housing Departments (via local open data portals) (https://catalog.data.gov/dataset/?tags=building-permits)
- **Domain:** Government Spending & Operations
- **Geography / Cadence:** Parcel / address, neighborhood, census tract, municipality / Daily to weekly
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, geography-and-joins

## Initial caveat lead (unverified)
A single construction project generates multiple trade permits (electrical, plumbing, demolition) whose estimated valuations overlap, and permit issuance does not guarantee a unit was actually built.

## Civic questions this dataset answers
- **Journalist:** Which corporate landlords accumulate the most unresolved habitability and code violations in our city?
- **Policy / Nonprofit:** How long do multifamily housing permits take from application to issuance across different zoning districts?
- **Everyday / AI User:** What new construction permits or open code violations exist on my block or at a specific address?

## Contribute
Run `python3 scripts/workflow.py prompt local-building-permits-code-enforcement` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
