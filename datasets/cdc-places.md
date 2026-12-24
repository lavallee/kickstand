# CDC PLACES: modeled local health estimates, no trend model, and shifting boundaries

- **Dataset:** CDC PLACES: Local Data for Better Health (`cdc-places`)
- **Publisher:** Centers for Disease Control and Prevention (https://www.cdc.gov/places/)
- **Domain:** Public Health
- **Cited notes:** 35 (1 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/cdc-places/

## Direct answer

CDC PLACES, published by the Centers for Disease Control and Prevention, generates model-based small-area predictions rather than direct local measurements. Because time is not included as a variable in the county model and estimates carry 95% intervals from 1,000 Monte Carlo draws, comparing releases can be mistaken for a modeled trend and ranking areas overstates precision. Always keep the lower and upper bounds, avoid unsupported league tables, and use a product designed for trend estimation or an existing local estimate as primary data.

## Worked scenario

- **Question:** Did local chronic disease prevalence improve in our county between the 2021 and 2024 CDC PLACES releases?
- **Naive agent mistake:** An unguided agent downloads both releases, subtracts the 2021 county point estimate from the 2024 figure, and reports a multi-year trend—falling into cdc-places-09, because time is not included as a variable in the county model and release-to-release differences cannot be interpreted as a modeled trend.
- **Editor's Receipt check:** CDC PLACES county estimates are model-based predictions whose model does not include time as a variable (cdc-places-09); comparing releases can be mistaken for a modeled trend, and the 2024 release also switched to 2020 Census population data (cdc-places-11). Use a product designed for trend estimation instead.

## Top caveats

### Comparing releases creates false health trends (`cdc-places-09`)
- **What happens:** Time is not included as a variable in the county model described in the CDC FAQ. Comparing figures across release editions can therefore be mistaken for a modeled trend.
- **What to do:** Do not treat year-to-year release differences as trends. Use a data product specifically designed for trend estimation.
- **Source:** https://www.cdc.gov/places/faqs/using-data/index.html (publisher, retrieved 2026-12-05)

### Ranking areas overstates modeled estimate precision (`cdc-places-08`)
- **What happens:** The CDC cautions against ranking geographic areas using modeled PLACES estimates. Turning modeled point estimates into a league table overstates precision when intervals overlap.
- **What to do:** Present measures alongside their uncertainty intervals and avoid publishing unsupported rankings.
- **Source:** https://www.cdc.gov/places/faqs/using-data/index.html (publisher, retrieved 2026-12-05)

### Regressing on demographics or poverty is circular (`cdc-places-10`)
- **What happens:** The PLACES predictor model already incorporates demographic and poverty inputs to generate small-area estimates. Downstream regressions against those same covariates can partly reflect model construction rather than independent local relationships.
- **What to do:** Inspect the PLACES model covariates before fitting downstream statistical models against demographic or poverty variables.
- **Source:** https://www.cdc.gov/places/faqs/using-data/index.html (publisher, retrieved 2026-12-05)

### Multiplying rates by total population overstates counts (`cdc-places-06`)
- **What happens:** Some PLACES measures apply only to specific age or sex groups rather than all residents. Multiplying a measure's prevalence by total population can overstate the number of affected people.
- **What to do:** Always check the measure definition and multiply by the eligible population denominator for that specific measure.
- **Source:** https://www.cdc.gov/places/faqs/using-data/index.html (publisher, retrieved 2026-12-05)

### 2020 county joins drop Connecticut planning regions (`cdc-places-impl-11`)
- **What happens:** Joining post-2020 county releases to 2020 county boundary shapes via an inner join on locationid and GEOID fails to match Connecticut's new county equivalents. A reproduced key join drops all nine Connecticut planning regions from the 2024 county map.
- **What to do:** Select a county boundary vintage that includes Connecticut planning-region IDs and verify row counts before and after every spatial join.
- **Source:** https://www.cdc.gov/places/ (code, retrieved 2026-12-05)

### Unordered API pagination duplicates and hides rows (`cdc-places-impl-12`)
- **What happens:** Paging through a large Socrata dataset with Sodapy without an explicit sort order can return duplicated rows across pages. A matching total row count can silently conceal both duplicate and missing records.
- **What to do:** Order API queries by a stable unique key when available and verify distinct record IDs after downloading.
- **Source:** https://github.com/afeld/sodapy/issues/85 (issue, retrieved 2026-12-05)

## Agent & analyst checklist

- Label every CDC PLACES figure as model-based prevalence, retain its 95% lower and upper bounds, and avoid ranking areas into league tables.
- Do not compare across release years to claim a health trend; record each measure's underlying BRFSS survey reference year and check for state-level gaps such as Florida in 2023.
- Check whether a measure uses crude or age-adjusted prevalence and apply its eligible age or sex denominator before converting rates into resident counts.
- Match boundary shapefiles to the release's geography vintage—including 2020 tracts and Connecticut planning regions from the 2024 release onward—and verify row counts before and after joining.
- When querying via Socrata or Sodapy, sort by a stable unique key, paginate to completion, and verify distinct IDs against a count query.

## FAQs

**Q: Can I use CDC PLACES to track health trends over time?**
A: No. The Centers for Disease Control and Prevention notes that time is not included as a variable in the county model described in its FAQ, so comparing releases can be mistaken for a modeled trend. Editions can also shift population vintages, carry over earlier BRFSS survey years for specific states, or revise and retire measures. Use a product designed for trend estimation instead.

**Q: Why shouldn't I rank neighborhoods or counties using CDC PLACES?**
A: CDC PLACES produces model-based small-area predictions with 95% intervals estimated from 1,000 Monte Carlo draws rather than direct local measurements. The CDC cautions against ranking areas with modeled estimates because small differences in point estimates can carry substantial uncertainty, so a league table can overstate precision.

**Q: Why do some states or counties disappear when mapping 2024 CDC PLACES data?**
A: Starting with the 2024 release, CDC PLACES adopted 2020 Census population data and Connecticut planning regions as county equivalents. Joining post-2020 county releases to 2020 county shapes on locationid and GEOID drops all nine Connecticut planning regions; additionally, state coverage varies by underlying BRFSS survey year, such as missing 2021-BRFSS measures for Florida in the 2023 edition and missing 2019-BRFSS measures for New Jersey in the 2022 edition.
