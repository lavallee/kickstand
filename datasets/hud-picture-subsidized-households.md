# Picture of Subsidized Households (`hud-picture-subsidized-households`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Department of Housing and Urban Development (HUD) (https://www.huduser.gov/portal/datasets/assthsg.html)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** tract / annual
- **Anticipated v1 issue families:** missing-and-suppression, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
Sentinel codes (-1, -4, -5) represent missing, suppressed, or low-reporting values—breaking averages if treated as numbers—and program sub-totals overlap with the 'Summary of All HUD Programs' rows.

## Civic questions this dataset answers
- **Journalist:** Which neighborhoods concentrate the most federally subsidized units and how long are local public housing waitlists?
- **Policy / Nonprofit:** What share of HUD-assisted households in our city are elderly or disabled and paying over 30% of income toward rent?
- **Everyday / AI User:** How many Section 8 vouchers and public housing units exist in my county?

## Contribute
Run `python3 scripts/workflow.py prompt hud-picture-subsidized-households` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
