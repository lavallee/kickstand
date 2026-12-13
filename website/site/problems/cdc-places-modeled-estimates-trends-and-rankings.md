# Why you can't rank neighborhoods or track multi-year trends with CDC PLACES

CDC PLACES, published by the Centers for Disease Control and Prevention, generates model-based small-area predictions rather than direct local measurements. Because time is not included as a variable in the county model and estimates carry 95% intervals from 1,000 Monte Carlo draws, comparing releases can be mistaken for a modeled trend and ranking areas overstates precision. Always keep the lower and upper bounds, avoid unsupported league tables, and use a product designed for trend estimation or an existing local estimate as primary data.

## Checklist

- Label every CDC PLACES figure as model-based prevalence, retain its 95% lower and upper bounds, and avoid ranking areas into league tables.
- Do not compare across release years to claim a health trend; record each measure's underlying BRFSS survey reference year and check for state-level gaps such as Florida in 2023.
- Check whether a measure uses crude or age-adjusted prevalence and apply its eligible age or sex denominator before converting rates into resident counts.
- Match boundary shapefiles to the release's geography vintage—including 2020 tracts and Connecticut planning regions from the 2024 release onward—and verify row counts before and after joining.
- When querying via Socrata or Sodapy, sort by a stable unique key, paginate to completion, and verify distinct IDs against a count query.

Full dataset guide: https://kickstand.fyi/datasets/cdc-places/
