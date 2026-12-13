# FEC Campaign Finance Bulk Data: memo double-counts, amended filings, and missing small donors

- **Dataset:** FEC Campaign Finance Bulk Data (`fec-bulk`)
- **Publisher:** Federal Election Commission (https://www.fec.gov/data/browse-data/?tab=bulk-data)
- **Domain:** Campaign Finance
- **Verified public items:** 36
- **Canonical URL:** https://kickstand.fyi/datasets/fec-bulk/

## Direct answer

Summing raw rows in Federal Election Commission bulk individual contribution files produces inaccurate fundraising totals. Rows with memo code X sit outside detailed summary totals and double-count earmarked amounts if summed, amended reports repeat transaction identifiers across versions, and the file includes only a subset of itemized contributions. To fix this, exclude memo-code X amounts from sums while keeping those rows for context, resolve report amendment lineage before deduplicating, and use a Federal Election Commission product with unitemized aggregates for total individual receipts.

## Worked scenario

- **Question:** How much did individual donors contribute to our Ohio U.S. Senate candidate's campaign committee in the last election cycle?
- **Naive agent mistake:** An unguided agent downloads the FEC individual contributions bulk file, filters to the campaign's committee ID, and sums every transaction amount—including rows marked with memo code X (fec-bulk-11)—double-counting earmarked contributions that sit outside the detailed summary total.
- **Editor's Receipt check:** Editor's Receipt surfaces that memo-code X rows fall outside FEC detailed summary totals and must be excluded from sums while kept for context (fec-bulk-11), and that the bulk file covers only itemized individual contributions rather than all individual receipts (fec-bulk-01).

## Top verified traps

### Memo-code X rows double-count totals if summed (`fec-bulk-11`)
- **What happens:** Rows marked with memo code X represent amounts outside the detailed summary total and often carry earmark or reporting context. Summing every row unconditionally double-counts those amounts, while dropping memo rows altogether erases the underlying context.
- **What to do:** Retain memo rows in your staging table for reporting context, but define amount aggregations separately so memo-code X values are excluded from dollar totals.
- **Source:** https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/ (publisher, retrieved 2026-12-05)

### Amended reports repeat transaction IDs across versions (`fec-bulk-07`)
- **What happens:** The same transaction identifier can recur across amended versions of a single campaign finance report. Counting rows from multiple report versions without resolving amendments can double-count the same contribution.
- **What to do:** Keep the report amendment indicator in staging data and resolve report lineage before deduplicating individual contribution events.
- **Source:** https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/ (publisher, retrieved 2026-12-05)

### Bulk rows omit unitemized small-dollar individual receipts (`fec-bulk-01`)
- **What happens:** The individual contributions bulk file covers only a subset of itemized individual contributions disclosed to the Federal Election Commission. Summing rows in this file can understate a committee's total individual receipts.
- **What to do:** Use a Federal Election Commission data product that includes unitemized aggregates whenever you need total individual receipts rather than itemized-only figures.
- **Source:** https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/ (publisher, retrieved 2026-12-05)

### Transaction IDs work only for electronic filings (`fec-bulk-08`)
- **What happens:** The Federal Election Commission marks transaction IDs as valid only for electronic filings. Applying an electronic deduplication key across the entire bulk table can collapse unrelated paper-filed contribution records.
- **What to do:** Branch your deduplication logic by filing source and validate keys separately for electronic and paper filings.
- **Source:** https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/ (publisher, retrieved 2026-12-05)

### 2015 threshold change breaks multi-cycle donor comparisons (`fec-bulk-04`)
- **What happens:** Historical eras used a reporting-period threshold of $200 or more, which differs from the current cumulative selection rules. Comparing contributor counts or totals across that boundary mixes inconsistent coverage definitions.
- **What to do:** Mark the 2015 break explicitly in multi-cycle analyses and document the applicable itemization threshold for each era.
- **Source:** https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/ (publisher, retrieved 2026-12-05)

### Misclassified PAS2 loan repayments inflate party spending (`fec-bulk-impl-13`)
- **What happens:** An OpenFEC issue documented two 2024 Schedule B line-19A loan repayments appearing as transaction type 24C in the PAS2 bulk file. Aggregating those rows as-is can inflate coordinated party expenditure totals by $85,250.
- **What to do:** Compare affected SUB_IDs against Schedule B filings and reconcile bulk transaction classifications before aggregating coordinated party expenditures.
- **Source:** https://github.com/fecgov/openFEC/issues/6756 (issue, retrieved 2026-12-05)

## Agent & analyst checklist

- Exclude memo-code X amounts from numeric sums while keeping memo rows and memo text for earmark and reattribution context.
- Resolve report amendment lineage using the amendment indicator and FILE_NUM before deduplicating, and branch deduplication keys by electronic versus paper filing source.
- Use a Federal Election Commission summary product with unitemized aggregates whenever reporting total individual receipts rather than itemized-only bulk totals.
- Join committees to candidates through the candidate-committee linkage file and confirm whether the question requires candidate election year or FEC election year.
- Record the bulk acquisition cutoff date for recent filings and reconcile affected SUB_IDs against Schedule B before aggregating PAS2 coordinated party expenditures.

## FAQs

**Q: Why don't my sums from the FEC individual contributions bulk file match a campaign's reported total individual receipts?**
A: The Federal Election Commission bulk file covers only a subset of itemized individual contributions, so summing its rows omits unitemized receipts and can understate total giving. At the same time, summing rows with memo code X or counting repeated transaction IDs across amended reports can double-count amounts. Use an FEC product with unitemized aggregates for total receipts, exclude memo-code X rows from sums, and resolve report amendments first.

**Q: Can I deduplicate FEC bulk contribution rows using transaction ID or SUB_ID?**
A: No single identifier deduplicates all rows safely. SUB_ID identifies a delivered row rather than amended versions of the original transaction, FILE_NUM identifies the report rather than one contribution, and the FEC marks transaction IDs valid only for electronic filings—so applying them globally can collapse unrelated paper records. Resolve report lineage first, then branch deduplication by filing source.

**Q: Can I compare FEC bulk individual donor counts consistently across decades?**
A: Not without marking historical threshold breaks. The Federal Election Commission changed bulk inclusion thresholds across eras, including a 1989 break involving a $500-or-more reporting-period threshold and a 2015 break separating the earlier $200-or-more reporting-period rule from current cumulative rules (election-cycle-to-date above $200 for candidate committees and calendar-year-to-date over $200 for PACs and party committees).
