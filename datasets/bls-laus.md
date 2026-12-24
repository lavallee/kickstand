# Local unemployment (LAUS): most county rates are not seasonally adjusted

- **Dataset:** Local Area Unemployment Statistics (LAUS) (`bls-laus`)
- **Publisher:** U.S. Bureau of Labor Statistics with state workforce agencies (https://www.bls.gov/lau/)
- **Domain:** Jobs and unemployment
- **Cited notes:** 9 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/bls-laus/

## Direct answer

Look up your county in the BLS public API, and compare a month with the same month a year earlier. Most county figures are not seasonally adjusted. In Los Angeles County, unadjusted figures show 13,000 more unemployed people in November 2026 than in October; the adjusted figures show 1,500 fewer. October 2025 was never collected, so no October 2026 yearly change can be calculated.

## Get the right file

The start page is one working example: the Manhattan unemployment rate, which opens in a browser. Any county or larger city, by script: POST {"seriesid":["LAUCN360610000000003"],"startyear":"2017","endyear":"2026"} to https://api.bls.gov/publicAPI/v1/timeseries/data/; no key is needed. A county ID is LAUCN + 5-digit county FIPS + eight zeros + a two-digit measure (03 rate, 04 unemployed, 06 labor force), 20 characters in all. A city ID is LAUCT + 7-digit place code + six zeros + the measure. LASST and LAUST are state series, adjusted and unadjusted. All counties and places in California: the monthly CSV at https://data.ca.gov/dataset/local-area-unemployment-statistics-laus. The second CSV on that page holds only seasonally adjusted metro areas, so do not take it for counties. All U.S. counties, yearly: the USDA Economic Research Service workbook, but it stopped at 2023 when we downloaded it.

- **What went wrong when we tried:** On 2026-12-24 the plain tool identifier Kickstand-Harvest/1.0 got HTTP 403 (a page titled Access Denied) from www.bls.gov and download.bls.gov (la.area_type). The page cites the BLS usage policy for bots. We did not add contact details or try to get around it. The BLS API v1, data.ca.gov and ers.usda.gov all worked. California's own labor market site (labormarketinfo.edd.ca.gov) failed certificate checks, so we did not use it.
- **Is it the latest?** The newest month is preliminary: footnote code P in the API, Status = Preliminary in the California file. Some county series in the API end a month before the state series. California's Benchmark column shows which yearly revision you have (2025 here).
- **Tested edition:** California monthly file dated 2026-12-18 (through November 2026, preliminary, 2025 benchmark), plus 25 BLS series for 2017-2026
- **One row is:** California monthly file: one row per area, month and seasonal-adjustment status (229,048 rows in the file we opened)
- **Reading it:** UTF-8 CSV with one header row. No area codes, only names. Date_Numeric is MM/YYYY text. Counts are mostly rounded to hundreds, rates are percent. There are no rows at all for October 2025. In the BLS API that month is "-".
- **File:** https://publish.data.ca.gov/dataset/59218446-5760-4683-b52e-f6210021840a/resource/b4bc4656-7866-420f-8d87-4eda4c9996ed/download/laborforceandunemployment_monthly_20261218.csv (fetched 2026-12-24, sha256 1492a07d0cb71ba9e1a54753a2d3ee5934df6d7eaac034c757697965272a6668)
- **File:** https://publish.data.ca.gov/dataset/74b655ae-6158-41ab-81ef-a02984a17cc1/resource/0d49b0b6-a012-4041-82cb-acebd0d3e8b4/download/laborforceandunemployment_annual_20261124.csv (fetched 2026-12-24, sha256 aaeb8eae8b97ddedd030cbc46aee391db52e233b1e27e683d0008e90935ecdca)
- **File:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (fetched 2026-12-24, sha256 5aebc76403b6a14552f7ea62d4d3512917e7e233d51292ee7bfe8e0963cef323)
- **File:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (fetched 2026-12-24, sha256 6807e573150edcbff13156493db358c7ef8c4f06d175c7c4d51eae16204cfd1c)
- **File:** https://www.ers.usda.gov/media/5494/unemployment-and-median-household-income-for-the-united-states-states-and-counties-2000-23.xlsx?v=15768 (fetched 2026-12-24, sha256 a997974255a85d8ef5d37d3e1a38719f12feff6225c6c1bf8aed974a62811fe3)

## Check your total

- Unemployment rate, Bronx County, October 2026, not seasonally adjusted (API value against New York's release): 6.7 percent from the file; 6.7 published at https://dol.ny.gov/state-labor-department-releases-preliminary-october-2026-area-unemployment-rates. Match.
- Unemployment rate, New York County (Manhattan), October 2026, not seasonally adjusted (API value against New York's release): 4.5 percent from the file; 4.5 published at https://dol.ny.gov/state-labor-department-releases-preliminary-october-2026-area-unemployment-rates. Match.
- Unemployed residents, Los Angeles County, November 2026, preliminary (California file against BLS API): 243,500 people from the file; 243,506 published at https://api.bls.gov/publicAPI/v1/timeseries/data/. Within 0.5%. California rounds its counts to the nearest hundred; BLS gives the unrounded estimate.

## Questions it can answer

- What is my county's unemployment rate, and is it better than a year ago? API series LAUCN + county FIPS + 0000000003, comparing the same month in both years. In the California file: Area Type = County, Seasonally Adjusted(Y/N) = N.
- How many people are out of work in my city? API series LAUCT + place code + 00000004, or the California file with Area Type = Sub-County Place. It counts residents, wherever they work.
- Which county has the highest unemployment this year? California annual file, Area Type = County, latest Year, sorted by Unemployment Rate. Yearly averages avoid seasonal farm and tourism swings.

## What it cannot answer

- How many jobs are in my county, or how many did employers add? LAUS counts residents by where they live, not jobs by where they are. Use instead: BLS Quarterly Census of Employment and Wages for counties; Current Employment Statistics for metro areas
- What is the unemployment rate for Black or young workers in my city? The files we opened have no age, sex, race or education columns. Use instead: American Community Survey 5-year estimates
- How many people are collecting unemployment benefits? Unemployed people here include many who do not receive benefits. Use instead: Your state workforce agency's unemployment insurance claims data

## What we did not check

- We did not open the LAUS bulk files, area code list or methodology on bls.gov because they refused the tool.
- Every whole-file test uses California. Other states' files may be laid out differently.
- The revision test compares a USDA workbook dated 31 January 2025 with the current California file. It covers all changes between those dates, and we did not separate their causes.
- The API returned a limited sample of counties and cities (25 series in one request), not every area.

## Worked scenario

- **Question:** Is my county's unemployment rate going up?
- **Easy mistake:** The unadjusted rows show 13,000 more unemployed people in one month; seasonally adjusted, there were 1,500 fewer.
- **What to do:** Compare an unadjusted month with the same month a year earlier. For a month-to-month story, use an adjusted series if one exists and say so.

## Top caveats

### Unadjusted monthly changes include normal seasonal swings (`bls-laus-01`)
- **What happens:** The unadjusted rows show 13,000 more unemployed people in one month; seasonally adjusted, there were 1,500 fewer.
- **What to do:** Compare an unadjusted month with the same month a year earlier. For a month-to-month story, use an adjusted series if one exists and say so.
- **Source:** https://dol.ny.gov/state-labor-department-releases-preliminary-october-2026-area-unemployment-rates (publisher, retrieved 2026-12-24)

### October 2025 is missing, so counting back 12 rows fails (`bls-laus-02`)
- **What happens:** Count back 12 rows and the rate fell 1.7 points; matched to September 2025 it fell 1.4 points.
- **What to do:** Match on month and year, not on a 12-row shift. Do not report a year-over-year change for October 2026.
- **Source:** https://dol.ny.gov/state-labor-department-releases-preliminary-october-2026-area-unemployment-rates (publisher, retrieved 2026-12-24)

### Los Angeles County appears twice in the California file (`bls-laus-03`)
- **What happens:** Add up every county row and you get 1,191,020 unemployed; with unadjusted rows only it is 958,920, close to the state's 959,300.
- **What to do:** Filter Seasonally Adjusted(Y/N) = N before adding up or ranking counties.
- **Source:** https://data.ca.gov/api/3/action/package_show?id=local-area-unemployment-statistics-laus (publisher, retrieved 2026-12-24)

### Past years are revised (`bls-laus-04`)
- **What happens:** Set the new 2025 rate against the older 2023 figure and Alameda County rose 0.6 points; with both years from the current file it rose 0.9.
- **What to do:** Take every year of a comparison from one download made on one date. Do not add a new year to an old spreadsheet.
- **Source:** https://dlr.sd.gov/lmic/lb/program_and_resource_overviews/lbart_jan2024_benchmarking.aspx (publisher, retrieved 2026-12-24)

### Averaging county rates does not give the state rate (`bls-laus-05`)
- **What happens:** Average the 58 county rates and you get 5.7%; the state rate is 4.9%.
- **What to do:** Add up unemployed people and labor force across the counties, then divide.
- **Source:** https://publish.data.ca.gov/dataset/59218446-5760-4683-b52e-f6210021840a/resource/b4bc4656-7866-420f-8d87-4eda4c9996ed/download/laborforceandunemployment_monthly_20261218.csv (probe, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Unemployment rate, Bronx County, October 2026, not seasonally adjusted (API value against New York's release) is 6.7 percent.
- Compare your total with the published one: Unemployment rate, New York County (Manhattan), October 2026, not seasonally adjusted (API value against New York's release) is 4.5 percent.
- Compare an unadjusted month with the same month a year earlier. For a month-to-month story, use an adjusted series if one exists and say so.
- Match on month and year, not on a 12-row shift. Do not report a year-over-year change for October 2026.
- Filter Seasonally Adjusted(Y/N) = N before adding up or ranking counties.
- Take every year of a comparison from one download made on one date. Do not add a new year to an old spreadsheet.
- Add up unemployed people and labor force across the counties, then divide.

## FAQs

**Q: How many jobs are in my county, or how many did employers add?**
A: LAUS counts residents by where they live, not jobs by where they are. Use instead: BLS Quarterly Census of Employment and Wages for counties; Current Employment Statistics for metro areas

**Q: What is the unemployment rate for Black or young workers in my city?**
A: The files we opened have no age, sex, race or education columns. Use instead: American Community Survey 5-year estimates

**Q: How many people are collecting unemployment benefits?**
A: Unemployed people here include many who do not receive benefits. Use instead: Your state workforce agency's unemployment insurance claims data
