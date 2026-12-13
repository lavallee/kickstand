# Why U.S. Census HS import totals get inflated, misclassified, or silently truncated

- **Dataset:** US Census International Trade Imports (HS) (`census-timeseries-intltrade-imports-hs`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/foreign-trade/data/index.html)
- **Domain:** Trade & Tariffs
- **Verified public items:** 10
- **Canonical URL:** https://kickstand.fyi/datasets/census-timeseries-intltrade-imports-hs/

## Direct answer

In the U.S. Census Bureau International Trade Imports (HS) dataset, GEN_VAL_YR is a cumulative year-to-date value rather than an isolated monthly figure. Summing GEN_VAL_YR across multiple months counts earlier months repeatedly and inflates annual import totals. To compute an accurate annual total, sum the monthly GEN_VAL_MO variable across the months of the year, or pull a single December GEN_VAL_YR observation for that year. Keep general imports distinct from imports for consumption, since both measures answer different trade questions.

## Worked scenario

- **Question:** What was the total value of a specific HS commodity arriving in the United States from a trading partner over a full calendar year?
- **Naive agent mistake:** Pulls twelve monthly rows with GEN_VAL_YR and sums them together (census-timeseries-intltrade-imports-hs-cumulative-value), counting earlier months repeatedly and overstating the annual total.
- **Editor's Receipt check:** The Editor's Receipt specifies the exact variable aggregated (monthly GEN_VAL_MO summed across all 12 months, or a single December GEN_VAL_YR row), states whether the series is general imports or imports for consumption, and confirms all query partitions succeeded.

## Top verified traps

### GEN_VAL_YR is year-to-date, not a monthly flow (`census-timeseries-intltrade-imports-hs-cumulative-value`)
- **What happens:** Summing GEN_VAL_YR across multiple months counts earlier months repeatedly and inflates multi-month or annual import totals.
- **What to do:** Sum monthly GEN_VAL_MO values across the period, or read a single December GEN_VAL_YR observation for an annual total.
- **Source:** https://cloud.browserless.io/skills/api.census.gov/retrieve-census-hs-ytd-imports (community, retrieved 2026-12-05)

### General imports and imports for consumption measure different events (`census-timeseries-intltrade-imports-hs-general-vs-consumption`)
- **What happens:** General imports measure physical arrivals even when merchandise enters bonded warehouses or foreign trade zones, so arrival and consumption totals answer different questions and can differ in the same month.
- **What to do:** Use general imports when measuring physical arrivals and keep the reported measure distinct from imports for consumption.
- **Source:** https://www.census.gov/foreign-trade/guide/sec2.html (publisher, retrieved 2026-12-05)

### Unpartitioned all-country, all-HS requests time out and drop data (`census-timeseries-intltrade-imports-hs-partition-broad-pulls`)
- **What happens:** Requesting all countries and all HS commodities in one download almost always times out, which can silently reduce trade totals if failed partitions are skipped.
- **What to do:** Shard the request by time, commodity, or country and reconcile every partition after retrieval.
- **Source:** https://www.census.gov/foreign-trade/reference/guides/Guide_to_International_Trade_Datasets.pdf (publisher, retrieved 2026-12-05)

### GEN_QY1_MO_FLAG metadata points to quantity 2 despite its name (`census-timeseries-intltrade-imports-hs-quantity-flag-doc-conflict`)
- **What happens:** The endpoint metadata labels GEN_QY1_MO_FLAG as a true-zero flag for quantity 2 despite the QY1 in its name, so a pipeline can treat missing quantities as measured zeros or apply the flag to the wrong quantity.
- **What to do:** Confirm the flag's semantics against actual observations or with the U.S. Census Bureau before recoding zero or missing quantities.
- **Source:** https://api.census.gov/data/timeseries/intltrade/imports/hs/variables.json (publisher, retrieved 2026-12-05)

### Unescaped punctuation in country subcode filters alters partner results (`census-timeseries-intltrade-imports-hs-escape-partner-subcodes`)
- **What happens:** Special characters in country subcode filters can be interpreted by the API and return a different set of trading partners than intended.
- **What to do:** URL-encode literal filter punctuation in country subcodes, for example encoding a plus sign as %2B.
- **Source:** https://www.census.gov/foreign-trade/reference/guides/Guide_to_International_Trade_Datasets.pdf (publisher, retrieved 2026-12-05)

### Commodity-specific corrections live in a separate Census Bureau index (`census-timeseries-intltrade-imports-hs-unpublished-corrections`)
- **What happens:** A cached observation can retain a discrepancy documented later in the U.S. Census Bureau's separate list of commodity-specific corrections from data-user investigations.
- **What to do:** Check the statistical corrections index for the commodity and period, especially when reproducing a previously downloaded total.
- **Source:** https://www.census.gov/foreign-trade/statistics/corrections/index.html (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Sum monthly GEN_VAL_MO values—or pull a single December GEN_VAL_YR observation—and never sum GEN_VAL_YR across multiple months.
- State explicitly whether figures represent general imports (physical arrivals) or imports for consumption, and keep the two measures separate.
- Shard broad requests by time, commodity, or country, reconcile every partition, and check response content type to catch HTML Missing Key pages.
- URL-encode literal punctuation in country subcode filters (such as %2B for +) and preserve UNIT_QY and _FLAG fields as strings.
- Verify GEN_QY1_MO_FLAG semantics against observations before recoding zeros, and check the Census Bureau statistical corrections index for the commodity and period.

## FAQs

**Q: How should I calculate an annual import total from the U.S. Census Bureau HS imports API?**
A: Sum the monthly GEN_VAL_MO variable across all twelve months of the year, or pull a single December GEN_VAL_YR observation. Do not sum GEN_VAL_YR across multiple months because it is a cumulative year-to-date measure that counts earlier months repeatedly.

**Q: What is the difference between general imports and imports for consumption in Census trade data?**
A: General imports measure physical arrivals of merchandise, including goods entering bonded warehouses or foreign trade zones. Imports for consumption track a distinct measure, so arrival and consumption totals answer different questions and can differ in the same month.

**Q: Why do broad U.S. Census HS import API downloads time out or return incomplete totals?**
A: Requesting all countries and all HS commodities in one download almost always times out, and skipping failed partitions silently reduces totals. Shard requests by time, commodity, or country, reconcile all partitions after retrieval, use an authorized API key, and verify the response content type before decoding.
