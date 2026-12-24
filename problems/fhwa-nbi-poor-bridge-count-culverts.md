# Why my count of poor bridges is lower than the National Bridge Inventory total

Count rows where BRIDGE_CONDITION is P. Culverts are almost a quarter of the file and are rated only in the culvert column, so a rule built on the deck, superstructure and substructure ratings finds 38,188 poor bridges instead of 41,685. We used the 2025 copy published by the Bureau of Transportation Statistics, because the Federal Highway Administration's site did not open for our tool. Poor does not mean closed or unsafe to cross.

## Checklist

- Compare your total with the published one: Bridges in the national inventory is 624,193 bridges.
- Use BRIDGE_CONDITION, or take the lowest of all four ratings while ignoring N.
- For 2018 onward count a rating of 4 or less in items 58, 59, 60 or 62 only. Do not join 'poor' counts to older 'structurally deficient' counts as one series.
- Say which one you use. To compare with a federal target or state performance report, use DECK_AREA and HIGHWAY_SYSTEM_104 = 1.
- Filter on OWNER_022 before holding a state agency responsible.
- Join and deduplicate on STATE_CODE_001 plus STRUCTURE_NUMBER_008, both as text.

Full dataset guide: https://kickstand.fyi/datasets/fhwa-nbi/
