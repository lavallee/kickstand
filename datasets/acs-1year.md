# ACS 1-year estimates: the bachelor's degree column moved in 2025

- **Dataset:** American Community Survey 1-year estimates (table-based summary files) (`acs-1year`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/acs.html)
- **Domain:** demographics, income and housing
- **Cited notes:** 9 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/acs-1year/

## Direct answer

Take the single file for your table from the 2025 1YRData folder, and look up columns in the 2025 table shells. Table B15003 lost two columns in 2025. B15003_E022 meant bachelor's degree in 2024 but means professional school degree in 2025, so old code reports 5,838,427 people age 25 and over instead of 53,224,312. For a bachelor's degree or higher in 2025, add E020 through E023.

## Get the right file

Open acs/summary_file/2025/table-based-SF/data/1YRData/ on www2.census.gov and take the single file for your table, such as acsdt1y2025-b19013.dat for median household income. Get column meanings from ACS20251YR_Table_Shells.txt and place names from Geos20251YR.txt in the documentation folder. Do not take files from 5YRData (names start acsdt5y), and do not download 1YRData.zip (519 MB) unless you need every table.

- **What went wrong when we tried:** All files downloaded from www2.census.gov with a plain tool name and no key. The Census API was not used because it needs a key. The file listing holds only B and C tables; the 1-year Supplemental Estimates (K tables, areas of 20,000 or more) are not there. The 2020 experimental tables are Excel files in a separate folder, acs/experimental/2020/data/.
- **Is it the latest?** The highest year folder under https://www2.census.gov/programs-surveys/acs/summary_file/ that contains 1YRData is the newest. On 2026-12-24 that was 2025, and the 2025 folder had no 5-year data yet. These are final estimates, but check the errata page: note 153 affects 2025 occupation tables.
- **Tested edition:** 2025 1-year estimates (summary files posted 2026-10-29)
- **One row is:** One row per geographic area, and one file per table. Estimates are in columns ending _E001, _E002 and so on; margins of error (90 percent) are in matching _M columns. (8,200 rows in the file we opened)
- **Reading it:** The row count is for B01003; some tables have fewer rows. Files are pipe-delimited with one header row. Read GEO_ID as text. Large negative numbers are codes, not data: -555555555 in a margin column means the estimate is controlled and the margin can be treated as zero, and -666666666 in an estimate means too few sample cases. A median household income of 250001 means $250,000 or more.
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b01003.dat (fetched 2026-12-24, sha256 e069f662055361efed54caed3541942dd14eaa4eaa1f72598eca2daa2258101a)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b15003.dat (fetched 2026-12-24, sha256 94d9ebf2e30d56278c81fe4d62cc30473c3be9e61a9b93bcba12ece068416480)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b17001.dat (fetched 2026-12-24, sha256 b7fa5700818ea97d979ca609f1a3a3ec16b05b45fc5235803e4abe7a0d9048b0)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-b19013.dat (fetched 2026-12-24, sha256 02ec6db775bb5781868cca68526f2adf2081ef611c5b5f52efa8105facc9f403)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b15003.dat (fetched 2026-12-24, sha256 0c933281d2c2e673ae9750bb901f4ac30311416d54c70c72a7b05fd14c572202)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b19013.dat (fetched 2026-12-24, sha256 f78748dc0221551890494e08d8239d7aecbfff9777e96a18d24f5df6a570cd86)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2019/prototype/1YRData/acsdt1y2019-b19013.dat (fetched 2026-12-24, sha256 b80816f67e41358e8372eadbd789957a146dffdbc58d95ff73f287a2cc2c4860)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2021/table-based-SF/data/1YRData/acsdt1y2021-b19013.dat (fetched 2026-12-24, sha256 fe172b34d6fa8272013a8f597ebcdbaa7c3ff0773ac01c5d22024a718bc10cd7)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b17001.dat (fetched 2026-12-24, sha256 707adda8aaff136382f4fe0858617d09062da48b1a3d2ab2e9a1047def09b531)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b19013.dat (fetched 2026-12-24, sha256 b25a176b0e6c339b6f3a2a0d3d8446bf06f5f080b4395993ec9a8313efb1c229)
- **File:** https://www2.census.gov/programs-surveys/acs/experimental/2020/data/XK201902.xlsx (fetched 2026-12-24, sha256 647067fbe34004c4cbf4ec475991ffe5a3ec4385cf990626c2116181f302e56a)
- **File:** https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv (fetched 2026-12-24, sha256 4f5a499d851e2cb48fd7a5405e5a9235453a8a66933657aacd10df0e264f35d5)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/Geos20251YR.txt (fetched 2026-12-24, sha256 c8e9250ae8d2632bff4c9e800e5880722ea2cbd899a81c3ef071165fea13e387)
- **File:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/ACS20251YR_Table_Shells.txt (fetched 2026-12-24, sha256 ff33ade0dad19e66d86027604bcef5f41bbfe1a77ac494735a9f36d693491799)

## Check your total

- US median household income, 2025: 84,780 2025 dollars from the file; 84,780 published at https://www2.census.gov/programs-surveys/acs/data/2025/1_year_geographic_comparison_tables/GCT1901.csv. Match.
- US adults 25 and over with a bachelor's degree or higher, 2025: 37.4 percent from the file; 37.4 published at https://www2.census.gov/programs-surveys/acs/data/2025/1_year_geographic_comparison_tables/GCT1502.csv. Match.
- US population, 2025: 341,784,859 people from the file; 341,784,857 published at https://www2.census.gov/programs-surveys/popest/tables/2020-2025/state/totals/NST-EST2025-POP.xlsx. Within 0.5%. The ACS file is 2 people above the official population estimate it is adjusted to. We did not confirm the cause.

## Questions it can answer

- What was median household income in my large county or city last year? acsdt1y2025-b19013.dat, B19013_E001 and B19013_M001, for GEO_ID 0500000US plus the county code or 1600000US plus the place code.
- What share of people in my state are in poverty? acsdt1y2025-b17001.dat, B17001_E002 divided by B17001_E001, for GEO_ID 0400000US plus the state code.
- Which large counties changed since last year? The same table from the 2025 and 2024 1YRData folders, counting only differences larger than the combined margin of error.
- What share of adults have a bachelor's degree or higher in 2025? acsdt1y2025-b15003.dat, B15003_E020 through B15003_E023 divided by B15003_E001. These column numbers are for 2025 only.

## What it cannot answer

- How does every county in my state compare? Only 852 of 3,144 US counties are in the 2025 1-year files. Vermont has one of its 14. Use instead: ACS 5-year estimates; for county poverty and median income in a single year, SAIPE
- What is the official population of my city or county? The ACS is adjusted to match the population estimates and is meant for shares, averages and medians. Use instead: Census Population Estimates Program
- What happened in my county in 2020? No standard 2020 1-year estimates were released. The experimental tables cover only the nation, states and DC. Use instead: ACS 2016-2020 5-year estimates, described as a five-year average

## What we did not check

- The health insurance and occupation tables were not opened, so the size of those two breaks was not measured.
- The 1-year Supplemental Estimates were not downloaded.
- The 2025 significance count uses the standard approximate formula and is in dollars not adjusted for inflation.
- The release rules document used for the 5 percent rule predates the 2025 changes; user note 2026-06 says the 65,000 threshold is unchanged but does not mention the 5 percent rule. The seven counties found in the file are consistent with it.
- The first two check figures come from other tables of the same survey. They confirm the columns were read correctly, not that the estimates are accurate.

## Worked scenario

- **Question:** How many US adults 25 and over had a bachelor's degree as their highest degree in 2025?
- **Easy mistake:** Keep using column E022 for bachelor's degrees and 2025 shows 5,838,427 people; the correct 2025 column, E020, shows 53,224,312.
- **What to do:** Look up column numbers in the 2025 table shells file. For a bachelor's degree or higher in 2025, add E020 through E023.

## Top caveats

### The bachelor's degree column moved in 2025 (`acs-1year-01`)
- **What happens:** Keep using column E022 for bachelor's degrees and 2025 shows 5,838,427 people; the correct 2025 column, E020, shows 53,224,312.
- **What to do:** Look up column numbers in the 2025 table shells file. For a bachelor's degree or higher in 2025, add E020 through E023.
- **Source:** https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/documentation/ACS20251YR_Table_Shells.txt (publisher, retrieved 2026-12-24)

### Most counties are missing from the 1-year files (`acs-1year-02`)
- **What happens:** Sum the counties in the 2025 file and you find 32,800,842 people in poverty; the national row says 39,264,183.
- **What to do:** Use the published state or national row for totals. Use 5-year estimates or SAIPE when every county matters.
- **Source:** https://www.census.gov/programs-surveys/acs/guidance/estimates.html (publisher, retrieved 2026-12-24)

### The 65,000 cutoff is not strict (`acs-1year-03`)
- **What happens:** Pick counties with 65,000 or more people in 2025 and you expect 845; the file has 852.
- **What to do:** Test coverage by looking for the GEO_ID in the file, not by filtering a population list at 65,000. For trends, keep only areas present in every year.
- **Source:** https://www2.census.gov/programs-surveys/acs/tech_docs/data_suppression/ACS_Data_Release_Rules.pdf (publisher, retrieved 2026-12-24)

### Do not compare 1-year figures with 5-year figures (`acs-1year-04`)
- **What happens:** Subtract the 2020-2024 5-year median from the 2025 1-year median and US household income rose $4,046; against the 2024 1-year median it rose $3,176.
- **What to do:** Compare 1-year with 1-year. If the area is too small for that, compare two 5-year periods that do not overlap.
- **Source:** https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data.html (publisher, retrieved 2026-12-24)

### Most county income drops are within the margin of error (`acs-1year-05`)
- **What happens:** Count every county whose median income figure is lower than in 2024, before inflation, and you report 234; only 10 fell by more than the combined margin of error.
- **What to do:** Test each change against the combined margin, the square root of the sum of the two squared margins. Do not reuse 2024 margins.
- **Source:** https://www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2026-04.html (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: US median household income, 2025 is 84,780 2025 dollars.
- Compare your total with the published one: US adults 25 and over with a bachelor's degree or higher, 2025 is 37.4 percent.
- Look up column numbers in the 2025 table shells file. For a bachelor's degree or higher in 2025, add E020 through E023.
- Use the published state or national row for totals. Use 5-year estimates or SAIPE when every county matters.
- Test coverage by looking for the GEO_ID in the file, not by filtering a population list at 65,000. For trends, keep only areas present in every year.
- Compare 1-year with 1-year. If the area is too small for that, compare two 5-year periods that do not overlap.
- Test each change against the combined margin, the square root of the sum of the two squared margins. Do not reuse 2024 margins.

## FAQs

**Q: How does every county in my state compare?**
A: Only 852 of 3,144 US counties are in the 2025 1-year files. Vermont has one of its 14. Use instead: ACS 5-year estimates; for county poverty and median income in a single year, SAIPE

**Q: What is the official population of my city or county?**
A: The ACS is adjusted to match the population estimates and is meant for shares, averages and medians. Use instead: Census Population Estimates Program

**Q: What happened in my county in 2020?**
A: No standard 2020 1-year estimates were released. The experimental tables cover only the nation, states and DC. Use instead: ACS 2016-2020 5-year estimates, described as a five-year average
