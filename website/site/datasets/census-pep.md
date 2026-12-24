# Census population estimates: do not subtract last year's file from this year's

- **Dataset:** Population Estimates Program: county and city totals (`census-pep`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/popest.html)
- **Domain:** population
- **Cited notes:** 8 (7 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/census-pep/

## Direct answer

Use co-est2025-alldata.csv for counties and states and sub-est2025.csv for cities. Each release revises every year back to 2020, so take both years from the same file. Subtract last year's published figure from this year's and New York State gains 135,179 people from 2024 to 2025; within the 2025 file it gained 1,008.

## Get the right file

For counties and states, take co-est2025-alldata.csv from popest/datasets/2020-2025/counties/totals/. For cities and towns, take sub-est2025.csv from popest/datasets/2020-2025/cities/totals/; the numbered siblings (sub-est2025_36.csv and so on) are the same data for one state. Do not take a file from an older folder such as 2020-2024 to fill in an earlier year, because the 2025 file already holds every year from 2020. For 2010 to 2019, use the intercensal files under 2010-2020/intercensal/, not co-est2020-alldata.csv.

- **What went wrong when we tried:** Direct downloads and directory listings on www2.census.gov worked with a plain tool name and no key. A guessed address for the March 2026 county press release returned 404, so the figures are checked against Census tables instead.
- **Is it the latest?** Look in https://www2.census.gov/programs-surveys/popest/datasets/ for the highest 2020-20XX folder, then check that it holds the level you need. On 2026-12-24 the 2020-2026 folder held only state files (posted 2026-12-17); county and city files were still Vintage 2025. The guidance page lists the next county file for March 2027 and the next city file for May 2027. Every vintage is replaced by the next one.
- **Tested edition:** Vintage 2025 (county file March 2026, city file May 2026)
- **One row is:** County file: one row per state (SUMLEV 040) or county (SUMLEV 050), with one column per year. City file: one row per area at eight overlapping summary levels. (3,195 rows in the file we opened)
- **Reading it:** The row count is for the county file; the city file has 81,353 rows. Read SUMLEV, STATE, COUNTY, PLACE, COUSUB and CONCIT as text to keep leading zeros. Encoding is Latin-1: reading the county file as UTF-8 fails on Doña Ana County. One header row. There is no United States row in either file.
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv (fetched 2026-12-24, sha256 4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/cities/totals/sub-est2025.csv (fetched 2026-12-24, sha256 e3508f5201465913476d4ddf91740f191f7977c9f2614a2a7e30b5fd22027934)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/counties/totals/co-est2024-alldata.csv (fetched 2026-12-24, sha256 abcc8720d669e793bbfdcd440eeec37a78db3b452adbe4ccd1eadf7c72b522b9)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/cities/totals/sub-est2024.csv (fetched 2026-12-24, sha256 af9cd4835c93552a2161fc88bf4d7aa31e81b4f16f7457980b95295cf91e49e9)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2021/counties/totals/co-est2021-alldata.csv (fetched 2026-12-24, sha256 684883133405a88edbd43156382ccd7771fe1d6608b7ea1b992cb28bb6d31c83)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/counties/totals/co-est2020-alldata.csv (fetched 2026-12-24, sha256 983708e1b68c8e7c4ecbef4d45137bea34ee286abe07662ccc0d6dfc6411fe83)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/intercensal/cities/sub-est2020int.csv (fetched 2026-12-24, sha256 b2c63bc23d9a2de337b8c197d569b506fef10b372c8f6c46f7c23cba8284c09e)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2026/state/totals/NST-EST2026-ALLDATA.csv (fetched 2026-12-24, sha256 cacbfeec147ad84e830597f231ded7dfce786e671deb5fa7372be3463ab08aec)

## Check your total

- US resident population, July 1, 2025 (sum of 3,144 counties): 341,784,857 people from the file; 341,784,857 published at https://www2.census.gov/programs-surveys/popest/tables/2020-2025/state/totals/NST-EST2025-POP.xlsx. Match.
- New York City population, July 1, 2025: 8,584,629 people from the file; 8,584,629 published at https://www2.census.gov/programs-surveys/popest/tables/2020-2025/cities/totals/SUB-IP-EST2025-ANNRNK.xlsx. Match.

## Questions it can answer

- How many people live in my county, and how has that changed since 2020? co-est2025-alldata.csv, SUMLEV = 050, POPESTIMATE2025, with ESTIMATESBASE2020 (April 1, 2020) as the starting point.
- Is my county growing from births, from people moving in from other states, or from abroad? co-est2025-alldata.csv, SUMLEV = 050, columns NATURALCHG, DOMESTICMIG and INTERNATIONALMIG for 2021 to 2025. The 2020 columns cover only April to June.
- What is the population of my city? sub-est2025.csv, SUMLEV = 162, matched on STATE and PLACE, column POPESTIMATE2025.
- How do townships or New England towns compare? sub-est2025.csv, SUMLEV = 061, matched on STATE, COUNTY and COUSUB. Only 20 states have these rows.

## What it cannot answer

- What is the population of an unincorporated community such as Bethesda, Maryland? The city file covers incorporated places and minor civil divisions. The only census-designated place among its 19,483 place rows is Urban Honolulu. Use instead: ACS 5-year table B01003, or the 2020 Census
- What is the population of a neighborhood, census tract or ZIP code? The smallest areas in these files are cities, towns and townships. Use instead: ACS 5-year estimates
- How did population change from 2010 to 2019? These files start in 2020, and the older Vintage 2020 series was never adjusted to the 2020 Census. Use instead: The Census 2010-2020 intercensal estimates

## What we did not check

- Both check figures come from Census tables of the same vintage, so they confirm that the files were read correctly, not that the estimates are accurate.
- The files carry no margins of error, and the size of likely errors for small places was not assessed.
- The by-age, sex and race files, the housing unit files and the Puerto Rico files were not opened.
- City boundary changes between vintages were not measured.

## Worked scenario

- **Question:** Did New York State gain population between 2024 and 2025?
- **Easy mistake:** Subtract the Vintage 2024 figure for 2024 from the Vintage 2025 figure for 2025 and New York State appears to gain 135,179 people; within Vintage 2025 it gained 1,008.
- **What to do:** Take both ends of any change from the same vintage file. Do not subtract last year's published number from this year's.

## Top caveats

### Each release revises every year since 2020 (`census-pep-01`)
- **What happens:** Subtract the Vintage 2024 figure for 2024 from the Vintage 2025 figure for 2025 and New York State appears to gain 135,179 people; within Vintage 2025 it gained 1,008.
- **What to do:** Take both ends of any change from the same vintage file. Do not subtract last year's published number from this year's.
- **Source:** https://www.census.gov/data/datasets/time-series/demo/popest/2020s-counties-total.html (publisher, retrieved 2026-12-24)

### State totals run a release ahead of counties (`census-pep-02`)
- **What happens:** Subtract the county file's 2025 Florida total from the new state file's 2026 total and Florida gains 201,280 people; within Vintage 2026 it gained 78,530.
- **What to do:** When counties or cities are compared with their state, use the state row inside the county file (SUMLEV 040) until the matching county vintage is out.
- **Source:** https://www.census.gov/programs-surveys/popest/guidance.html (publisher, retrieved 2026-12-24)

### The old 2010s file creates a false jump in 2020 (`census-pep-03`)
- **What happens:** Join the old 2019 figure to the current 2021 figure and New York State gains 372,214 people; starting from the intercensal 2019 figure it lost 384,976.
- **What to do:** For 2010 to 2019 use the intercensal estimates, then continue with the current vintage from 2020.
- **Source:** https://www.census.gov/programs-surveys/popest/guidance.html (publisher, retrieved 2026-12-24)

### The city file counts the same people several times (`census-pep-04`)
- **What happens:** Sum every row of the city file for 2025 and you get 1,418,626,069 people; the non-overlapping rows sum to 341,784,857.
- **What to do:** Filter to one SUMLEV: 162 for cities, 061 for towns and townships. To check a full total, keep rows with PRIMGEO_FLAG = 1, which add up exactly to the national figure.
- **Source:** https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2020-2025/SUB-EST2025.pdf (publisher, retrieved 2026-12-24)

### The 2020 columns do not cover a full year (`census-pep-05`)
- **What happens:** Start from POPESTIMATE2020 and New York City lost 166,559 people by 2025; from the April 1, 2020 base it lost 220,965.
- **What to do:** Measure change since the census from ESTIMATESBASE2020. Leave the 2020 flow columns out of annual comparisons, and label the others as July to June years.
- **Source:** https://www2.census.gov/programs-surveys/popest/technical-documentation/file-layouts/2020-2025/CO-EST2025-ALLDATA.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: US resident population, July 1, 2025 (sum of 3,144 counties) is 341,784,857 people.
- Compare your total with the published one: New York City population, July 1, 2025 is 8,584,629 people.
- Take both ends of any change from the same vintage file. Do not subtract last year's published number from this year's.
- When counties or cities are compared with their state, use the state row inside the county file (SUMLEV 040) until the matching county vintage is out.
- For 2010 to 2019 use the intercensal estimates, then continue with the current vintage from 2020.
- Filter to one SUMLEV: 162 for cities, 061 for towns and townships. To check a full total, keep rows with PRIMGEO_FLAG = 1, which add up exactly to the national figure.
- Measure change since the census from ESTIMATESBASE2020. Leave the 2020 flow columns out of annual comparisons, and label the others as July to June years.

## FAQs

**Q: What is the population of an unincorporated community such as Bethesda, Maryland?**
A: The city file covers incorporated places and minor civil divisions. The only census-designated place among its 19,483 place rows is Urban Honolulu. Use instead: ACS 5-year table B01003, or the 2020 Census

**Q: What is the population of a neighborhood, census tract or ZIP code?**
A: The smallest areas in these files are cities, towns and townships. Use instead: ACS 5-year estimates

**Q: How did population change from 2010 to 2019?**
A: These files start in 2020, and the older Vintage 2020 series was never adjusted to the 2020 Census. Use instead: The Census 2010-2020 intercensal estimates
