# Why IATI Aid Totals Miss Projects, Double-Count Countries, and Misread Currencies

- **Dataset:** IATI International Aid Transparency Activities (`iati-activities`)
- **Publisher:** International Aid Transparency Initiative (https://iatistandard.org/en/)
- **Domain:** Global Aid
- **Verified public items:** 12
- **Canonical URL:** https://kickstand.fyi/datasets/iati-activities/

## Direct answer

Under the International Aid Transparency Initiative (IATI) 2.03 standard, publishers cannot report recipient geography at both the activity and transaction levels. If an activity reports a recipient country or region on any transaction, it must report recipient geography on every transaction and omit activity-level recipient geography altogether. Filtering only activity-level country fields therefore silently drops all transaction-coded aid. To avoid undercounting, inspect transaction-level recipient country and region fields whenever activity-level recipient geography is blank, rather than treating missing activity-level country codes as unallocated aid.

## Worked scenario

- **Question:** How much aid did IATI publishers report for a specific recipient country across activities and transactions?
- **Naive agent mistake:** An agent filters only on activity-level recipient-country codes (iati-activities/recipient-geography-level), silently omitting every activity whose publisher reports recipient countries at the transaction level instead of the activity level.
- **Editor's Receipt check:** Report the count of activities with blank activity-level recipient geography and confirm whether their transactions contain recipient-country or recipient-region codes before summarizing country totals.

## Top verified traps

### Transaction-level geography forbids activity-level country codes (`iati-activities/recipient-geography-level`)
- **What happens:** In IATI 2.03, reporting a recipient country or region on any transaction requires reporting it on every transaction and forbids activity-level recipient geography. An activity-level-only country filter silently drops transactions that carry explicit recipient geography.
- **What to do:** Inspect transaction-level recipient country and region fields whenever activity-level recipient geography is absent.
- **Source:** https://reference.iatistandard.org/en/iati-standard/203/activity-standard/iati-activities/iati-activity/recipient-country/ (publisher, retrieved 2026-12-05)

### Multi-country percentages must be weighted and kept within each vocabulary (`iati-activities/recipient-percentage-base`)
- **What happens:** IATI 2.03 defines activity-level recipient percentages as shares of total commitments or total activity budget that must sum to 100 within each vocabulary. Assigning the full commitment to each listed country or pooling overlapping vocabularies overcounts aid.
- **What to do:** Apply the reported shares to the specified commitment or budget base and verify that percentages sum to 100 within each vocabulary.
- **Source:** https://reference.iatistandard.org/en/iati-standard/203/activity-standard/iati-activities/iati-activity/recipient-country/ (publisher, retrieved 2026-12-05)

### Currency-less transaction values inherit the activity default currency (`iati-activities/activity-default-currency`)
- **What happens:** IATI 2.03 defines the activity currency attribute as the default for financial values; currency only has to be repeated on each monetary value when that default is absent. Dropping currency-less rows or assuming USD can omit or misstate most amounts in a publisher's file.
- **What to do:** Resolve any missing transaction currency against the activity default currency attribute before comparing or converting amounts.
- **Source:** https://reference.iatistandard.org/en/iati-standard/203/activity-standard/iati-activities/iati-activity/ (publisher, retrieved 2026-12-05)

### Joining updates on descriptions instead of iati-identifier creates duplicates (`iati-activities/stable-activity-id`)
- **What happens:** IATI 2.03 requires publishers to keep the published iati-identifier unchanged across subsequent updates. Keying longitudinal loads or merges on mutable titles or descriptions can split a single project into duplicate activities.
- **What to do:** Use the published iati-identifier as the stable activity key when ingesting updated files.
- **Source:** https://reference.iatistandard.org/en/iati-standard/203/activity-standard/iati-activities/iati-activity/iati-identifier/ (publisher, retrieved 2026-12-05)

### Datastore advanced search does not bind multivalued predicates to the same element (`iati-activities/datastore-repeated-fields-query`)
- **What happens:** IATI Datastore advanced search cannot bind predicates on multivalued fields to the same repeated element, so a country-code match and a percentage match can come from different recipient-country elements on the same activity, attributing a share to the wrong country.
- **What to do:** Verify each recipient country and its percentage together in the returned XML before accepting an activity-level query match.
- **Source:** https://docs.datastore.iatistandard.org/en/latest/adv_search/ (publisher, retrieved 2026-12-05)

### Counting rows in transaction or budget CSV exports inflates activity counts (`iati-activities/datastore-csv-row-grain`)
- **What happens:** IATI Datastore provides three separate CSV row grains: activity, transaction, and budget. Counting rows in a transaction or budget export as distinct activities inflates project counts.
- **What to do:** Select the CSV export matching the grain of the measure and count distinct activities using the published activity identifier.
- **Source:** https://iatistandard.org/en/iati-tools-and-resources/iati-datastore/ (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Inspect transaction-level recipient country and region fields whenever activity-level recipient geography is blank.
- Apply activity-level recipient percentages to the specified commitment or budget base and check that shares sum to 100 within each vocabulary.
- Resolve missing transaction currencies against the activity default currency attribute before comparing or converting amounts.
- Keep the published iati-identifier as the primary activity key across file updates and distinct activity counts.
- Match the IATI Datastore CSV grain (activity, transaction, or budget) to your metric and verify paired country-percentage matches in XML.

## FAQs

**Q: Why does filtering IATI activities by recipient country miss some aid projects?**
A: Under IATI 2.03, if an activity reports a recipient country or region on any transaction, it must report recipient geography on every transaction and is forbidden from reporting activity-level recipient geography. Filtering only activity-level country fields omits those transactions; inspect transaction-level recipient geography whenever activity-level geography is absent.

**Q: Can I assume IATI transactions without a currency attribute are in USD?**
A: No. In IATI 2.03, the activity-level currency attribute defines the default currency for financial values in that activity. Dropping currency-less rows or assuming USD can omit or misstate most amounts in a publisher's file; resolve missing transaction currencies against the activity default first, and use value-date rather than transaction-date to choose exchange rates.

**Q: Why can IATI Datastore CSV exports and advanced searches overcount activities or misattribute country shares?**
A: IATI Datastore offers three CSV row grains—activity, transaction, and budget—so counting rows in a transaction or budget export as distinct activities inflates counts unless you key on the published iati-identifier. In addition, Datastore advanced search cannot bind multivalued predicates to the same repeated element, so country codes and percentages must be checked together in the returned XML.
