# CDC Social Vulnerability Index: US and state files rank the same tract differently

- **Dataset:** CDC/ATSDR Social Vulnerability Index (SVI) (`cdc-svi`)
- **Publisher:** CDC / Agency for Toxic Substances and Disease Registry (ATSDR), GRASP (https://www.atsdr.cdc.gov/place-health/php/svi/index.html)
- **Domain:** health
- **Cited notes:** 9 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/cdc-svi/

## Direct answer

To rank places inside one state, download that state's own SVI file; to compare places in different states, use the United States file. Both have the same column names, but the ranks are against different sets of tracts. In the 2022 edition, 2,642 Texas tracts score 0.75 or higher in the US file and 1,708 do in the Texas file. Remove rows with a rank of -999 first: that value means no rank.

## Get the right file

On the download page choose Year 2022, then Geography. Choose 'United States' to compare places in more than one state, or a single state to rank places only within that state. Then choose Census Tracts, Counties or ZIP Code Tabulation Areas, and CSV. The direct files are under svi.cdc.gov/Documents/Data/2022/csv/: states/SVI_2022_US.csv for all US tracts, states_counties/SVI_2022_US_county.csv for counties, states/Texas.csv for one state's own ranking. Do NOT take a state file such as Texas.csv as an extract of the US file: it has the same column names but different ranks. Puerto Rico is only in its own file, states/PuertoRico.csv.

- **What went wrong when we tried:** Nothing was blocked: every file downloaded on the first try with a plain tool identifier. The old address svi.cdc.gov now forwards to atsdr.cdc.gov, but the data files are still served from svi.cdc.gov. The download form is a separate page (svi.cdc.gov/dataDownloads/data-download.html) driven by JavaScript, so a script reading the main page finds no file links.
- **Is it the latest?** Open the Year list on the download form. On 2026-12-24 the newest year was 2022, even though newer survey data exists. SVI has no preliminary release, but CDC does correct files in place; read 'Data correction' at the foot of the download page.
- **Tested edition:** SVI 2022 (built from 2018-2022 American Community Survey), US census tract and county CSVs
- **One row is:** One row per census tract in the 50 states and DC (SVI_2022_US.csv). The county file has the same columns and one row per county. (84,120 rows in the file we opened)
- **Reading it:** Read ST, STCNTY and FIPS as text; Alabama to Connecticut start with 0. One header row, UTF-8 with a byte-order mark. -999 means no data in any numeric column. Prefixes: E_ count, EP_ percent, EPL_ percentile of one measure, RPL_ percentile of a theme or overall (0 to 1), F_ flag, M_/MP_ margin of error.
- **File:** https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv (fetched 2026-12-24, sha256 58df3dca3d4194879ffbd4b5e753eae48676ef691da1fa669f5fc40c3f79bc6a)
- **File:** https://svi.cdc.gov/Documents/Data/2022/csv/states_counties/SVI_2022_US_county.csv (fetched 2026-12-24, sha256 bc47d244153e359d5c09f621a4bf344a1e593159c16fbd3c28a15461b70a6c0f)
- **File:** https://svi.cdc.gov/Documents/Data/2022/csv/states/Texas.csv (fetched 2026-12-24, sha256 e6255bb896298afcbb4121eb1301be0c63df8de0efc0986189402db4d5bea22a)
- **File:** https://svi.cdc.gov/Documents/Data/2022/csv/states/PuertoRico.csv (fetched 2026-12-24, sha256 76f24a8662d27156fbcbb2425fab5ea3f56d53134d09da2ff4fc88965201d5bb)
- **File:** https://svi.cdc.gov/Documents/Data/2020/csv/states_counties/SVI_2020_US_county.csv (fetched 2026-12-24, sha256 96cad6a67f56fbbed8a1d04731027c6692143e9a086f129e3b4dcd9587b59482)

## Check your total

- US population (50 states and DC), 2018-2022 survey estimate, summed over tracts: 331,097,593 people from the file; 331,097,593 published at https://www2.census.gov/programs-surveys/acs/summary_file/2022/table-based-SF/data/5YRData/acsdt5y2022-b01003.dat. Match. Exact match, but a weak check: CDC copies this population figure from the same Census Bureau table. It shows that no tracts are missing or doubled in the file; it says nothing about whether the vulnerability ranks are right.
- Zero-population tracts kept in the SVI 2022 files, US and Puerto Rico together: 520 census tracts from the file; 520 published at https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/10/SVI2022Documentation.pdf. Match. Exact match. CDC is describing its own files here, so this confirms we have the edition its documentation describes, not that the ranks are right.

## Questions it can answer

- Which counties in the US are the most socially vulnerable? SVI_2022_US_county.csv, sort by RPL_THEMES (overall rank, 0 to 1, higher is more vulnerable). Do not build this from the tract file.
- Which neighborhoods in my state are in its most vulnerable quarter? The state's own tract file, e.g. states/Texas.csv, rows with RPL_THEMES >= 0.75.
- How many people in my county live below 150% of the poverty line, or have no vehicle? County file, E_POV150 (people) or E_NOVEH (households), with M_POV150 or M_NOVEH as the 90% margin of error. The survey period is 2018-2022.

## What it cannot answer

- Has my county become more vulnerable since 2020? Every edition ranks places against each other in that edition, so the average is always about 0.5 and a place can move because others moved. Use instead: Compare the underlying measures (such as poverty share) from non-overlapping American Community Survey 5-year releases, with margins of error.
- How many vulnerable people live here? SVI scores places, not people. A high-scoring tract contains many residents with none of the listed characteristics. Use instead: Use the E_ counts for one named characteristic, or Census Bureau Community Resilience Estimates for people by number of risk factors.
- How likely is this county to have a disaster or heavy losses? The file has no hazard or loss data. Use instead: FEMA National Risk Index.

## What we did not check

- Only the 2022 tract, county, Texas and Puerto Rico files and the 2020 county file were measured; the 2020 tract file was used only to confirm that no Connecticut tract code carries over. The ZIP Code Tabulation Area, tribal tract and geodatabase files were not opened.
- Neither check figure tests the ranks. The population figure is SVI's own input from the Census Bureau, and the tract count is CDC describing its own file. CDC does not print national results that could be checked separately.
- The ranks were not recalculated from the underlying percentages.
- The server dates the 2022 US tract CSV 2024-11-25, before the correction CDC dates 12/11/24. In the county file, MP_CROWD matches the corrected method (occupied units) much better than the old one, so the county file appears corrected. The tract file was not tested for this.
- Whether or when CDC will publish an edition after 2022 is not stated on the pages read.

## Worked scenario

- **Question:** Which neighborhoods are in my state's most vulnerable quarter?
- **Easy mistake:** Filter the US file to Texas and 2,642 tracts score 0.75 or higher; in the Texas file, the state's own top quarter is 1,708 tracts.
- **What to do:** For a question about one state, use that state's file. For more than one state, use the US file. Never stack state files to make a national list.

## Top caveats

### US and state files rank the same tract against different places (`cdc-svi-02`)
- **What happens:** Filter the US file to Texas and 2,642 tracts score 0.75 or higher; in the Texas file, the state's own top quarter is 1,708 tracts.
- **What to do:** For a question about one state, use that state's file. For more than one state, use the US file. Never stack state files to make a national list.
- **Source:** https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/10/SVI2022Documentation.pdf (publisher, retrieved 2026-12-24)

### A rank of -999 means no rank, not low vulnerability (`cdc-svi-01`)
- **What happens:** Filter RPL_THEMES <= 0.25 as is and you get 21,619 least-vulnerable tracts; without the -999 rows it is 20,841.
- **What to do:** Drop rows where RPL_THEMES is below 0 before any average, sort or cutoff. Check each EP_ and EPL_ column too; their -999 rows differ.
- **Source:** https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/10/SVI2022Documentation.pdf (publisher, retrieved 2026-12-24)

### A higher rank than in 2020 does not mean conditions got worse (`cdc-svi-03`)
- **What happens:** Count rising poverty ranks from 2020 to 2022 and you get 1,526 counties; only 1,100 had a higher estimated poverty share.
- **What to do:** Do not subtract RPL_ or EPL_ values between editions. Compare EP_ percentages instead. Allow for margins of error and for the shared survey years: 2016-2020 and 2018-2022 overlap.
- **Source:** https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html (publisher, retrieved 2026-12-24)

### Connecticut drops out when you join the 2022 and 2020 editions (`cdc-svi-04`)
- **What happens:** Join the 2022 and 2020 county files on FIPS and the matched rows hold 327,486,276 people; the full 2022 file holds 331,097,593. The missing 3.6 million are all of Connecticut.
- **What to do:** Before joining SVI 2022 to older county data, or to any file still using Connecticut counties, count unmatched rows. Use a Census Bureau county-to-planning-region crosswalk or report Connecticut separately.
- **Source:** https://svi.cdc.gov/Documents/Data/2022/csv/states/SVI_2022_US.csv (probe, retrieved 2026-12-24)

### Averaging tract ranks does not give the county rank (`cdc-svi-05`)
- **What happens:** Average tract ranks by county and 265 counties reach 0.75; in CDC's county file 786 do.
- **What to do:** Take county ranks from the county file. Never average RPL_ values into a larger area.
- **Source:** https://www.atsdr.cdc.gov/place-health/php/svi/svi-frequently-asked-questions-faqs.html (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: US population (50 states and DC), 2018-2022 survey estimate, summed over tracts is 331,097,593 people.
- Compare your total with the published one: Zero-population tracts kept in the SVI 2022 files, US and Puerto Rico together is 520 census tracts.
- For a question about one state, use that state's file. For more than one state, use the US file. Never stack state files to make a national list.
- Drop rows where RPL_THEMES is below 0 before any average, sort or cutoff. Check each EP_ and EPL_ column too; their -999 rows differ.
- Do not subtract RPL_ or EPL_ values between editions. Compare EP_ percentages instead. Allow for margins of error and for the shared survey years: 2016-2020 and 2018-2022 overlap.
- Before joining SVI 2022 to older county data, or to any file still using Connecticut counties, count unmatched rows. Use a Census Bureau county-to-planning-region crosswalk or report Connecticut separately.
- Take county ranks from the county file. Never average RPL_ values into a larger area.

## FAQs

**Q: Has my county become more vulnerable since 2020?**
A: Every edition ranks places against each other in that edition, so the average is always about 0.5 and a place can move because others moved. Use instead: Compare the underlying measures (such as poverty share) from non-overlapping American Community Survey 5-year releases, with margins of error.

**Q: How many vulnerable people live here?**
A: SVI scores places, not people. A high-scoring tract contains many residents with none of the listed characteristics. Use instead: Use the E_ counts for one named characteristic, or Census Bureau Community Resilience Estimates for people by number of risk factors.

**Q: How likely is this county to have a disaster or heavy losses?**
A: The file has no hazard or loss data. Use instead: FEMA National Risk Index.
