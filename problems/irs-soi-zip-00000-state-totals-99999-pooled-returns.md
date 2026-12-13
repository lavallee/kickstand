# Why summing IRS SOI ZIP code CSVs double-counts state totals and misplaces pooled 99999 returns

Internal Revenue Service (IRS) Statistics of Income ZIP Code CSVs include non-geographic summary rows alongside real postal codes. In reviewed files from 2011 through 2022 (except tax year 2016), ZIP 00000 holds the state-level total, so summing all rows double-counts state returns. For tax year 2022, ZIP 99999 pools ZIP codes with fewer than 100 returns plus single-building or nonresidential ZIP codes. Separate 00000 before aggregating ZIP detail, and keep 99999 as a state-level residual for reconciliation while excluding it from postal-geography maps.

## Checklist

- Separate ZIP 00000 state-total rows before summing ZIP detail, and check whether the edition includes them (tax year 2016 does not).
- Keep ZIP 99999 as a state-level residual when reconciling totals, and exclude it from postal-geography maps.
- Read ZIP codes as five-character text strings and normalize CSV column header case before selecting identifiers across years or variants.
- Match the CSV variant to your join grain: use the no-AGI CSV for one row per state and ZIP, or join on state, ZIP, and AGI class for the AGI-classified variant.
- Account for disclosure, rounding, and cohort rules before reporting zeros or fine differences: tax-year 2022 return counts are rounded to the nearest ten, items with fewer than 20 returns are excluded or collapsed across AGI classes, and the file covers returns filed in calendar year 2023 including some earlier-year proxy returns.

Full dataset guide: https://kickstand.fyi/datasets/irs-zip-soi/
