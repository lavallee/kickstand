# Occupational wages (OEWS): state files and BLS files use different dates

- **Dataset:** Occupational Employment and Wage Statistics (OEWS) (`bls-oews`)
- **Publisher:** U.S. Bureau of Labor Statistics with state workforce agencies (https://www.bls.gov/oes/)
- **Domain:** Jobs and wages
- **Cited notes:** 8 (5 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/bls-oews/

## Direct answer

Take both sides of a pay comparison from BLS, or both from the same state file. California's 2026 file puts nurses' mean pay at $74.27 an hour, against $72.25 in the BLS May 2025 estimates. Set the state figure beside the national one and California nurses appear to earn 52.3% more; with BLS for both it is 48.2%. New York says it moves its wages to a later date; that California does so is our inference.

## Get the right file

The start page is one working example: mean hourly pay for nurses in the Los Angeles metro area, which opens in a browser. BLS figures for one occupation and area, by script: POST {"seriesid":["OEUM003108000000029114103"]} to https://api.bls.gov/publicAPI/v1/timeseries/data/; no key is needed. The ID is OEU + area type (N nation, S state, M metro) + 7-digit area + 6-digit industry (000000 for all) + 6-digit occupation + 2-digit measure (01 jobs, 03 mean hourly, 04 mean annual, 08 median hourly, 13 median annual). For every occupation in a state, use the state's file: California at https://data.ca.gov/dataset/oews, New York at https://data.ny.gov/resource/gkgz-nw24.csv?$limit=100000. State files are not the BLS edition. New York says it moves wages forward to a later date, and California appears to do the same. In a browser, a person can look for the all-areas download on the BLS OEWS tables page, which we could not open.

- **What went wrong when we tried:** On 2026-12-24 the plain tool identifier Kickstand-Harvest/1.0 got HTTP 403 (a page titled Access Denied) from www.bls.gov, including the bulk zip address we tried (oesm25ma.zip). The page cites the BLS usage policy for bots. We did not add contact details or try to get around it. flag.dol.gov also returned 403. New York's old download address (rows.csv) returned 410 Gone; the /resource/ address worked. The API and data.ca.gov worked.
- **Is it the latest?** BLS estimates are for May and come out about a year later. The API returned 2025 only. California labels its edition by Year and Quarter (2026, 1st Qtr); that edition appears to be the BLS May 2025 estimates with updated wages, not May 2026, because the job counts we compared are identical.
- **Tested edition:** BLS May 2025 estimates (25 series), California state file 2009-2026, New York state file for first quarter 2026
- **One row is:** California file: one row per area, year, occupation and wage type (hourly or annual) (580,790 rows in the file we opened)
- **Reading it:** CSV with one header row. Read the occupation code as text: the all-occupations code is 0 in earlier years and 000000 in 2026. Trim occupation titles, and lower-case Wage Type because its spelling changes. Unpublished wages are 0 through 2017 and blank from 2018.
- **File:** https://publish.data.ca.gov/dataset/6411456b-594b-4b73-af57-ce8dd401f2e2/resource/aef4c53a-7e17-418c-acc1-d189e39b6caa/download/oews-2009-2026_original.csv (fetched 2026-12-24, sha256 58d7d062f38594498b7c1258ec35d4a7e0cc4f62caf554904381c44616c6e262)
- **File:** https://api.bls.gov/publicAPI/v1/timeseries/data/ (fetched 2026-12-24, sha256 e107c93418f27bf047ffda787f2643a5f43def5fb20016f40b5a3aea139bf206)
- **File:** https://data.ny.gov/resource/gkgz-nw24.csv?$limit=100000 (fetched 2026-12-24, sha256 c0cb102a087c151510dcded5e40dd55ca57617e321a0804e86dcba4d777284b4)

## Check your total

- Mean hourly wage, registered nurses, United States, May 2025: 48.76 dollars per hour from the file; 48.76 published at https://www.federalregister.gov/documents/full_text/html/2026/10/30/2026-22194.html. Match.
- All jobs, California (2026 state file against BLS May 2025): 18,213,700 jobs from the file; 18,213,700 published at https://api.bls.gov/publicAPI/v1/timeseries/data/. Match. California republishes estimates from the same survey, so this confirms the row and edition, not the estimate itself.

## Questions it can answer

- What does a nurse, teacher or cook earn in my metro area? BLS API, measure 08 (median hourly) or 13 (median annual) for the metro area. In the California file: one Year, one Area Name, one Wage Type, and the 50th Percentile (Median) Wage column.
- How does local pay compare with the national figure? BLS API for both, same measure and same year. Do not put a state-file wage beside a BLS national wage.
- How many people work in an occupation here? BLS API measure 01, or Number of Employed in the state file. This is an estimate of wage and salary jobs and leaves out the self-employed.

## What it cannot answer

- How much have nurses' wages risen over five years? Each edition pools three years of survey responses, and publishers say not to use it as a time series. Use instead: BLS Employment Cost Index for wage growth; Quarterly Census of Employment and Wages for local pay by industry
- What do gig workers or self-employed contractors earn? The survey covers employees only. Use instead: American Community Survey, class of worker; Census Nonemployer Statistics
- What does a named employer pay? Only area and occupation estimates are published. Use instead: Public payroll records for government employers

## What we did not check

- We did not open the BLS all-areas zip, so its suppression symbols (and its marker for wages above the top published value) were not checked.
- The API does not say why a value is missing. Our reading of California's zeros comes from the pattern in the file, not from a California document.
- That California also updates wages to the first quarter is our inference: job counts for nurses match BLS May 2025 exactly while the wage is higher. New York states this outright.
- Relative standard errors were not used to test any comparison.

## Worked scenario

- **Question:** How does pay for nurses here compare with the national average?
- **Easy mistake:** Put California's own 2026 file beside the BLS national wage and nurses earn 52.3% more; with BLS May 2025 for both it is 48.2%.
- **What to do:** Take both sides of a comparison from BLS, or both from the same state file. Name the edition and the date the wages refer to.

## Top caveats

### State files can carry later wages than BLS (`bls-oews-01`)
- **What happens:** Put California's own 2026 file beside the BLS national wage and nurses earn 52.3% more; with BLS May 2025 for both it is 48.2%.
- **What to do:** Take both sides of a comparison from BLS, or both from the same state file. Name the edition and the date the wages refer to.
- **Source:** https://data.ny.gov/api/views/gkgz-nw24/files/6aac0f06-0bd5-4da5-9413-634586fd61d2?download=true&filename=NYSDOL_OEWS_Overview.pdf (publisher, retrieved 2026-12-24)

### Zeros in older California files mean "not published" (`bls-oews-02`)
- **What happens:** Filter for medians under $10 and you get 78 occupations; without the zeros there is 1.
- **What to do:** Turn 0 into missing before any sort, average or filter on wages.
- **Source:** https://publish.data.ca.gov/dataset/6411456b-594b-4b73-af57-ce8dd401f2e2/resource/aef4c53a-7e17-418c-acc1-d189e39b6caa/download/oews-2009-2026_original.csv (probe, retrieved 2026-12-24)

### California rows mix totals, groups and two pay types (`bls-oews-03`)
- **What happens:** Add up Number of Employed for California and you get 109,154,120 jobs; the total row says 18,213,700.
- **What to do:** Keep one Wage Type. For a total, use the all-occupations row (code 000000 in 2026) instead of adding rows.
- **Source:** https://publish.data.ca.gov/dataset/6411456b-594b-4b73-af57-ce8dd401f2e2/resource/aef4c53a-7e17-418c-acc1-d189e39b6caa/download/oews-2009-2026_original.csv (probe, retrieved 2026-12-24)

### Occupation codes split between 2021 and 2022 (`bls-oews-04`)
- **What happens:** Compare the software developer rows and jobs fell 8.6%; with testers added back they rose 5.0%.
- **What to do:** Before comparing editions, check that the code and title are the same, and add split occupations back together. Even then, treat the change as rough.
- **Source:** https://data.ca.gov/api/3/action/package_show?id=oews (publisher, retrieved 2026-12-24)

### The BLS Los Angeles metro area includes Orange County (`bls-oews-05`)
- **What happens:** Use the BLS Los Angeles metro figure for the county and you get 109,360 nurses; the county division has 84,370.
- **What to do:** Check the area name before calling a figure "Los Angeles County". For the county alone, use California's Los Angeles-Long Beach-Glendale division.
- **Source:** https://publish.data.ca.gov/dataset/6411456b-594b-4b73-af57-ce8dd401f2e2/resource/aef4c53a-7e17-418c-acc1-d189e39b6caa/download/oews-2009-2026_original.csv (probe, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Mean hourly wage, registered nurses, United States, May 2025 is 48.76 dollars per hour.
- Compare your total with the published one: All jobs, California (2026 state file against BLS May 2025) is 18,213,700 jobs.
- Take both sides of a comparison from BLS, or both from the same state file. Name the edition and the date the wages refer to.
- Turn 0 into missing before any sort, average or filter on wages.
- Keep one Wage Type. For a total, use the all-occupations row (code 000000 in 2026) instead of adding rows.
- Before comparing editions, check that the code and title are the same, and add split occupations back together. Even then, treat the change as rough.
- Check the area name before calling a figure "Los Angeles County". For the county alone, use California's Los Angeles-Long Beach-Glendale division.

## FAQs

**Q: How much have nurses' wages risen over five years?**
A: Each edition pools three years of survey responses, and publishers say not to use it as a time series. Use instead: BLS Employment Cost Index for wage growth; Quarterly Census of Employment and Wages for local pay by industry

**Q: What do gig workers or self-employed contractors earn?**
A: The survey covers employees only. Use instead: American Community Survey, class of worker; Census Nonemployer Statistics

**Q: What does a named employer pay?**
A: Only area and occupation estimates are published. Use instead: Public payroll records for government employers
