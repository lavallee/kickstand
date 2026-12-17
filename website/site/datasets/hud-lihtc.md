# Low-Income Housing Tax Credit (LIHTC) Database (`hud-lihtc`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Department of Housing and Urban Development (HUD) (https://www.huduser.gov/portal/datasets/lihtc.html)
- **Domain:** Housing & Real Estate
- **Geography / Cadence:** facility / annual
- **Anticipated v1 issue families:** rows-and-duplicates, missing-and-suppression, time-and-releases

## Initial caveat lead (unverified)
Resyndicated properties can appear multiple times across allocation years—inflating total affordable unit counts—and the database lags real-world placements by 1–2 years with incomplete expiration dates.

## Civic questions this dataset answers
- **Journalist:** How many affordable LIHTC apartments in our metro are nearing the end of their 30-year affordability restrictions?
- **Policy / Nonprofit:** Where have new LIHTC developments been sited relative to high-opportunity schools and transit corridors?
- **Everyday / AI User:** Are there income-restricted LIHTC apartment buildings in my neighborhood?

## Contribute
Run `python3 scripts/workflow.py prompt hud-lihtc` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
