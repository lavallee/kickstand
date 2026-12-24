# College Scorecard: campuses that share an ID repeat the same earnings data

- **Dataset:** College Scorecard: institution and field-of-study files (`ed-college-scorecard`)
- **Publisher:** U.S. Department of Education (https://collegescorecard.ed.gov/data/)
- **Domain:** education
- **Cited notes:** 9 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/ed-college-scorecard/

## Direct answer

Use the Most Recent Institution-Level Data file for colleges and the field-of-study file for majors. Earnings are calculated for a whole college and copied to every campus that shares its six-digit OPEID. Add up bachelor's nursing graduates over every row and you get 385,561; count each college once and you get 175,078. Keep one row per OPEID6, program and credential before you add or average.

## Get the right file

On the Download the Data page take "Most Recent Institution-Level Data" for one row per college, or "Most Recent Data by Field of Study" for one row per college, program and credential. Take the 536 MB "All Data Files" zip only for a time series. Do not use its newest yearly file (MERGED2025_26_PP.csv) for earnings: that column has no values yet.

- **What went wrong when we tried:** Nothing was blocked. File names carry a release date, so links break at each update: the undated name Most-Recent-Cohorts-Institution.csv returned 404 on both the current download host and the older ed-public-download.app.cloud.gov host. Start from the page, not a saved link.
- **Is it the latest?** The download page prints "This data was last updated"; the Change Log says what changed. For the year behind each column, read the Most_Recent_Inst_Cohort_Map sheet of the data dictionary: one row of the most-recent file mixes years.
- **Tested edition:** Most recent cohorts: institution file dated November 2, 2026; field-of-study file dated October 15, 2026
- **One row is:** Institution file: one row per UNITID (a campus or reporting unit). Field-of-study file: one row per UNITID, OPEID6, four-digit CIPCODE and CREDLEV (223,587 rows). (6,272 rows in the file we opened)
- **Reading it:** Read everything as text, then convert. OPEID, OPEID6 and CIPCODE have leading zeros. "PS" means suppressed for privacy and "NA" means not available; both appear inside numeric columns. The row count here is the institution file.
- **File:** https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Institution_11022026.zip (fetched 2026-12-24, sha256 4c31be45bb6defc17a972a8084a88d3d7ba4a4044884ea9529c03c7570a7305d)
- **File:** https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Field-of-Study_10152026.zip (fetched 2026-12-24, sha256 d42cd9ec5ffb4868e0f87f988fdbe10dc6c78adf427f9f6e5026a706d715be06)
- **File:** https://ed-public-download.scorecard.network/downloads/College_Scorecard_Raw_Data_11022026.zip (fetched 2026-12-24, sha256 ec66842e4c788a77818b81f23f2262020127d0524cc7132cf96e3207da463ec7)

## Check your total

- Median change from four-year to five-year median earnings, across institutions with both: 1,187.0 dollars from the file; 1,187 published at https://collegescorecard.ed.gov/files/GraduateStudentsEarningsErrata.pdf. Match.
- Institutions with both a four-year and a five-year median earnings figure: 3,928 institutions (six-digit OPEID) from the file; 3,929 published at https://collegescorecard.ed.gov/files/GraduateStudentsEarningsErrata.pdf. Within 0.5%. One fewer than published. We grouped the most-recent file by OPEID6; the Department may have used a slightly different institution list. We did not identify the missing one.

## Questions it can answer

- What do former students of this college earn? Institution file, MD_EARN_WNE_P10 (ten years after entry) or MD_EARN_WNE_5YR (five years after completing). Say that it covers federally aided students who were working and not enrolled, and that all campuses sharing an OPEID6 show the same figure.
- What do graduates of a given major at this college earn, and how much did they borrow? Field-of-study file, filter UNITID, CIPCODE (four digits, no dot) and CREDLEV (3 = bachelor's); EARN_MDN_5YR and DEBT_ALL_STGP_EVAL_MDN.
- What share of undergraduates get Pell Grants, across a group of colleges? Institution file, PCTPELL weighted by UGDS. UGDS counts degree-seeking undergraduates only, so this is an approximation.

## What it cannot answer

- Which campus of a multi-campus college has the better earnings? Earnings and debt are calculated for the whole six-digit OPEID and copied to every campus. Use instead: No campus-level earnings figure exists in this file. Report the figure as covering the whole college.
- What do all graduates earn, including those who took no federal aid? Earnings cover only students who received federal grants or loans. Use instead: Census Post-Secondary Employment Outcomes (PSEO), for participating states and institutions.
- How many students are enrolled in total? UGDS is degree-seeking undergraduates only. Use instead: IPEDS Fall Enrollment, file EF2023A.

## What we did not check

- Only the most-recent files and the 2022-23 and later yearly files were opened; older yearly files were not checked.
- The errata table does not say how it defined institutions that offer graduate programs. Using HIGHDEG = 4 we match its median change for that group ($1,103) but not its count (we get more).
- We could not measure how far earnings of aided students differ from earnings of all students; the file has no figures for unaided students.
- PCTPELL and UGDS come from different IPEDS surveys and years, so the weighted Pell share is approximate.

## Worked scenario

- **Question:** How many bachelor's nursing graduates are in the College Scorecard earnings data?
- **Easy mistake:** Sum EARN_COUNT_WNE_4YR over every bachelor's nursing row and you get 385,561; one row per OPEID6 gives 175,078, close to the file's own national figure of 177,924.
- **What to do:** Before summing or averaging any EARN_ or DEBT_ column, keep one row per OPEID6, CIPCODE and CREDLEV. For a national figure use the _NAT columns where they are filled.

## Top caveats

### Field-of-study earnings repeat across campuses (`ed-college-scorecard-01`)
- **What happens:** Sum EARN_COUNT_WNE_4YR over every bachelor's nursing row and you get 385,561; one row per OPEID6 gives 175,078, close to the file's own national figure of 177,924.
- **What to do:** Before summing or averaging any EARN_ or DEBT_ column, keep one row per OPEID6, CIPCODE and CREDLEV. For a national figure use the _NAT columns where they are filled.
- **Source:** https://collegescorecard.ed.gov/files/FieldOfStudyDataDocumentation.pdf (publisher, retrieved 2026-12-24)

### Institution earnings repeat across campuses too (`ed-college-scorecard-02`)
- **What happens:** Sum COUNT_WNE_P10 over all rows and you get 14.5 million; one row per OPEID6 gives 7.0 million.
- **What to do:** Count or average earnings by OPEID6, not by UNITID, and never rank campuses of one college against each other on earnings.
- **Source:** https://collegescorecard.ed.gov/files/InstitutionDataDocumentation.pdf (publisher, retrieved 2026-12-24)

### The newest yearly file has no earnings in it (`ed-college-scorecard-03`)
- **What happens:** Open MERGED2025_26_PP.csv and 0 institutions have ten-year earnings; the most-recent file has 5,289.
- **What to do:** For current earnings use the Most-Recent-Cohorts files. For a time series, check the cohort map sheet of the dictionary for which yearly file holds each column.
- **Source:** https://collegescorecard.ed.gov/files/InstitutionDataDocumentation.pdf (publisher, retrieved 2026-12-24)

### Suppressed values are now written PS, not PrivacySuppressed (`ed-college-scorecard-04`)
- **What happens:** Search for "PrivacySuppressed" and you find 0 institutions; the current code PS marks 622.
- **What to do:** Treat PS and NA as separate missing codes, and update any script written before May 2024. Pandas turns NA into a blank by default but leaves PS as text.
- **Source:** https://collegescorecard.ed.gov/data/changelog/ (publisher, retrieved 2026-12-24)

### Most programs lack earnings, but most graduates are covered (`ed-college-scorecard-05`)
- **What happens:** Count programs and 62.0% of bachelor's rows lack earnings; weighted by degrees awarded it is 18.5%.
- **What to do:** When describing coverage, weight by graduates (IPEDSCOUNT2) as well as counting programs, and say that small programs are the ones missing.
- **Source:** https://collegescorecard.ed.gov/files/FieldOfStudyDataDocumentation.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Median change from four-year to five-year median earnings, across institutions with both is 1,187 dollars.
- Compare your total with the published one: Institutions with both a four-year and a five-year median earnings figure is 3,929 institutions (six-digit OPEID).
- Before summing or averaging any EARN_ or DEBT_ column, keep one row per OPEID6, CIPCODE and CREDLEV. For a national figure use the _NAT columns where they are filled.
- Count or average earnings by OPEID6, not by UNITID, and never rank campuses of one college against each other on earnings.
- For current earnings use the Most-Recent-Cohorts files. For a time series, check the cohort map sheet of the dictionary for which yearly file holds each column.
- Treat PS and NA as separate missing codes, and update any script written before May 2024. Pandas turns NA into a blank by default but leaves PS as text.
- When describing coverage, weight by graduates (IPEDSCOUNT2) as well as counting programs, and say that small programs are the ones missing.

## FAQs

**Q: Which campus of a multi-campus college has the better earnings?**
A: Earnings and debt are calculated for the whole six-digit OPEID and copied to every campus. Use instead: No campus-level earnings figure exists in this file. Report the figure as covering the whole college.

**Q: What do all graduates earn, including those who took no federal aid?**
A: Earnings cover only students who received federal grants or loans. Use instead: Census Post-Secondary Employment Outcomes (PSEO), for participating states and institutions.

**Q: How many students are enrolled in total?**
A: UGDS is degree-seeking undergraduates only. Use instead: IPEDS Fall Enrollment, file EF2023A.
