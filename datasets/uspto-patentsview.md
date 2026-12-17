# USPTO PatentsView Granted Patents & Disambiguated Inventors (`uspto-patentsview`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Patent and Trademark Office (USPTO) (https://patentsview.org/download/data-download-tables)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** Inventor/assignee city, county, state, lat/lon / Quarterly bulk releases
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, geography-and-joins

## Initial caveat lead (unverified)
Disambiguated inventor and assignee IDs are regenerated across major bulk releases (not permanently stable), and counting patents across multiple co-inventors or CPC classes without fractional weighting double-counts totals.

## Civic questions this dataset answers
- **Journalist:** Which regions and companies dominate AI, clean-energy, or pharmaceutical patenting, and how much of it relies on federally funded research?
- **Policy / Nonprofit:** How has the share of women inventors and university-assigned patents changed across U.S. metro areas?
- **Everyday / AI User:** Which companies and universities hold the most patents in my city or state?

## Contribute
Run `python3 scripts/workflow.py prompt uspto-patentsview` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
