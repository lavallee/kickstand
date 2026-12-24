# FHFA House Price Index: one file holds several indexes that disagree

- **Dataset:** FHFA House Price Index (master file) (`fhfa-hpi`)
- **Publisher:** Federal Housing Finance Agency (https://www.fhfa.gov/data/hpi)
- **Domain:** housing
- **Cited notes:** 7 (5 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/fhfa-hpi/

## Direct answer

Use hpi_master.csv and filter to the traditional, purchase-only index before anything else. The master file splits 13 large metro areas into divisions, and its only Washington row covers one division: prices there fell 4.90% in the year to 2026Q3, while the whole metro area fell 1.63%. For those 13 areas take the whole-metro figure from hpi_po_multid_metro.xlsx, and name the index you used.

## Get the right file

On the datasets page, under "Master HPI Data", take the CSV (hpi_master.csv). For the national, division, state and 100-metro headline series filter hpi_type = traditional, hpi_flavor = purchase-only, then choose frequency. The master file has no county, ZIP code or tract rows: those are separate annual files on the same page. For a whole metro that FHFA splits into divisions, take hpi_po_multid_metro.xlsx, not hpi_po_metro.xlsx.

- **What went wrong when we tried:** The CSV, side files, report PDF and FAQ all downloaded on the first try with a plain tool name as the user agent. One monthly document link on the datasets page (hpi-fy-2026-q3-september-data) returned 403; it was not needed. The page lists dated older master files (2026q2m04 onward), but the HTML had no download link for them that we could find.
- **Is it the latest?** The highest yr and period in the file give the edition; the cover of the latest report gives the release date. Every release revises earlier periods. FHFA first published the 2026Q2 one-year change as 2.1%; this file gives 2.23%. The next monthly release was scheduled for December 29, 2026, and the next quarterly one for February 23, 2027.
- **Tested edition:** 2026Q3 and September 2026 release (November 24, 2026)
- **One row is:** One row per index type, flavor, frequency, place and period (187,213 rows in the file we opened)
- **Reading it:** CSV, UTF-8, one header row. Read place_id as text (it mixes USA, DV_ENC, state letters and five-digit metro codes). index_sa is blank for all-transactions, manufactured and non-metro rows. `note` often holds only a tab character.
- **File:** https://www.fhfa.gov/hpi/download/monthly/hpi_master.csv (fetched 2026-12-24, sha256 a90f6cd7967de3e93b7005ca6fd2dcb7ac289ee18c329db24d4d1e1ea2d662aa)
- **File:** https://www.fhfa.gov/hpi/download/quarterly_datasets/hpi_po_multid_metro.xlsx (fetched 2026-12-24, sha256 923e9950fb47c1f7c15495cbc7d541c1b9b91ea46aa2669ac9cd39c0243a1e64)

## Check your total

- US house price change, 2025Q3 to 2026Q3, purchase-only, seasonally adjusted: 2.52 percent from the file; 2.52 published at https://www.fhfa.gov/document/d/hpi/fhfa-house-price-index-report-2026q3. Match.
- States with higher prices than a year earlier, 2026Q3: 48 states from the file; 48 published at https://www.fhfa.gov/document/d/hpi/fhfa-house-price-index-report-2026q3. Match.
- Of the 100 largest metros and divisions, number with higher prices than a year earlier, 2026Q3: 82 metro areas and divisions from the file; 82 published at https://www.fhfa.gov/document/d/hpi/fhfa-house-price-index-report-2026q3. Match.

## Questions it can answer

- How much have home prices risen in the US or my state over the past year? hpi_master.csv: traditional, purchase-only, quarterly, place_id = USA or the state letters; index_sa for the latest quarter divided by the same quarter a year earlier, minus 1.
- How does my metro area compare with others? hpi_master.csv: level = MSA, purchase-only, quarterly (100 metros and divisions) or all-transactions (410). For the 13 metros split into divisions use the hpi_*_multid_metro.xlsx files.
- What has happened to US prices month by month? hpi_master.csv: purchase-only, monthly, level = USA or Census Division, index_sa. States and metros have no monthly series.

## What it cannot answer

- What does a typical house cost here? The file holds index levels, not dollars, and levels depend on the base date. Use instead: Census American Community Survey median home value, or local sales records
- How have prices changed in my county, ZIP code or tract? The master file stops at metro areas. Use instead: FHFA's annual developmental files (hpi_at_county.xlsx, hpi_at_zip5.xlsx, hpi_at_tract.csv), which use all-transactions data
- Have homes become more expensive after inflation? The index is in nominal terms. Use instead: Divide by a consumer price index; FHFA suggests CPI All Items Less Shelter (CUUR0000SA0L2)

## What we did not check

- The annual county, ZIP code and tract files were not opened.
- The JSON, XML and SQL copies of the master file were not compared with the CSV.
- The size of revisions was looked at for one quarter only (US, 2026Q2).
- The base quarters come from the specifications workbook; the 1980Q1 and 1995Q1 bases were spot-checked, not proved for every series.
- The check figures come from a report FHFA builds from the same estimates, so they confirm the filter, not the index method.

## Worked scenario

- **Question:** How much have home prices changed in my metro area over the past year?
- **Easy mistake:** Report the only Washington row in the master file and "the Washington metro" fell 4.90%; the whole metro area (47900, in the side file) fell 1.63%.
- **What to do:** For a whole-metro figure in those 13 areas take hpi_po_multid_metro.xlsx (or the _at_ or _exp_ version). Do not relabel a division as the metro area, and do not average divisions.

## Top caveats

### Large metro areas appear only as divisions in the master file (`fhfa-hpi-03`)
- **What happens:** Report the only Washington row in the master file and "the Washington metro" fell 4.90%; the whole metro area (47900, in the side file) fell 1.63%.
- **What to do:** For a whole-metro figure in those 13 areas take hpi_po_multid_metro.xlsx (or the _at_ or _exp_ version). Do not relabel a division as the metro area, and do not average divisions.
- **Source:** https://www.fhfa.gov/faqs/hpi (publisher, retrieved 2026-12-24)

### Monthly and quarterly rows share one period column (`fhfa-hpi-01`)
- **What happens:** Take period 3 of 2026 from the monthly rows and you get 2.03% (March); the third-quarter change is 2.52%, the figure FHFA published.
- **What to do:** Always filter `frequency` before `period`. For "Q3" use frequency = quarterly and period = 3.
- **Source:** https://www.fhfa.gov/document/d/hpi/hpi_dictionary.xlsx (publisher, retrieved 2026-12-24)

### Purchase-only and all-transactions indexes can disagree (`fhfa-hpi-02`)
- **What happens:** Use the all-transactions rows for Washington, DC-MD and prices fell 1.36%; the purchase-only index FHFA headlines shows a 4.90% fall.
- **What to do:** Use hpi_type = traditional, hpi_flavor = purchase-only and `index_sa` to match FHFA headlines. Purchase-only covers only 100 metro areas and divisions; elsewhere use all-transactions or expanded-data and name the index you used.
- **Source:** https://www.fhfa.gov/faqs/hpi (publisher, retrieved 2026-12-24)

### The indexes start from different base dates (`fhfa-hpi-04`)
- **What happens:** Set the raw all-transactions level of 723.22 beside purchase-only at 442.19 and it looks 64% higher; put on the same 1991Q1 base it is 431.23, slightly lower.
- **What to do:** Before comparing two series, divide each by its own value in a shared quarter. Do not subtract or chart raw levels together.
- **Source:** https://www.fhfa.gov/document/d/hpi/hpi_specifications.xlsx (publisher, retrieved 2026-12-24)

### Unadjusted quarterly changes include the spring season (`fhfa-hpi-06`)
- **What happens:** Use index_nsa and US prices rose 2.06% in one quarter; seasonally adjusted they rose 0.37%.
- **What to do:** Use `index_sa` for quarter-to-quarter or month-to-month changes. If only `index_nsa` exists, compare with the same quarter a year earlier.
- **Source:** https://www.fhfa.gov/faqs/hpi (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: US house price change, 2025Q3 to 2026Q3, purchase-only, seasonally adjusted is 2.52 percent.
- Compare your total with the published one: States with higher prices than a year earlier, 2026Q3 is 48 states.
- For a whole-metro figure in those 13 areas take hpi_po_multid_metro.xlsx (or the _at_ or _exp_ version). Do not relabel a division as the metro area, and do not average divisions.
- Always filter `frequency` before `period`. For "Q3" use frequency = quarterly and period = 3.
- Use hpi_type = traditional, hpi_flavor = purchase-only and `index_sa` to match FHFA headlines. Purchase-only covers only 100 metro areas and divisions; elsewhere use all-transactions or expanded-data and name the index you used.
- Before comparing two series, divide each by its own value in a shared quarter. Do not subtract or chart raw levels together.
- Use `index_sa` for quarter-to-quarter or month-to-month changes. If only `index_nsa` exists, compare with the same quarter a year earlier.

## FAQs

**Q: What does a typical house cost here?**
A: The file holds index levels, not dollars, and levels depend on the base date. Use instead: Census American Community Survey median home value, or local sales records

**Q: How have prices changed in my county, ZIP code or tract?**
A: The master file stops at metro areas. Use instead: FHFA's annual developmental files (hpi_at_county.xlsx, hpi_at_zip5.xlsx, hpi_at_tract.csv), which use all-transactions data

**Q: Have homes become more expensive after inflation?**
A: The index is in nominal terms. Use instead: Divide by a consumer price index; FHFA suggests CPI All Items Less Shelter (CUUR0000SA0L2)
