# HUD homeless counts: the 2021 total is not a full count

- **Dataset:** HUD Point-in-Time (PIT) homeless counts by Continuum of Care (`hud-pit`)
- **Publisher:** U.S. Department of Housing and Urban Development (https://www.huduser.gov/portal/datasets/ahar.html)
- **Domain:** housing and homelessness
- **Cited notes:** 8 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/hud-pit/

## Direct answer

Use HUD's Point-in-Time counts by Continuum of Care, and leave 2021 out of any overall trend. In January 2021 many areas did not count people living outside because of COVID-19, so the total appears to fall 34.4% from 2020; the sheltered count fell 8.0%. This pack tested the 2007-2024 workbook from a copy on a private site, because HUD's site blocks plain downloads. HUD has since published 2025 data.

## Get the right file

In a browser, open the HUD User AHAR page and take "PIT Counts by CoC" for the newest year (the 2025 workbook is named 2007-2025-PIT-Counts-by-CoC.xlsb). Take the companion "PIT Counts by State" file for state totals. Do not take the HIC (Housing Inventory Count) files, which count beds, or the Veteran file, which is a subset. Without a browser, the National Homeless Information Project links Excel copies of the 2007-2024 workbooks at https://www.nhipdata.org/hud-data. That site is a private project, not HUD.

- **What went wrong when we tried:** huduser.gov answered our plain tool with status 202, an empty body and a bot-challenge header, for both the page and the workbook links. We did not try to get around it. Guessed file names on files.hudexchange.info returned 404. The files here are copies hosted by the National Homeless Information Project, not by HUD, and the CoC copy has an added sheet named "2024 ed" that HUD's version does not. As a check, every area row on all 18 year sheets of both copies matched, value for value, earlier .xlsb copies of the same two workbooks that carry HUD's file names and were already in our workspace; how those were fetched is not recorded. The state copy has one extra column in 2024, Overall - Other Gender. The national totals also match HUD PDFs that do download from files.hudexchange.info, except in 2021.
- **Is it the latest?** HUD's national summary PDF follows a pattern: files.hudexchange.info/reports/published/CoC_PopSub_NatlTerrDC_YYYY.pdf. The 2025 one downloads and gives 745,652 people, so 2024 is not the newest year. These are single-night counts from late January. Check the footnotes for areas whose unsheltered number was carried forward.
- **Tested edition:** 2007-2024 workbook (January 2024 count). HUD has since published 2025 data, which this pack does not cover.
- **One row is:** One row per Continuum of Care on each year sheet; one sheet per year, 2007 to 2024 (385 rows in the file we opened)
- **Reading it:** rows is the 2024 sheet without its Total row; all 18 year sheets together hold 6,884 CoC rows. Header is row 1. Read values, not formulas. Column names and counts change by year (25 columns in 2007, 1,308 in 2024), so pick columns by name. CoC Number is text; MO-604a carries a footnote letter. Drop the Total and footnote rows.
- **File:** https://www.nhipdata.org/local/upload/file/2007-2024-PIT-Counts-by-CoC%20-%20Final.xlsx (fetched 2026-12-24, sha256 b051815b2f9e78a4124147477e78f100df332a72dd2d49b2eab39510ff457c67)
- **File:** https://www.nhipdata.org/local/upload/file/2007-2024-PIT-Counts-by-State-final.xlsx (fetched 2026-12-24, sha256 ad7e7650578dd8d7491ee6ae9a878622d2fddbe54d25782d9bdd9315902420aa)

## Check your total

- People homeless, US and territories, January 2024: 771,480 people from the file; 771,480 published at https://files.hudexchange.info/reports/published/CoC_PopSub_NatlTerrDC_2024.pdf. Match.
- People homeless as reported, US and territories, January 2021: 380,630 people from the file; 380,657 published at https://files.hudexchange.info/reports/published/CoC_PopSub_NatlTerrDC_2021.pdf. Within 0.5%. The workbook is 27 lower than the report. Sheltered people agree (326,126 in both), so the gap is in the unsheltered count. We found no explanation.
- People homeless in Los Angeles County, 2024 (four CoCs added): 75,308 people from the file; 75,312 published at https://www.lahsa.org/news?article=977-unsheltered-homelessness-drops-in-los-angeles-county. Within 0.5%. 4 fewer than the local agency published. We found no explanation; that these four CoCs make up the county rests on their names and this close match.

## Questions it can answer

- How many people were homeless in my area on one night in January 2024, and how many were outside? CoC workbook, sheet 2024: Overall Homeless and Unsheltered Homeless for your CoC Number, after checking Count Types.
- How has homelessness changed in my state? State workbook, Overall Homeless by State on each year sheet; leave out 2021 or use Sheltered Total Homeless.
- Which areas have the most people living unsheltered? CoC workbook, sheet 2024: rank Unsheltered Homeless and flag rows where Count Types is Sheltered-Only Count.

## What it cannot answer

- How many people were homeless at any time in the year? This is a count on a single night. Use instead: HUD's AHAR Part 2, which gives estimates over a full year
- How many homeless people are there in my city or county? Rows are CoC areas, which can be smaller or larger than a county or cover most of a state. Use instead: The local CoC's own count report
- How many children are doubled up with relatives or in motels? The count covers shelters, transitional housing, safe havens and places not meant for living. Use instead: School district homeless student counts under the McKinney-Vento Act (U.S. Department of Education)

## What we did not check

- The 2025 workbook was not tested, because HUD's site blocks plain downloads. Layout and footnotes may differ.
- Merger handling was checked by comparing codes across sheets, not against a boundary map.
- We did not look for a crosswalk from CoCs to counties.
- The 27-person gap in 2021 is unexplained.
- The household, chronic homelessness, veteran and youth columns were not tested.

## Worked scenario

- **Question:** Did homelessness really fall during the first year of the pandemic?
- **Easy mistake:** Compare Overall Homeless and it fell 34.4%, mostly because many areas did not count people outside; the sheltered count, which was still taken, fell 8.0%.
- **What to do:** Leave 2021 out of any trend in overall or unsheltered homelessness. If you need 2021, compare Sheltered Total Homeless only.

## Top caveats

### The 2021 total leaves out many people living outside (`hud-pit-01`)
- **What happens:** Compare Overall Homeless and it fell 34.4%, mostly because many areas did not count people outside; the sheltered count, which was still taken, fell 8.0%.
- **What to do:** Leave 2021 out of any trend in overall or unsheltered homelessness. If you need 2021, compare Sheltered Total Homeless only.
- **Source:** https://files.hudexchange.info/reports/published/CoC_PopSub_NatlTerrDC_2021.pdf (publisher, retrieved 2026-12-24)

### Total rows sit inside the data and double the sum (`hud-pit-02`)
- **What happens:** Sum the Overall Homeless column as it stands and you get 1,542,960; without the Total row it is 771,480.
- **What to do:** Keep only rows whose CoC Number looks like AA-000 (allow a trailing "a" for MO-604a). In the state workbook keep two-letter codes only.
- **Source:** https://www.nhipdata.org/local/upload/file/2007-2024-PIT-Counts-by-CoC%20-%20Final.xlsx (probe, retrieved 2026-12-24)

### "Los Angeles City & County" is not all of the county (`hud-pit-03`)
- **What happens:** Use CA-600 alone and you get 71,201; adding the three city CoCs gives 75,308, within 4 of the 75,312 the local agency published.
- **What to do:** Look for neighbouring CoCs inside the same county before giving a county figure, and check the local agency's own county total. For Los Angeles County add the four CoCs.
- **Source:** https://www.lahsa.org/news?article=977-unsheltered-homelessness-drops-in-los-angeles-county (publisher, retrieved 2026-12-24)

### Kansas City is filed wholly under Missouri (`hud-pit-04`)
- **What happens:** Add up the KS- rows and Kansas has 2,567 homeless people; the state workbook gives 2,793.
- **What to do:** Use the companion state workbook for state totals. Do not group CoC rows by the code prefix. Missouri and Kansas were the only states where the two disagreed in the 2020, 2021 and 2024 sheets.
- **Source:** https://www.nhipdata.org/local/upload/file/2007-2024-PIT-Counts-by-CoC%20-%20Final.xlsx (publisher, retrieved 2026-12-24)

### Some mergers look like sudden growth (`hud-pit-05`)
- **What happens:** Match on the code alone and NY-525 goes from nothing to 527, a rise of 527 people; add its three predecessors in 2018 (419) and the rise is 108.
- **What to do:** Before a trend, list codes missing from any year and use the "CoC Mergers" sheet to add predecessors to the surviving code. Do not rely on its year column to pick the first merged sheet.
- **Source:** https://www.nhipdata.org/local/upload/file/2007-2024-PIT-Counts-by-CoC%20-%20Final.xlsx (probe, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: People homeless, US and territories, January 2024 is 771,480 people.
- Compare your total with the published one: People homeless as reported, US and territories, January 2021 is 380,657 people.
- Leave 2021 out of any trend in overall or unsheltered homelessness. If you need 2021, compare Sheltered Total Homeless only.
- Keep only rows whose CoC Number looks like AA-000 (allow a trailing "a" for MO-604a). In the state workbook keep two-letter codes only.
- Look for neighbouring CoCs inside the same county before giving a county figure, and check the local agency's own county total. For Los Angeles County add the four CoCs.
- Use the companion state workbook for state totals. Do not group CoC rows by the code prefix. Missouri and Kansas were the only states where the two disagreed in the 2020, 2021 and 2024 sheets.
- Before a trend, list codes missing from any year and use the "CoC Mergers" sheet to add predecessors to the surviving code. Do not rely on its year column to pick the first merged sheet.

## FAQs

**Q: How many people were homeless at any time in the year?**
A: This is a count on a single night. Use instead: HUD's AHAR Part 2, which gives estimates over a full year

**Q: How many homeless people are there in my city or county?**
A: Rows are CoC areas, which can be smaller or larger than a county or cover most of a state. Use instead: The local CoC's own count report

**Q: How many children are doubled up with relatives or in motels?**
A: The count covers shelters, transitional housing, safe havens and places not meant for living. Use instead: School district homeless student counts under the McKinney-Vento Act (U.S. Department of Education)
