# IPEDS: totals and subtotals share one file, so plain sums double or worse

- **Dataset:** IPEDS complete data files (`nces-ipeds`)
- **Publisher:** National Center for Education Statistics (NCES), U.S. Department of Education (https://nces.ed.gov/ipeds/use-the-data)
- **Domain:** education
- **Cited notes:** 7 (7 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/nces-ipeds/

## Direct answer

Take the file for your survey from the Complete Data Files page and use the version ending in _rv, the final release. The degrees file stores the all-programs total as an ordinary row beside the detail. Sum every bachelor's row for 2022-23 and you get 4,164,318; the correct count is 1,985,762. Keep CIPCODE 99 and MAJORNUM 1.

## Get the right file

On the Complete Data Files page, pick the year and take the file named for the survey: HD (directory), EF…A (fall enrollment), EFFY (12-month enrollment), C…_A (degrees), F…_F1A, _F2 and _F3 (finance), FLAGS (who reports for whom). Take the matching _Dict zip too. When the zip holds two CSVs, use the one ending in _rv: that is the final release. The one without a suffix is the earlier provisional release.

- **What went wrong when we tried:** The page redirects in a loop for a client that does not keep cookies; it loaded once cookies were kept. File downloads need no cookies: https://nces.ed.gov/ipeds/complete-data-files/EF2023A.zip works directly. In the 2024 Digest of Education Statistics, table 303.10 loaded, but the seven other tables we tried returned 404. The complete-data-files address returned 404 for EF2022A.zip; the older https://nces.ed.gov/ipeds/datacenter/data/EF2022A.zip worked, so follow the link on the page rather than guessing the address.
- **Is it the latest?** The table at the top of the Complete Data Files page lists provisional and final years for each survey. On December 24, 2026 fall enrollment was final through 2023 and provisional for 2024, and new files for 2025-26 directory data were posted. A zip with only one CSV has had only one release.
- **Tested edition:** 2023-24 collection: fall 2023 enrollment, final release (January 2026), with 2022-23 completions, 12-month enrollment and finance, and fall 2022 enrollment for the finance comparison
- **One row is:** EF2023A: one row per institution (UNITID) and student level (EFALEVEL). Other files: HD one row per institution; C one row per institution, CIPCODE, MAJORNUM and AWLEVEL. (115,190 rows in the file we opened)
- **Reading it:** Read UNITID, OPEID and CIPCODE as text. HD files start with a UTF-8 byte-order mark, so use utf-8-sig or the first column name is misread. Columns starting with X are flags for the number that follows (R = reported; letters such as P, N, L, K mean imputed). The row count here is ef2023a_rv.csv.
- **File:** https://nces.ed.gov/ipeds/complete-data-files/HD2023.zip (fetched 2026-12-24, sha256 4373206ec5294a7ccbb7b8cabfd190d9e3f1878831cf2be79f0ed9498121c23f)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/EF2023A.zip (fetched 2026-12-24, sha256 0238ff58ddf603b8606b1b131311e0b569323b787c395dc83b7830c987096cb0)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/EFFY2023.zip (fetched 2026-12-24, sha256 12a114278b150ef180d8ca58f4be01b11fb1c961542b4c30028db3885f7cb973)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/C2023_A.zip (fetched 2026-12-24, sha256 7319183cc51750c2ec39f2f419a54b16e26a81b464d5e407e1adf880e4fa3758)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/FLAGS2023.zip (fetched 2026-12-24, sha256 77f23ec720ab080284ad48448ccdd819da990efe0e152990054fc0d22e5a601e)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/F2223_F1A.zip (fetched 2026-12-24, sha256 f2780fba8023850ede7e5496351d71164bbf9ab2665f72f499bfb93182d12f5b)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/F2223_F2.zip (fetched 2026-12-24, sha256 c13009bc73ecf9a4c2404a88fd76752bdb4c8f6ee28f2fea4f34ca70f17c4cc7)
- **File:** https://nces.ed.gov/ipeds/complete-data-files/F2223_F3.zip (fetched 2026-12-24, sha256 29663faabf503d830faa2e0b75041639072e3bc40b4e27a0720bfcde65bd9fa2)
- **File:** https://nces.ed.gov/ipeds/datacenter/data/EF2022A.zip (fetched 2026-12-24, sha256 971fe8fad82ca03fbb1a72938fd7b2798176083734a100b6186d79bb537a0aba)

## Check your total

- Fall 2023 enrollment, degree-granting institutions, 50 states and DC (provisional file): 19,039,584 students from the file; 19,039,584 published at https://nces.ed.gov/programs/digest/d24/tables/dt24_303.10.asp. Match.
- Fall 2023 enrollment of women, same institutions (provisional file): 10,973,084 students from the file; 10,973,084 published at https://nces.ed.gov/programs/digest/d24/tables/dt24_303.10.asp. Match.
- Fall 2023 enrollment, same institutions, final file: 19,038,434 students from the file; 19,039,584 published at https://nces.ed.gov/programs/digest/d24/tables/dt24_303.10.asp. Within 0.5%. The Digest table matches the provisional file exactly. The final file is 1,150 lower because colleges revised their numbers.

## Questions it can answer

- How many students were in US colleges in fall 2023? ef2023a_rv.csv, EFALEVEL = 1, sum EFTOTLT, joined to HD2023 with DEGGRANT = 1, PSET4FLG 1 or 3 and FIPS 56 or below.
- How many bachelor's degrees were awarded in 2022-23? c2023_a_RV.csv, AWLEVEL = 5, CIPCODE = 99, MAJORNUM = 1, sum CTOTALT.
- How much does a public university spend? Look for its UNITID in F2223_F1A (F1C191) and, if absent, in F2223_F2 (F2E131). Check PRCH_F and IDX_F in FLAGS2023 to see which campuses the figure covers.

## What it cannot answer

- What do graduates earn? IPEDS collects nothing on earnings. Use instead: College Scorecard
- What is the latest enrollment, this term? The newest fall file on December 24, 2026 is provisional fall 2024. Use instead: National Student Clearinghouse Research Center, Clearinghouse Enrollment Insights

## What we did not check

- We found no published 2022-23 figure for completions, 12-month enrollment or finance to compare with; the 2023 Digest degree table marks 2022-23 as a projection.
- Imputation made almost no difference to fall 2023 headcount: 6 small institutions, 463 students. We did not measure it for finance, graduation rates or staffing.
- Files before 2022-23 were not opened, and the admissions, aid, graduation-rate and staff files were not opened.
- Finance totals can include hospitals and research, so spending per student is not a teaching cost.

## Worked scenario

- **Question:** How many bachelor's degrees did US colleges award in 2022-23?
- **Easy mistake:** Filter to bachelor's and sum CTOTALT and you get 4,164,318; the total row for first majors gives 1,985,762.
- **What to do:** For degrees awarded, use CIPCODE = 99 and MAJORNUM = 1. For one subject, drop CIPCODE 99 and decide whether to include second majors.

## Top caveats

### Degree totals sit in the same rows as the detail (`nces-ipeds-01`)
- **What happens:** Filter to bachelor's and sum CTOTALT and you get 4,164,318; the total row for first majors gives 1,985,762.
- **What to do:** For degrees awarded, use CIPCODE = 99 and MAJORNUM = 1. For one subject, drop CIPCODE 99 and decide whether to include second majors.
- **Source:** https://nces.ed.gov/ipeds/complete-data-files/C2023_A_Dict.zip (publisher, retrieved 2026-12-24)

### A parent campus can carry the spending of 22 campuses (`nces-ipeds-02`)
- **What happens:** Divide Penn State main campus expenses by its own enrollment and you get $161,917; using all 22 campuses the figure covers gives $91,929. Both include hospital spending.
- **What to do:** Before dividing money by students, use PRCH_F and IDX_F in the FLAGS file to add up enrollment for every campus the parent reports for. Match the years: 2022-23 finance goes with fall 2022 enrollment. Check hospital spending (F2E091) before calling the result a cost of education.
- **Source:** https://nces.ed.gov/ipeds/complete-data-files/FLAGS2023_Dict.zip (publisher, retrieved 2026-12-24)

### Some public universities are in the private nonprofit finance file (`nces-ipeds-03`)
- **What happens:** Use F1A alone and public institutions spent $464.9 billion; adding the public ones in F2 gives $481.4 billion.
- **What to do:** For public institutions, combine F1A and F2 and filter on CONTROL = 1 from the HD file. The column names differ: F1C191 and F2E131.
- **Source:** https://nces.ed.gov/ipeds/complete-data-files/F2223_F2_Dict.zip (publisher, retrieved 2026-12-24)

### The directory lists far more than degree-granting colleges (`nces-ipeds-04`)
- **What happens:** Count rows in HD2023 and you get 6,163; degree-granting colleges in the 50 states and DC number 3,908.
- **What to do:** To match published college counts and totals, keep DEGGRANT = 1, PSET4FLG 1 or 3, and FIPS 56 or below. Older guides say PSET4FLG = 1 only.
- **Source:** https://nces.ed.gov/ipeds/complete-data-files/HD2023_Dict.zip (publisher, retrieved 2026-12-24)

### Fall and 12-month enrollment are different counts (`nces-ipeds-05`)
- **What happens:** Use 12-month 2022-23 enrollment as if it were the fall count and you get 25.3 million; fall 2023 is 19.7 million. Part of the gap is the different year.
- **What to do:** Use the fall count to compare with most published totals. Use the 12-month count for colleges with rolling starts, and name which one you used.
- **Source:** https://nces.ed.gov/ipeds/complete-data-files/EFFY2023_Dict.zip (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Fall 2023 enrollment, degree-granting institutions, 50 states and DC (provisional file) is 19,039,584 students.
- Compare your total with the published one: Fall 2023 enrollment of women, same institutions (provisional file) is 10,973,084 students.
- For degrees awarded, use CIPCODE = 99 and MAJORNUM = 1. For one subject, drop CIPCODE 99 and decide whether to include second majors.
- Before dividing money by students, use PRCH_F and IDX_F in the FLAGS file to add up enrollment for every campus the parent reports for. Match the years: 2022-23 finance goes with fall 2022 enrollment. Check hospital spending (F2E091) before calling the result a cost of education.
- For public institutions, combine F1A and F2 and filter on CONTROL = 1 from the HD file. The column names differ: F1C191 and F2E131.
- To match published college counts and totals, keep DEGGRANT = 1, PSET4FLG 1 or 3, and FIPS 56 or below. Older guides say PSET4FLG = 1 only.
- Use the fall count to compare with most published totals. Use the 12-month count for colleges with rolling starts, and name which one you used.

## FAQs

**Q: What do graduates earn?**
A: IPEDS collects nothing on earnings. Use instead: College Scorecard

**Q: What is the latest enrollment, this term?**
A: The newest fall file on December 24, 2026 is provisional fall 2024. Use instead: National Student Clearinghouse Research Center, Clearinghouse Enrollment Insights
