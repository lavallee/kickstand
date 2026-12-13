# Why summing FEC bulk contribution rows double-counts donations and still misses total receipts

Summing raw rows in Federal Election Commission bulk individual contribution files produces inaccurate fundraising totals. Rows with memo code X sit outside detailed summary totals and double-count earmarked amounts if summed, amended reports repeat transaction identifiers across versions, and the file includes only a subset of itemized contributions. To fix this, exclude memo-code X amounts from sums while keeping those rows for context, resolve report amendment lineage before deduplicating, and use a Federal Election Commission product with unitemized aggregates for total individual receipts.

## Checklist

- Exclude memo-code X amounts from numeric sums while keeping memo rows and memo text for earmark and reattribution context.
- Resolve report amendment lineage using the amendment indicator and FILE_NUM before deduplicating, and branch deduplication keys by electronic versus paper filing source.
- Use a Federal Election Commission summary product with unitemized aggregates whenever reporting total individual receipts rather than itemized-only bulk totals.
- Join committees to candidates through the candidate-committee linkage file and confirm whether the question requires candidate election year or FEC election year.
- Record the bulk acquisition cutoff date for recent filings and reconcile affected SUB_IDs against Schedule B before aggregating PAS2 coordinated party expenditures.

Full dataset guide: https://kickstand.fyi/datasets/fec-bulk/
