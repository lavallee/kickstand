# FEMA disaster declarations: 1,369 rows for 2024, but only 100 major disasters

- **Dataset:** OpenFEMA Disaster Declarations Summaries, version 2 (`fema-disaster-declarations`)
- **Publisher:** Federal Emergency Management Agency (FEMA) (https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2)
- **Domain:** weather and disasters
- **Cited notes:** 8 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/fema-disaster-declarations/

## Direct answer

Download the full version 2 CSV, filter declarationType to DR for major disasters, and count distinct disasterNumber. Each row is one declaration in one county or other area, so counting rows gives 1,369 major disasters for 2024 when there were 100. To find disasters that opened help for individuals, check both ihProgramDeclared and iaProgramDeclared: the second is never set after January 2008.

## Get the right file

Download the full CSV from the version 2 address. Do not use the plain API address for totals: it returns 1,000 rows. The separate FemaWebDisasterDeclarations file (version 1) has one row per declaration and no counties; FemaWebDeclarationAreas is a much larger file for a different purpose.

- **What went wrong when we tried:** The CSV and API worked with no key. FEMA's web pages describing the dataset, the API and the declaration process refused our tool (HTTP 403 Access Denied), so field definitions were taken from FEMA's own machine-readable catalog on the same open API. The version 1 address for this dataset returns 404.
- **Is it the latest?** Look up DisasterDeclarationsSummaries in the OpenFemaDataSets catalog: check version (2), depDate (blank means not being retired) and lastDataSetRefresh. The feed is updated all day, so record your download time. Recent disasters gain counties later.
- **Tested edition:** Version 2, full CSV downloaded 2026-12-24 (declarations from 1953 to December 2026)
- **One row is:** One row per declaration per designated area (county, reservation, other area, or whole state) (70,707 rows in the file we opened)
- **Reading it:** UTF-8, one header row. Read fipsStateCode, fipsCountyCode and placeCode as text to keep leading zeros. Flags are 1 and 0 in the CSV. fipsCountyCode 000 means the whole state or a place that is not a county.
- **File:** https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries.csv (fetched 2026-12-24, sha256 747e33b661b8ef5e866971a75b95c461bc1a63392f14b12be86acaf465eee80f)
- **File:** https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries (fetched 2026-12-24, sha256 5a14f5c315c13ba4b53a100f9e3fcd39f70391046d99c78d2ebb77d65455b42c)
- **File:** https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$count=true&$top=1 (fetched 2026-12-24, sha256 21132f47e021162676565cbb186758ea4ca3f4de165ac2fca10181b68539cbaa)

## Check your total

- COVID-19 major disaster declarations as of March 25, 2021: 58 declarations from the file; 58 published at https://www.dhs.gov/archive/coronavirus/federal-response. Match.
- Major disaster declarations per fiscal year, average for 2015-2024: 63.5 declarations per year from the file; 63 published at https://www.everycrsreport.com/files/2025-01-02_IF12834_8e92084caee09d739a9898808ab4d0cc794ff499.html. Does not match. The Congressional Research Service prints a whole number; ours is 63.5, so its unrounded figure may differ slightly. It used this same FEMA dataset as of October 1, 2024, so this checks the counting method and is not independent evidence.

## Questions it can answer

- How many major disasters were declared in a year? Filter declarationType='DR' and the year of declarationDate, then count distinct disasterNumber. Name the year type: calendar or fiscal.
- Which counties were covered by a given disaster? Filter disasterNumber. List designatedArea and build the county code from fipsStateCode and fipsCountyCode where it is not 000; handle 000 rows separately.
- Which disasters opened help for individuals and households? declarationType='DR' and either ihProgramDeclared or iaProgramDeclared equal to 1; count distinct disasterNumber.

## What it cannot answer

- How much money did my county get after a disaster? This file says what was declared and which programs were opened. It has no dollar amounts. Use instead: OpenFEMA Public Assistance and Individual Assistance datasets
- Which requests for a disaster declaration were turned down? Only approved declarations are listed. Use instead: OpenFEMA DeclarationDenials
- How many wildfires were there? It lists only fires for which federal help was approved, and FEMA calls the fire records partial. Use instead: National Interagency Fire Center statistics

## What we did not check

- FEMA's own web pages were blocked to our tool, so guidance printed only there was not read.
- No FEMA report of yearly totals was found that we could open; the second check figure comes from the Congressional Research Service using the same data.
- FemaWebDisasterDeclarations listed five more disaster numbers than this file on the same day, all 1967-1979 typhoons with state code FM; we did not find out why.
- How accurate the records entered by hand for years before 1998 are.
- incidentId was tested on Helene only.

## Worked scenario

- **Question:** How many major disasters were declared last year, and was my county in any of them?
- **Easy mistake:** Count rows and 2024 had 1,369 major disasters; count distinct disaster numbers and it had 100.
- **What to do:** Count distinct disasterNumber. Count rows only when the question is about county designations.

## Top caveats

### Each row is one area, not one disaster (`fema-disaster-declarations-01`)
- **What happens:** Count rows and 2024 had 1,369 major disasters; count distinct disaster numbers and it had 100.
- **What to do:** Count distinct disasterNumber. Count rows only when the question is about county designations.
- **Source:** https://www.fema.gov/api/open/v1/OpenFemaDataSets.csv (publisher, retrieved 2026-12-24)

### The Individual Assistance flag stops in January 2008 (`fema-disaster-declarations-02`)
- **What happens:** Filter on iaProgramDeclared and 0 major disasters in fiscal 2015-2024 offered individual help; checking both flags gives 260, of which 58 were for COVID-19.
- **What to do:** Treat a disaster as opened for individual help when either flag is 1.
- **Source:** https://www.fema.gov/api/open/v1/OpenFemaDataSetFields.csv?$filter=openFemaDataSet%20eq%20%27DisasterDeclarationsSummaries%27 (publisher, retrieved 2026-12-24)

### The plain API address returns only 1,000 rows (`fema-disaster-declarations-03`)
- **What happens:** Call the API address once and you get 1,000 rows; the full file has 70,707.
- **What to do:** Download the CSV. If you must use the API, ask for $count=true, page with $skip and $top, and compare your rows with the count.
- **Source:** https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries (publisher, retrieved 2026-12-24)

### COVID-19 declarations make up most of the 2020 count (`fema-disaster-declarations-04`)
- **What happens:** Count every 2020 declaration and there are 237; without COVID-19 there are 72.
- **What to do:** Show 2020 with and without incidentType='Biological', and say which one you use.
- **Source:** https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries.csv (probe, retrieved 2026-12-24)

### Emergencies and fires are mixed in with major disasters (`fema-disaster-declarations-05`)
- **What happens:** Count every declaration and 2024 had 182 "disasters"; 100 were major disasters.
- **What to do:** Filter declarationType='DR' for "disasters", or name all the types you include.
- **Source:** https://www.fema.gov/api/open/v1/OpenFemaDataSets.csv (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: COVID-19 major disaster declarations as of March 25, 2021 is 58 declarations.
- Compare your total with the published one: Major disaster declarations per fiscal year, average for 2015-2024 is 63 declarations per year.
- Count distinct disasterNumber. Count rows only when the question is about county designations.
- Treat a disaster as opened for individual help when either flag is 1.
- Download the CSV. If you must use the API, ask for $count=true, page with $skip and $top, and compare your rows with the count.
- Show 2020 with and without incidentType='Biological', and say which one you use.
- Filter declarationType='DR' for "disasters", or name all the types you include.

## FAQs

**Q: How much money did my county get after a disaster?**
A: This file says what was declared and which programs were opened. It has no dollar amounts. Use instead: OpenFEMA Public Assistance and Individual Assistance datasets

**Q: Which requests for a disaster declaration were turned down?**
A: Only approved declarations are listed. Use instead: OpenFEMA DeclarationDenials

**Q: How many wildfires were there?**
A: It lists only fires for which federal help was approved, and FEMA calls the fire records partial. Use instead: National Interagency Fire Center statistics
