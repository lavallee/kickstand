# SAIPE poverty estimates: most one-year county changes are inconclusive

- **Dataset:** Small Area Income and Poverty Estimates (SAIPE) (`census-saipe`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/saipe.html)
- **Domain:** poverty and income
- **Cited notes:** 8 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/census-saipe/

## Direct answer

Use est25all.txt for counties and states and ussd25.txt for school districts. County rates come from a statistical model and carry a 90 percent interval. Between 2024 and 2025 the rate was higher in 1,207 counties, but in only 31 was the rise larger than the combined margin of error. Report a change only when it passes that test.

## Get the right file

For counties and states, take est25all.txt (or est25all.xls, which has column headings) from saipe/datasets/2025/2025-state-and-county/. For school districts, take ussd25.txt from saipe/datasets/2025/2025-school-districts/. est25us.txt has states only, and files such as est25-al.txt hold one state. The text files have no headings, so use the layout files under saipe/technical-documentation/file-layouts/.

- **What went wrong when we tried:** All files downloaded from www2.census.gov with a plain tool name and no key. The layout text gives state file names as est25_[STATE].txt, but the real names use a hyphen, as in est25-ak.txt. The 2024 district folder has a CSV (ussd24.csv); the 2025 folder had only TXT and XLS.
- **Is it the latest?** Look for the highest year in https://www2.census.gov/programs-surveys/saipe/datasets/. On 2026-12-24 it was 2025. State and county files were posted 2026-12-10; the national district files were posted again on 2026-12-15, so record your download date.
- **Tested edition:** 2025 estimates (released December 2026)
- **One row is:** County file: one row for the US, each state and each county, all in one file. District file: one row per school district. (3,196 rows in the file we opened)
- **Reading it:** The row count is for est25all.txt; ussd25.txt has 13,119 rows. Both are fixed-width with no header, so slice by the positions in the layout file, not by spaces. Read codes as text and pad the county code to three digits (it is written as 1, not 001). A period means no estimate: Kalawao County, Hawaii, has none. The columns for children under 5 are filled only for the US and states.
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-state-and-county/est25all.txt (fetched 2026-12-24, sha256 0a52f2bd461a08088b85f39cec698135e37920bd88f354a296e75df6128ffd79)
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-school-districts/ussd25.txt (fetched 2026-12-24, sha256 f73ed8d83c6ab8868bf21e7868707d531b3681dfaf0eeb7f84fbd3e0080cfd13)
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2025/2025-school-districts/ussd25.xls (fetched 2026-12-24, sha256 a4f507eade3e6d0fdaa6332b0bd6e0717ed3468c89b4d5a87ee70eb05c246037)
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-state-and-county/est24all.txt (fetched 2026-12-24, sha256 f49df1828732ae06c2700d939fd77ced0d1a15ccc23621c67cc9c48680d344dc)
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2021/2021-state-and-county/est21all.txt (fetched 2026-12-24, sha256 f72a5e3a3fb96e2a32dad955cce3c0575eee4e5aa26fabd0076b1f6fa8c22fb0)
- **File:** https://www2.census.gov/programs-surveys/saipe/datasets/2024/2024-school-districts/ussd24.txt (fetched 2026-12-24, sha256 c2dfef8866bd9e5b48654d181b2c7d9a73ad22ceb8d52fd443848928ada6f975)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b17001.dat (fetched 2026-12-24, sha256 b7fa5700818ea97d979ca609f1a3a3ec16b05b45fc5235803e4abe7a0d9048b0)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv (fetched 2026-12-24, sha256 4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5)

## Check your total

- People in poverty, US, 2025 (sum of 3,143 counties): 39,264,179 people from the file; 39,264,183 published at https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b17001.dat. Within 0.5%. Four lower than the ACS 1-year national figure, which is also the national row in the SAIPE file. We did not confirm the cause.
- Highest county median household income, 2025 (Loudoun County, Virginia): 191,457 dollars from the file; 191,457 published at https://www2.census.gov/programs-surveys/saipe/visualizations/2026/2025-highlights/mp1_25.pdf. Match. No difference. The map prints 191,457 as the top of its highest class; the county name comes from the data file.

## Questions it can answer

- What is the poverty rate in my county, whatever its size? est25all.txt, positions 35-38 for the rate and 40-48 for its 90 percent interval.
- What is median household income in a small county for a single year? est25all.txt, positions 134-139, with the interval in 141-153.
- How many school-age children in my district are in poverty? ussd25.txt, positions 101-108, for children ages 5 to 17 living inside the district boundary.

## What it cannot answer

- What is the poverty rate in my city, ZIP code or neighborhood? SAIPE covers only states, counties and school districts. Use instead: ACS 5-year table B17001
- How many students enrolled in my district or charter school are poor? Estimates count children living inside the boundary, whether or not they attend the district's schools. Use instead: NCES Common Core of Data, school counts of students eligible for free or reduced-price lunch. That is a different measure from poverty.
- How does poverty differ by race or education in my county? The files have only age groups and median household income. Use instead: ACS 5-year tables B17001A to B17001I (race and Hispanic origin) and B17003 (education)

## What we did not check

- The national SAIPE figures equal the ACS 1-year figures exactly in 2025, so the first check confirms the county file adds up but is not independent evidence about poverty.
- The Census Bureau publishes a list of significant county changes for 2007 to 2025 only; the 31 counties here come from its approximate method and were not matched to an official one-year list.
- How district IDs match NCES district codes was not tested.
- What changed when the district files were posted again on 2026-12-15 is not known.

## Worked scenario

- **Question:** Did poverty rise in my county last year?
- **Easy mistake:** Compare the 2024 and 2025 rates directly and poverty rose in 1,207 counties; in only 31 was the rise larger than the combined margin of error. The other rises are inconclusive, not disproved.
- **What to do:** Turn each interval into a margin (half its width), combine the two years as the square root of the sum of squares, and report only larger changes. The Census Bureau calls this an approximate upper bound, so some real changes may be missed.

## Top caveats

### Most one-year county changes are inconclusive (`census-saipe-02`)
- **What happens:** Compare the 2024 and 2025 rates directly and poverty rose in 1,207 counties; in only 31 was the rise larger than the combined margin of error. The other rises are inconclusive, not disproved.
- **What to do:** Turn each interval into a margin (half its width), combine the two years as the square root of the sum of squares, and report only larger changes. The Census Bureau calls this an approximate upper bound, so some real changes may be missed.
- **Source:** https://www.census.gov/programs-surveys/saipe/guidance/comparisons.html (publisher, retrieved 2026-12-24)

### School district populations overlap (`census-saipe-01`)
- **What happens:** Sum total population over all school districts and the US has 364,164,425 people; the 2025 population estimate is 341,784,857.
- **What to do:** Add up the child columns, never the total population column. Take state and national population from the Population Estimates Program.
- **Source:** https://www.census.gov/programs-surveys/saipe/technical-documentation/methodology/school-districts/overview-school-district.html (publisher, retrieved 2026-12-24)

### The "all" file mixes US, state and county rows (`census-saipe-03`)
- **What happens:** Sum the poverty column over the whole file and you get 117,792,548 people; the national figure is 39,264,183.
- **What to do:** Use rows with county code 0 for states (state code 00 is the US) and rows with any other county code for counties.
- **Source:** https://www2.census.gov/programs-surveys/saipe/technical-documentation/file-layouts/state-county/2025-estimate-layout.txt (publisher, retrieved 2026-12-24)

### The district spreadsheet includes Puerto Rico; the text file does not (`census-saipe-04`)
- **What happens:** Sum the spreadsheet and 7,614,241 school-age children are in poverty; the national SAIPE figure for the 50 states and DC is 7,448,175.
- **What to do:** Drop the row with state code 72 from the spreadsheet when the total should match the 50 states and DC.
- **Source:** https://www2.census.gov/programs-surveys/saipe/technical-documentation/file-layouts/school-district/2025-district-layout.txt (publisher, retrieved 2026-12-24)

### Connecticut's county codes changed in 2022 (`census-saipe-05`)
- **What happens:** Keep only counties that match the 2021 file and 38,933,937 people are in poverty in 2025; all counties together have 39,264,179.
- **What to do:** For trends that cross 2022, show Connecticut as a state only, or start in 2022.
- **Source:** https://www.census.gov/programs-surveys/saipe/technical-documentation/methodology/estimation-changes/2022-change.html (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: People in poverty, US, 2025 (sum of 3,143 counties) is 39,264,183 people.
- Compare your total with the published one: Highest county median household income, 2025 (Loudoun County, Virginia) is 191,457 dollars.
- Turn each interval into a margin (half its width), combine the two years as the square root of the sum of squares, and report only larger changes. The Census Bureau calls this an approximate upper bound, so some real changes may be missed.
- Add up the child columns, never the total population column. Take state and national population from the Population Estimates Program.
- Use rows with county code 0 for states (state code 00 is the US) and rows with any other county code for counties.
- Drop the row with state code 72 from the spreadsheet when the total should match the 50 states and DC.
- For trends that cross 2022, show Connecticut as a state only, or start in 2022.

## FAQs

**Q: What is the poverty rate in my city, ZIP code or neighborhood?**
A: SAIPE covers only states, counties and school districts. Use instead: ACS 5-year table B17001

**Q: How many students enrolled in my district or charter school are poor?**
A: Estimates count children living inside the boundary, whether or not they attend the district's schools. Use instead: NCES Common Core of Data, school counts of students eligible for free or reduced-price lunch. That is a different measure from poverty.

**Q: How does poverty differ by race or education in my county?**
A: The files have only age groups and median household income. Use instead: ACS 5-year tables B17001A to B17001I (race and Hispanic origin) and B17003 (education)
