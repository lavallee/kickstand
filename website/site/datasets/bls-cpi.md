# Consumer Price Index: October 2025 is missing and breaks 12-month math

- **Dataset:** Consumer Price Index (CPI) (`bls-cpi`)
- **Publisher:** U.S. Bureau of Labor Statistics (https://www.bls.gov/cpi/)
- **Domain:** Prices and inflation
- **Cited notes:** 8 (5 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/bls-cpi/

## Direct answer

Use series CUUR0000SA0 from the BLS public API and match each month to the same month a year earlier. BLS could not collect October 2025 prices during the government shutdown, so counting back 12 rows lands on the wrong month. For September 2026 that gives 4.0% inflation; the correct figure is 3.7%. No 12-month change can be calculated for October 2026.

## Get the right file

The start page is one working example: the US all-items index, which opens in a browser. By script: POST JSON such as {"seriesid":["CUUR0000SA0"],"startyear":"2017","endyear":"2026"} to https://api.bls.gov/publicAPI/v1/timeseries/data/; no key is needed. Build the ID as CU (all urban consumers, CPI-U) or CW (wage earners, CPI-W), then U (not seasonally adjusted) or S (adjusted), then R (monthly), then area, then item. U.S. all items: CUUR0000SA0 unadjusted, CUSR0000SA0 adjusted, CWUR0000SA0 for CPI-W. Los Angeles is CUURS49ASA0, New York CUURS12ASA0. Do not take SUUR0000SA0 (chained CPI) or an AP series (average prices in dollars) by mistake. Ask for at most 10 years at a time. In a browser, a person can use the CPI pages on bls.gov.

- **What went wrong when we tried:** On 2026-12-24 the plain tool identifier Kickstand-Harvest/1.0 got HTTP 403 (a page titled Access Denied) from www.bls.gov and download.bls.gov (cu.data.0.Current). The page cites the BLS usage policy for bots. We did not add contact details or try to get around it. The copy of the CPI release on www.dol.gov also returned 403, and FRED (fred.stlouisfed.org) reset the connection. The public API v1 at api.bls.gov worked without a key and is where these data come from.
- **Is it the latest?** In the API response the newest observation carries "latest":"true". CPI-U and CPI-W without seasonal adjustment are final when released. Seasonally adjusted series and the chained CPI are revised later.
- **Tested edition:** November 2026 indexes (25 series, 2017 to November 2026)
- **One row is:** One observation per series per month (monthly index value) (2,612 rows in the file we opened)
- **Reading it:** JSON under Results.series[].data[]. Values are text. A value of "-" means not available, so convert it to missing, not zero. period is M01 to M12. Newest first. Most series are on a 1982-84=100 base. In our response no annual average (M13) rows came back.
- **File:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (fetched 2026-12-24, sha256 b47338c6f0a2b4b95415014681fd9755a64e4af8396efa89473ebf5ba14c27f0)
- **File:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (fetched 2026-12-24, sha256 db90779f1dc3fc64835bb8903a8528907903ef8217eef8cb5f4a6d7ae78bdb09)

## Check your total

- CPI-W average for July to September 2026, as used by Social Security: 328.746 index, 1982-84=100 from the file; 328.746 published at https://www.federalregister.gov/documents/full_text/html/2026/10/26/2026-21796.html. Match.
- CPI-U, U.S. city average, all items, not seasonally adjusted, February 2026: 326.785 index, 1982-84=100 from the file; 326.785 published at https://doee.dc.gov/sites/default/files/dc/sites/doee/service_content/attachments/Consumer%20Price%20Index%20Summary%20-%20Feb2026.pdf. Match.
- CPI-U, U.S. city average, 2025 annual average (11 months, October missing): 321.943 index, 1982-84=100 from the file; 321.943 published at https://www.dir.ca.gov/OPRL/CPI/PresentCCPI.PDF. Match.

## Questions it can answer

- What is inflation over the past year? CUUR0000SA0: value for the month divided by the value for the same month a year earlier, minus 1. Match on year and month, not on row position.
- Did prices rise or fall last month? CUSR0000SA0 (seasonally adjusted): this month divided by last month, minus 1. Say it is seasonally adjusted.
- How fast are prices rising in my metro area? CUUR plus the area code plus SA0, such as CUURS49ASA0 for Los Angeles. Compare with the same month a year earlier. Metro series are not seasonally adjusted, and most appear only every other month.
- What will a contract or benefit adjustment be? The exact index, area and months the contract or law names. Social Security uses CPI-W (CWUR0000SA0), averaged over July, August and September.

## What it cannot answer

- Is San Diego more expensive than New York? Each area's index shows change since its own base period, not its price level. Use instead: Bureau of Economic Analysis Regional Price Parities
- What does a dozen eggs cost? An index value is not a dollar price. Use instead: BLS average price series (IDs starting with AP)
- What is inflation in my county or small city? BLS publishes indexes for the nation, regions, city-size classes and 23 selected local areas only. Use instead: The CPI for your census region or division, labeled as such

## What we did not check

- We did not open the CPI pages or bulk files on bls.gov because they refused the tool, so series titles, relative importance and the full area list were not checked there.
- We loaded 25 series, including 9 of the local areas. The other local areas and most items were not checked.
- The February 2026 release text is a copy on a DC government site, not one fetched from BLS.
- The API gave no older versions of the seasonally adjusted series, so the size of past revisions was not measured.
- We did not ask California DIR about the April 2026 figure in its table.

## Worked scenario

- **Question:** What was inflation over the past 12 months?
- **Easy mistake:** Drop the missing month and count back 12 rows and September 2026 inflation is 4.0%; matched to September 2025 it is 3.7%.
- **What to do:** Join each month to the same calendar month a year earlier. Do not use a 12-row shift. Report no 12-month change for October 2026.

## Top caveats

### October 2025 is missing, so counting back 12 rows fails (`bls-cpi-01`)
- **What happens:** Drop the missing month and count back 12 rows and September 2026 inflation is 4.0%; matched to September 2025 it is 3.7%.
- **What to do:** Join each month to the same calendar month a year earlier. Do not use a 12-row shift. Report no 12-month change for October 2026.
- **Source:** https://www.dir.ca.gov/OPRL/CPI/12-16-2025(CCPI).htm (publisher, retrieved 2026-12-24)

### Long API requests drop the newest years (`bls-cpi-03`)
- **What happens:** Ask for 2000-2026 and the newest value is 215.949 (December 2009); the current value is 336.040 (November 2026).
- **What to do:** Request 10 years or fewer at a time, read the message field, and check that the newest month is the one you expect.
- **Source:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (publisher, retrieved 2026-12-24)

### Index points are not percent (`bls-cpi-04`)
- **What happens:** Subtract and you get 12.1, which is index points; the 12-month increase is 3.7 percent.
- **What to do:** Divide the later value by the earlier one and subtract 1. Write "percent" only for that result.
- **Source:** https://doee.dc.gov/sites/default/files/dc/sites/doee/service_content/attachments/Consumer%20Price%20Index%20Summary%20-%20Feb2026.pdf (publisher, retrieved 2026-12-24)

### Use adjusted data for monthly changes, unadjusted for yearly (`bls-cpi-05`)
- **What happens:** The unadjusted series shows prices down 0.4% in November 2026; seasonally adjusted, they fell 0.1%.
- **What to do:** Use CUSR0000SA0 for month-to-month changes and CUUR0000SA0 for 12-month changes, and say which one you used.
- **Source:** https://doee.dc.gov/sites/default/files/dc/sites/doee/service_content/attachments/Consumer%20Price%20Index%20Summary%20-%20Feb2026.pdf (publisher, retrieved 2026-12-24)

### Social Security raises use CPI-W, not the headline CPI (`bls-cpi-06`)
- **What happens:** Apply the CPI-U to the same quarters and you get 3.5%; the CPI-W gives the official 3.6%.
- **What to do:** Average CWUR0000SA0 for July, August and September, round to three decimals, and compare with the same average a year earlier.
- **Source:** https://www.federalregister.gov/documents/full_text/html/2026/10/26/2026-21796.html (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: CPI-W average for July to September 2026, as used by Social Security is 328.746 index, 1982-84=100.
- Compare your total with the published one: CPI-U, U.S. city average, all items, not seasonally adjusted, February 2026 is 326.785 index, 1982-84=100.
- Join each month to the same calendar month a year earlier. Do not use a 12-row shift. Report no 12-month change for October 2026.
- Request 10 years or fewer at a time, read the message field, and check that the newest month is the one you expect.
- Divide the later value by the earlier one and subtract 1. Write "percent" only for that result.
- Use CUSR0000SA0 for month-to-month changes and CUUR0000SA0 for 12-month changes, and say which one you used.
- Average CWUR0000SA0 for July, August and September, round to three decimals, and compare with the same average a year earlier.

## FAQs

**Q: Is San Diego more expensive than New York?**
A: Each area's index shows change since its own base period, not its price level. Use instead: Bureau of Economic Analysis Regional Price Parities

**Q: What does a dozen eggs cost?**
A: An index value is not a dollar price. Use instead: BLS average price series (IDs starting with AP)

**Q: What is inflation in my county or small city?**
A: BLS publishes indexes for the nation, regions, city-size classes and 23 selected local areas only. Use instead: The CPI for your census region or division, labeled as such
