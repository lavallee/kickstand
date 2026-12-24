# Why does EPA data show so many drinking water violations?

Download SDWA_latest_downloads.zip from EPA's ECHO site and count each violation once, by PWSID and VIOLATION_ID. The file holds 5,417,898 violations, but only 566,840 are health-based; the rest are mostly late or missing tests, reports and notices. Filter IS_HEALTH_BASED_IND to Y before writing about unsafe water. For a national count of systems, quote EPA's annual report, because the file does not reproduce it.

## Checklist

- Compare your total with the published one: Public water systems active in calendar year 2023 is 148,541 water systems.
- Compare your total with the published one: Water systems with any violation in 2023 is 40,982 water systems.
- Use IS_HEALTH_BASED_IND='Y' for claims about health standards, and report the other failures separately. Health-based also covers required treatment steps that were not done, so check VIOLATION_CATEGORY_CODE before writing that a contaminant was found.
- Drop rows with a blank VIOLATION_ID, then keep one row per PWSID and VIOLATION_ID before counting.
- Always use PWSID and VIOLATION_ID together to count or join.
- Filter PWS_ACTIVITY_CODE='A' before counting systems or adding anything up.
- Filter PWS_TYPE_CODE='CWS' for questions about utilities or household water.

Full dataset guide: https://kickstand.fyi/datasets/epa-sdwis/
