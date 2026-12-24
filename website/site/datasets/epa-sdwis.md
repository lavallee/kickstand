# EPA drinking water data: only about one in ten violations is health-based

- **Dataset:** Safe Drinking Water Information System (SDWIS) data from ECHO (`epa-sdwis`)
- **Publisher:** U.S. Environmental Protection Agency (EPA) (https://echo.epa.gov/tools/data-downloads/sdwa-download-summary)
- **Domain:** environment and public health
- **Cited notes:** 8 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/epa-sdwis/

## Direct answer

Download SDWA_latest_downloads.zip from EPA's ECHO site and count each violation once, by PWSID and VIOLATION_ID. The file holds 5,417,898 violations, but only 566,840 are health-based; the rest are mostly late or missing tests, reports and notices. Filter IS_HEALTH_BASED_IND to Y before writing about unsafe water. For a national count of systems, quote EPA's annual report, because the file does not reproduce it.

## Get the right file

On the ECHO data downloads page take SDWA_latest_downloads.zip (558 MB; 5.2 GB unzipped). Use SDWA_PUB_WATER_SYSTEMS.csv for systems, SDWA_VIOLATIONS_ENFORCEMENT.csv (4.1 GB) for violations and SDWA_GEOGRAPHIC_AREAS.csv for places served. The similarly named SDWA_system_search_download.zip belongs to the search tool and is not this file.

- **What went wrong when we tried:** The download worked without a key. The violations file is too large for a spreadsheet. EPA's dashboard help page says it counts systems with at least one uncorrected violation during the year and that calendar-year figures are frozen, but it does not give the exact query or the date of the frozen data.
- **Is it the latest?** SUBMISSIONYEARQUARTER inside the files gives the snapshot (2026Q3 here). The ECHO "About the Data" page gives the last and next extract dates; it listed 10/7/2026 and 1/13/2027. The file name never changes.
- **Tested edition:** 2026Q3 quarterly snapshot, files dated 2026-10-13
- **One row is:** SDWA_PUB_WATER_SYSTEMS: one row per water system, active or not. SDWA_VIOLATIONS_ENFORCEMENT: one row per violation and enforcement action. (434,757 rows in the file we opened)
- **Reading it:** Comma-separated, quoted, one header row. Read all codes as text (rule 111, contaminant 1040, ZIP codes). Dates are MM/DD/YYYY. A blank NON_COMPL_PER_END_DATE means the violation is still open. The row count is for the systems file.
- **File:** https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip (fetched 2026-12-24, sha256 4d92d5f46b423742d5fd608257dc63ef666a832d9211199c28434cd8f41dccb0)

## Check your total

- Public water systems active in calendar year 2023: 149,101 water systems from the file; 148,541 published at https://www.epa.gov/compliance/providing-safe-drinking-water-america-2023-national-public-water-systems-compliance. Within 0.5%. Ours is 0.4 percent higher. We rebuilt 2023 from a 2026 snapshot: systems active now or closed on or after January 1, 2023, and first reported before 2024. EPA used an earlier snapshot.
- Water systems with any violation in 2023: 43,783 water systems from the file; 40,982 published at https://www.epa.gov/compliance/providing-safe-drinking-water-america-2023-national-public-water-systems-compliance. Does not match. Ours is 6.8 percent higher. EPA's calendar-year figures are frozen, while our file includes later reports and corrections. We could not reproduce EPA's figure exactly.
- Water systems with a health-based violation in 2023: 7,589 water systems from the file; 6,045 published at https://www.epa.gov/compliance/providing-safe-drinking-water-america-2023-national-public-water-systems-compliance. Does not match. Does not reconcile: use EPA's 6,045, not our 7,589, as the national count. Ours is 26 percent higher. We tried begin dates only (5,249), leaving out Archived violations (6,800), and community systems only (3,650). Late reporting is probably part of it: keeping only violations first reported to EPA by March 2024 gives 6,447. But that same cut makes the count for any violation too low (35,888 against EPA's 40,982), so it is not the full answer.

## Questions it can answer

- Which water systems in my state broke a health standard in a given year? Violations file: IS_HEALTH_BASED_IND='Y', NON_COMPL_PER_BEGIN_DATE on or before December 31, and NON_COMPL_PER_END_DATE blank or on or after January 1. Join to the systems file on PWSID, filter PRIMACY_AGENCY_CODE, and list the systems with their dates and rules. Use this to find and name systems, not as an official count: the same method gives 26 percent more systems than EPA's 2023 national report.
- What is my town water system's violation record? Find its PWSID in the systems file, then list distinct VIOLATION_ID for that PWSID with rule, dates and VIOLATION_STATUS.
- How many community water systems are there, by size? Systems file: PWS_ACTIVITY_CODE='A' and PWS_TYPE_CODE='CWS', grouped by POP_CAT_5_CODE.

## What it cannot answer

- Is the water at my address safe to drink today? It records violations reported by states each quarter. It does not hold most test results, and EPA says it knows of underreporting. Use instead: The utility's annual Consumer Confidence Report, or a test of the tap
- Which neighborhoods does a system serve? The file names counties, cities or ZIP codes, not boundaries, and EPA says areas served may be incomplete. Use instead: EPA Community Water System Service Area Boundaries
- What share of the population has bad water? Wholesale and retail systems both count the same people, so populations cannot be added. Use instead: Report the number of systems, or people served by each named system

## What we did not check

- How EPA computes its health-based total: we get 7,589 systems for 2023 and EPA prints 6,045. None of the definitions we tried matches both that figure and EPA's count for any violation.
- How complete state reporting is. EPA says it is aware of inaccuracies and underreporting.
- Some MWRA customers buy only part of their water or use it as backup, so the seven counties are an upper bound for its regular service.
- Lead and copper samples, site visits and public notice files were not analysed.

## Worked scenario

- **Question:** Has my town's water system broken a health standard?
- **Easy mistake:** Treat every violation as unsafe water and the file has 5,417,898; 566,840 of them, about one in ten, are health-based.
- **What to do:** Use IS_HEALTH_BASED_IND='Y' for claims about health standards, and report the other failures separately. Health-based also covers required treatment steps that were not done, so check VIOLATION_CATEGORY_CODE before writing that a contaminant was found.

## Top caveats

### Most violations are missed tests or paperwork, not health standards (`epa-sdwis-03`)
- **What happens:** Treat every violation as unsafe water and the file has 5,417,898; 566,840 of them, about one in ten, are health-based.
- **What to do:** Use IS_HEALTH_BASED_IND='Y' for claims about health standards, and report the other failures separately. Health-based also covers required treatment steps that were not done, so check VIOLATION_CATEGORY_CODE before writing that a contaminant was found.
- **Source:** https://www.epa.gov/compliance/providing-safe-drinking-water-america-2023-national-public-water-systems-compliance (publisher, retrieved 2026-12-24)

### One violation can fill up to 90 rows (`epa-sdwis-01`)
- **What happens:** Count the rows and the file has 15,550,611 violations; it has 5,417,898.
- **What to do:** Drop rows with a blank VIOLATION_ID, then keep one row per PWSID and VIOLATION_ID before counting.
- **Source:** https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip (probe, retrieved 2026-12-24)

### Violation numbers repeat across water systems (`epa-sdwis-02`)
- **What happens:** Count distinct VIOLATION_ID and the file has 2,332,390 violations; with PWSID it has 5,417,898.
- **What to do:** Always use PWSID and VIOLATION_ID together to count or join.
- **Source:** https://echo.epa.gov/tools/data-downloads/sdwa-download-summary (publisher, retrieved 2026-12-24)

### Two thirds of the systems listed are no longer active (`epa-sdwis-04`)
- **What happens:** Count rows and the country has 434,757 water systems; 143,024 are active.
- **What to do:** Filter PWS_ACTIVITY_CODE='A' before counting systems or adding anything up.
- **Source:** https://echo.epa.gov/tools/data-downloads/sdwa-download-summary (publisher, retrieved 2026-12-24)

### Most public water systems do not supply homes (`epa-sdwis-05`)
- **What happens:** Count active systems as utilities and there are 143,024; 49,342 are community systems.
- **What to do:** Filter PWS_TYPE_CODE='CWS' for questions about utilities or household water.
- **Source:** https://echo.epa.gov/tools/data-downloads/sdwa-download-summary (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Public water systems active in calendar year 2023 is 148,541 water systems.
- Compare your total with the published one: Water systems with any violation in 2023 is 40,982 water systems.
- Use IS_HEALTH_BASED_IND='Y' for claims about health standards, and report the other failures separately. Health-based also covers required treatment steps that were not done, so check VIOLATION_CATEGORY_CODE before writing that a contaminant was found.
- Drop rows with a blank VIOLATION_ID, then keep one row per PWSID and VIOLATION_ID before counting.
- Always use PWSID and VIOLATION_ID together to count or join.
- Filter PWS_ACTIVITY_CODE='A' before counting systems or adding anything up.
- Filter PWS_TYPE_CODE='CWS' for questions about utilities or household water.

## FAQs

**Q: Is the water at my address safe to drink today?**
A: It records violations reported by states each quarter. It does not hold most test results, and EPA says it knows of underreporting. Use instead: The utility's annual Consumer Confidence Report, or a test of the tap

**Q: Which neighborhoods does a system serve?**
A: The file names counties, cities or ZIP codes, not boundaries, and EPA says areas served may be incomplete. Use instead: EPA Community Water System Service Area Boundaries

**Q: What share of the population has bad water?**
A: Wholesale and retail systems both count the same people, so populations cannot be added. Use instead: Report the number of systems, or people served by each named system
