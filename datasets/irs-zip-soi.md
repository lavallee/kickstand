# IRS SOI ZIP Code Data: phantom 00000 state totals, 99999 catch-all pools, and dropped leading zeros

- **Dataset:** IRS Statistics of Income (SOI) ZIP Code Data (`irs-zip-soi`)
- **Publisher:** Internal Revenue Service (https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi)
- **Domain:** Tax & Income
- **Cited notes:** 10 (2 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/irs-zip-soi/

## Direct answer

Internal Revenue Service (IRS) Statistics of Income ZIP Code CSVs include non-geographic summary rows alongside real postal codes. In reviewed files from 2011 through 2022 (except tax year 2016), ZIP 00000 holds the state-level total, so summing all rows double-counts state returns. For tax year 2022, ZIP 99999 pools ZIP codes with fewer than 100 returns plus single-building or nonresidential ZIP codes. Separate 00000 before aggregating ZIP detail, and keep 99999 as a state-level residual for reconciliation while excluding it from postal-geography maps.

## Worked scenario

- **Question:** A local reporter in Ohio asks: 'How many individual income tax returns were filed across Ohio in tax year 2022, and how does each ZIP code compare to the state total?'
- **Naive agent mistake:** An unguided agent downloads the tax-year 2022 IRS SOI ZIP CSV, filters to Ohio, and sums return counts across every row in the file. Because it does not separate the ZIP 00000 state-total row (irs-zip-soi/state-total-exception), it adds the statewide aggregate back into the ZIP-level rows and roughly doubles Ohio's total return count.
- **Editor's Receipt check:** In IRS SOI ZIP files reviewed from 2011 through 2022 (except tax year 2016), ZIP 00000 is a state-total aggregate row, not a postal ZIP code; separate 00000 before summing ZIP-level rows and check its presence in each edition (irs-zip-soi/state-total-exception).

## Top caveats

### ZIP 00000 state totals double-count sums (`irs-zip-soi/state-total-exception`)
- **What happens:** In files reviewed from 2011 through 2022—except tax year 2016—state-total rows appear in the CSV under ZIP 00000. Summing that aggregate row together with ZIP-level detail rows double-counts state returns.
- **What to do:** Separate ZIP 00000 state-total rows before summing geographic rows, and verify whether the state-total row is present in each edition you use.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (code, retrieved 2026-12-05)

### ZIP 99999 pools small and nonresidential areas (`irs-zip-soi/other-zip`)
- **What happens:** For tax year 2022, the IRS pools ZIP codes with fewer than 100 returns and ZIP codes identified as single-building or nonresidential into code 99999. Treating 99999 as a real mapped place misallocates those pooled returns.
- **What to do:** Keep 99999 as a state-level residual category when reconciling totals, and exclude it from postal-geography maps.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (probe, retrieved 2026-12-05)

### AGI-classified files multiply state-ZIP join rows (`irs-zip-soi/agi-grain`)
- **What happens:** The AGI-classified IRS ZIP variant has a state, ZIP, and adjusted-gross-income grain rather than one row per ZIP. Joining class-level rows on ZIP and state alone can multiply rows and inflate downstream totals.
- **What to do:** Join on state, ZIP, and AGI class when working with the class-level file, or use the published no-AGI variant when you need one row per state and ZIP for published ZIP totals.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (publisher, retrieved 2026-12-05)

### Numeric parsing strips leading zeros from ZIPs (`irs-zip-soi/leading-zero-zip`)
- **What happens:** The tax-year 2022 AGI CSV includes postal ZIP identifiers that begin with leading zeros. Allowing a CSV parser to infer numeric types strips those zeros and turns five-character ZIP identifiers into unmatched join keys.
- **What to do:** Read the ZIP identifier column as text and preserve all five characters before joining to other tables or geographic files.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (probe, retrieved 2026-12-05)

### Disclosure exclusions look like zero activity (`irs-zip-soi/small-zip-item`)
- **What happens:** For tax year 2022, the IRS excludes income and tax items with fewer than 20 returns within a ZIP code. Analysts can mistake a disclosure exclusion for a true absence of that income or tax item.
- **What to do:** Treat missing or blank values on affected items as subject to a disclosure rule rather than true zeros when interpreting ZIP-level absence.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (probe, retrieved 2026-12-05)

### Tax-year files follow a calendar filing window (`irs-zip-soi/tax-year-filing-window`)
- **What happens:** The tax-year 2022 ZIP publication uses returns filed during calendar year 2023 and includes some earlier tax-year returns as a proxy for later-filed returns. Treating the file as all and only 2022 returns misstates its coverage.
- **What to do:** Record both the labeled tax year and the calendar filing window whenever comparing IRS SOI ZIP figures against other sources.
- **Source:** https://www.irs.gov/statistics/soi-tax-stats-individual-income-tax-statistics-zip-code-data-soi (probe, retrieved 2026-12-05)

## Agent & analyst checklist

- Separate ZIP 00000 state-total rows before summing ZIP detail, and check whether the edition includes them (tax year 2016 does not).
- Keep ZIP 99999 as a state-level residual when reconciling totals, and exclude it from postal-geography maps.
- Read ZIP codes as five-character text strings and normalize CSV column header case before selecting identifiers across years or variants.
- Match the CSV variant to your join grain: use the no-AGI CSV for one row per state and ZIP, or join on state, ZIP, and AGI class for the AGI-classified variant.
- Account for disclosure, rounding, and cohort rules before reporting zeros or fine differences: tax-year 2022 return counts are rounded to the nearest ten, items with fewer than 20 returns are excluded or collapsed across AGI classes, and the file covers returns filed in calendar year 2023 including some earlier-year proxy returns.

## FAQs

**Q: Why do IRS SOI ZIP code CSVs include ZIP 00000 and ZIP 99999?**
A: In reviewed IRS Statistics of Income ZIP files from 2011 through 2022 (except tax year 2016), ZIP 00000 is the state-total aggregate row. For tax year 2022, ZIP 99999 pools ZIP codes with fewer than 100 returns as well as single-building and nonresidential ZIP codes. Separate 00000 before summing ZIP detail to avoid double-counting state returns, and keep 99999 for state reconciliation while excluding it from postal-geography maps.

**Q: Which IRS SOI ZIP CSV file should I use for ZIP totals versus income-bracket analysis?**
A: Use the published no-AGI CSV when you need ZIP totals, because the tax-year 2022 no-AGI file has one row per state and ZIP pair. The AGI-classified variant has a state, ZIP, and adjusted-gross-income grain, so joining it on state and ZIP alone can multiply rows. Read ZIP codes as five-character text to preserve leading zeros, and normalize CSV header case across years and variants.

**Q: Why are some income or tax items missing or slightly different in IRS SOI ZIP data?**
A: For tax year 2022, the Internal Revenue Service rounds counts of returns to the nearest ten, excludes income and tax items with fewer than 20 returns within a ZIP code, and combines items with fewer than 20 returns for an AGI class with another class in the same ZIP code. In addition, the tax-year 2022 publication uses returns filed during calendar year 2023 and includes some earlier tax-year returns as a proxy for later-filed returns.
