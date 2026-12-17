# Why summing GEN_VAL_YR in U.S. Census HS import data inflates annual totals

In the U.S. Census Bureau International Trade Imports (HS) dataset, GEN_VAL_YR is a cumulative year-to-date value rather than an isolated monthly figure. Summing GEN_VAL_YR across multiple months counts earlier months repeatedly and inflates annual import totals. To compute an accurate annual total, sum the monthly GEN_VAL_MO variable across the months of the year, or pull a single December GEN_VAL_YR observation for that year. Keep general imports distinct from imports for consumption, since both measures answer different trade questions.

## Checklist

- Sum monthly GEN_VAL_MO values—or pull a single December GEN_VAL_YR observation—and never sum GEN_VAL_YR across multiple months.
- State explicitly whether figures represent general imports (physical arrivals) or imports for consumption, and keep the two measures separate.
- Shard broad requests by time, commodity, or country, reconcile every partition, and check response content type to catch HTML Missing Key pages.
- URL-encode literal punctuation in country subcode filters (such as %2B for +) and preserve UNIT_QY and _FLAG fields as strings.
- Verify GEN_QY1_MO_FLAG semantics against observations before recoding zeros, and check the Census Bureau statistical corrections index for the commodity and period.

Full dataset guide: https://kickstand.fyi/datasets/census-timeseries-intltrade-imports-hs/
