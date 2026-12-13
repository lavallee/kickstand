# Why World Bank LPI API queries silently return the wrong database without source=66

When fetching the World Bank Logistics Performance Index (LPI) from the World Bank API, an unqualified indicator request can silently return the World Development Indicators version with a different row count. The World Bank documents that a source ID query parameter is required to pull an indicator from a specific database, and WBGAPI defaults to database 2. To retrieve the survey LPI series reliably, pass source=66 (or db=66 in WBGAPI) explicitly and verify the returned sourceid metadata.

## Checklist

- Pass source=66 (or db=66 in WBGAPI) explicitly and verify sourceid=66 in the returned response metadata.
- Paginate past the World Bank API's 50-row default and reconcile collected rows against the reported total.
- Align on common economy codes for cross-edition averages and publish each edition's non-null coverage (160 in 2018, 139 in 2023).
- Plot only the seven observed survey editions (2007, 2010, 2012, 2014, 2016, 2018, 2023), keep wbstats gapfill off, and label any carry-forward as derived.
- Include the 2023 approximate 80 percent confidence intervals in score comparisons and keep LPI 2.0 indicator rankings separate from the historical overall LPI rank.

Full dataset guide: https://kickstand.fyi/datasets/world-bank-source-66/
