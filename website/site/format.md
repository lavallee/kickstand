# Kickstand v1 Civic Data Issue Taxonomy & Record Format

Canonical URL: https://kickstand.fyi/format.html

Kickstand v1 replaces legacy catch-all labels (`pitfall`, `workaround`, `tip`, `implementation`) with 7 plain-English issue families (25 diagnostic issue types) plus 4 positive-guidance types.

## Source & Scope (`source-and-scope`)
_Did you get the right file, and who is actually in it?_

- **`sibling-or-secondary-source`** — **Sibling table or secondary copy:** Pulling a similarly named table, aggregator, or mirror instead of the official primary file.
- **`coverage-and-reporting-bias`** — **Coverage gap or reporting bias:** The dataset reflects reporting behavior or a partial universe rather than the full real-world phenomenon.
- **`omitted-variables`** — **Missing context / confounders:** Key explanatory fields are absent from the public release, making naive group comparisons misleading.
- **`access-and-api-quirks`** — **API default, pagination cap, or access barrier:** Silent API defaults return the wrong database or truncated rows, or the data requires FOIA/bulk download.

## Time, Releases & Series Breaks (`time-and-releases`)
_Can you compare across years or editions?_

- **`series-break`** — **Definition or methodology break:** A field keeps its name while the underlying definition, classification, or collection system changes.
- **`overlapping-periods`** — **Overlapping or mismatched time windows:** Subtracting rolling multi-year estimates that share sample years, or mixing fiscal and calendar years.
- **`preliminary-and-revisions`** — **Preliminary data, lags & errata:** Treating provisional counts as final when agencies routinely revise prior periods or issue errata.
- **`schema-and-layout-drift`** — **File format or schema change across releases:** Column names, file layouts, or crosswalks change across editions.

## Missing Values, Suppression & Flags (`missing-and-suppression`)
_What do blanks, zeros, and odd numbers really mean?_

- **`disclosure-suppression`** — **Suppressed cells disguised as zeros or blanks:** Agencies withhold small cells for confidentiality and publish 0 or blank alongside a disclosure flag.
- **`sentinel-values`** — **Placeholder / sentinel codes:** Special numeric codes (-9999, 99999, -666666666, 1970-01-01) represent missing or pooled records.
- **`quality-and-precision-flags`** — **Unfiltered quality or imputation flags:** Rows flagged as failed QA, heavily imputed, or coarse-precision are aggregated without filtering.

## Parsing, Types & Identifiers (`parsing-and-types`)
_Did loading the file silently corrupt values?_

- **`corrupted-identifiers`** — **Stripped leading zeros & type mangling:** Auto-typing strips leading zeros from FIPS, ZIP, or GEOID codes, or mangles IDs into dates/floats.
- **`encoding-and-truncation`** — **Encoding glitches & row-limit truncation:** Character encoding mangles names, or spreadsheet/export limits silently drop trailing rows.
- **`ambiguous-units-and-scales`** — **Misleading units, scales, or inflation basis:** Doubled scales, 0-1 vs 0-100 shares, nominal vs inflation-adjusted dollars, or unstated units.

## Rows, Duplicates & Double-Counting (`rows-and-duplicates`)
_What does one row actually represent?_

- **`unit-of-analysis-mismatch`** — **Row != person, event, or place:** Counting rows as unique people or events when one event spans multiple rows (or vice versa).
- **`mixed-totals-and-subtotals`** — **Aggregate and detail rows in the same table:** Summing a column double-counts because World, state, or parent-category totals sit alongside detail rows.
- **`amendments-and-duplicates`** — **Amended filings, memo rows & duplicate records:** Summing raw tables double-counts amended filings, memo lines, or unkeyed pagination duplicates.

## Geography & Joins (`geography-and-joins`)
_Do two tables actually refer to the same place or entity?_

- **`geography-mismatch`** — **Non-equivalent geographies:** Joining geographies that look similar but do not align (e.g., USPS ZIP vs Census ZCTA).
- **`boundary-and-code-changes`** — **Shifting boundaries & retired place codes:** Geographic borders or FIPS/tract codes change between vintages, silently dropping places in joins.
- **`geocoding-and-centroids`** — **Imprecise coordinates & centroid snapping:** Coordinates represent county/town centroids or anonymized blocks rather than exact incident locations.
- **`entity-resolution`** — **Inconsistent names & missing join keys:** The same organization, vendor, or person appears under multiple spellings with no stable ID.

## Statistical Validity & Publication Safety (`statistics-and-safety`)
_Does the math support the claim — and is it safe to publish?_

- **`sampling-and-modeled-uncertainty`** — **Margins of error & modeled small-area estimates:** Ranking small areas with overlapping margins of error, or treating modeled estimates as direct local surveys.
- **`denominator-and-eligibility`** — **Silent denominator shifts & eligibility rules:** Dropping exempt/unknown rows from the denominator, using raw counts instead of rates, or skipping eligibility rules.
- **`non-additive-measures`** — **Averaging averages or summing medians/rates:** Summing or unweighted-averaging medians, percentages, or rates across geographies.
- **`privacy-and-reidentification`** — **Small-cell disclosure & accidental PII:** Publishing disaggregated tables or small cells that expose individuals or confidential records.

## Positive Guidance & Reference (`guidance-and-reference`)
_Helpful shortcuts, better sources, and key definitions when nothing is broken._

- **`better-source`** — **Better official source for this question:** Points to a more authoritative or better-suited official dataset for a specific question.
- **`recommended-loader`** — **Maintained loader or package:** Points to a verified package or client that handles boilerplate caveats cleanly.
- **`field-reference`** — **Key field or concept definition:** Explains a core variable code, reference period, or measurement convention.
- **`publisher-route`** — **Official docs, help desk, or FOIA route:** Points to official agency documentation, errata indexes, help desks, or records-request portals.
