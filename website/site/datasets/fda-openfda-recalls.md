# FDA Food, Drug & Device Recalls (openFDA Enforcement Reports) (`fda-openfda-recalls`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Food and Drug Administration (FDA) (https://open.fda.gov/apis/)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Recalling firm city/state and free-text distribution pattern / Weekly
- **Anticipated v1 issue families:** parsing-and-types, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
One recall event often spawns dozens of separate rows per SKU or lot number, geographic distribution is unstructured free text (e.g., 'Nationwide and PR'), and USDA meat/poultry recalls are excluded.

## Civic questions this dataset answers
- **Journalist:** Which food manufacturers or drug distributors have repeated Class I recalls for Listeria, lead, or undeclared allergens?
- **Policy / Nonprofit:** How long is the lag between recall initiation and FDA classification across food versus medical device recalls?
- **Everyday / AI User:** Have there been any recent Class I food or medication recalls affecting my state?

## Contribute
Run `python3 scripts/workflow.py prompt fda-openfda-recalls` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
