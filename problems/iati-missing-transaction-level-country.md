# Why Activity-Level Country Filters Miss Aid in IATI

Under the International Aid Transparency Initiative (IATI) 2.03 standard, publishers cannot report recipient geography at both the activity and transaction levels. If an activity reports a recipient country or region on any transaction, it must report recipient geography on every transaction and omit activity-level recipient geography altogether. Filtering only activity-level country fields therefore silently drops all transaction-coded aid. To avoid undercounting, inspect transaction-level recipient country and region fields whenever activity-level recipient geography is blank, rather than treating missing activity-level country codes as unallocated aid.

## Checklist

- Inspect transaction-level recipient country and region fields whenever activity-level recipient geography is blank.
- Apply activity-level recipient percentages to the specified commitment or budget base and check that shares sum to 100 within each vocabulary.
- Resolve missing transaction currencies against the activity default currency attribute before comparing or converting amounts.
- Keep the published iati-identifier as the primary activity key across file updates and distinct activity counts.
- Match the IATI Datastore CSV grain (activity, transaction, or budget) to your metric and verify paired country-percentage matches in XML.

Full dataset guide: https://kickstand.fyi/datasets/iati-activities/
