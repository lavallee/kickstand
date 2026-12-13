# NCES Common Core of Data: mismatched rollups, negative codes, and stripped school IDs

- **Dataset:** NCES Common Core of Data (CCD) (`nces-ccd`)
- **Publisher:** National Center for Education Statistics (https://nces.ed.gov/ccd/)
- **Domain:** Education (National)
- **Verified public items:** 34
- **Canonical URL:** https://kickstand.fyi/datasets/nces-ccd/

## Direct answer

In the National Center for Education Statistics Common Core of Data (CCD), summing school-level enrollment can diverge from district and state totals. Some students served by a district are not assigned to any school in the school universe, some schools are operated by a state board instead of a local agency, and NCES does not routinely impute missing values at the district or school level even when state totals are imputed. Use district membership files for district totals and the State Nonfiscal Survey for official state totals.

## Worked scenario

- **Question:** How many public school students were enrolled in our local school district this year?
- **Naive agent mistake:** An unguided agent downloads the CCD school-level membership file, filters to the district, and sums enrollment across all school rows (trap nces-ccd-05). That rollup omits students served by the district who are not assigned to any school in the school universe, understating total district enrollment.
- **Editor's Receipt check:** An Editor's Receipt checks the CCD source level and flags that district enrollment was rolled up from the school universe instead of read from the district membership file (nces-ccd-05), prompting the analyst to switch to the LEA-level membership product before publication.

## Top verified traps

### District enrollment can exceed summed school totals (`nces-ccd-05`)
- **What happens:** Some students served by a school district are not assigned to any school in the CCD school universe. Summing school-level enrollment rows therefore produces a figure that can legitimately differ from the district's actual enrollment count.
- **What to do:** Use the CCD district membership file for district totals instead of rolling up school-level rows.
- **Source:** https://nces.ed.gov/statprog/handbook/ccd_dataquality.asp (publisher, retrieved 2026-12-05)

### Official state totals require the State Nonfiscal Survey (`nces-ccd-07`)
- **What happens:** Aggregating micro-level school or district directory files to build statewide enrollment can diverge from official figures published by NCES.
- **What to do:** Use the CCD State Nonfiscal Survey product whenever reporting official state-level totals.
- **Source:** https://nces.ed.gov/statprog/handbook/ccd_dataquality.asp (publisher, retrieved 2026-12-05)

### Long-form membership files repeat school and district IDs (`nces-ccd-03`)
- **What happens:** CCD membership tables are distributed in long form broken out by grade, sex, and race, so the same school or district identifier recurs across many rows. Joining or summing without filtering duplicates enrollment counts.
- **What to do:** Filter to the exact membership dimensions you need before joining tables or computing totals.
- **Source:** https://nces.ed.gov/ccd/quickfacts.asp (publisher, retrieved 2026-12-05)

### Suppressed values coded as -9 distort totals (`nces-ccd-11`)
- **What happens:** In historical CCD files, suppressed cells are replaced with the sentinel code -9. Summing those cells raw drags totals downward, while replacing them with zeros silently understates true counts.
- **What to do:** Decode and mark suppressed cells separately before aggregation, and report how much of the universe is suppressed.
- **Source:** https://nces.ed.gov/ccd/pdf/2016077_Documentation_062916.pdf (publisher, retrieved 2026-12-05)

### Numeric parsing strips leading zeros from school IDs (`nces-ccd-24`)
- **What happens:** Twelve-character NCESSCH school identifiers frequently begin with leading zeros—for example, 1,528 distinct NCESSCH values in an Urban Institute Alabama 2022 directory slice. Parsing IDs as numbers drops the leading zero and breaks fixed-width joins.
- **What to do:** Read school and district identifiers as fixed-width text strings, and distinguish 12-character NCESSCH from the shorter school_id field.
- **Source:** https://nces.ed.gov/ccd/ (probe, retrieved 2026-12-05)

### School-year labels do not pin provisional file revisions (`nces-ccd-02`)
- **What happens:** Provisional CCD releases advance through naming versions such as 1a, 1b, and later revisions under the same school-year label, so citing only a school year does not identify the exact bytes used.
- **What to do:** Record the exact filename, revision version, and file hash alongside the school year whenever pulling CCD files.
- **Source:** https://nces.ed.gov/ccd/quickfacts.asp (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Match the CCD product level to your question: use district membership files for district totals, the State Nonfiscal Survey for official state totals, and check agency type for state-operated schools.
- Record the exact filename, release stage (preliminary versus reviewed), provisional version (such as 1a or 1b), and file hash rather than citing only the school year.
- Filter long-form membership files to the exact grade, sex, and race dimensions required before joining or summing so recurring school and district IDs do not duplicate counts.
- Decode negative sentinel codes (-1 missing, -2 not applicable, -9 suppressed) before aggregation, and retain imputation and membership flags through every join.
- Load CCD files with a database or dataframe reader rather than Excel, and keep 12-character NCESSCH school IDs and 7-character district IDs as text strings so leading zeros are preserved.

## FAQs

**Q: Why do summed NCES CCD school enrollment counts differ from district or state totals?**
A: Some students served by a district are not assigned to any school in the CCD school universe, and some schools are operated by a state board instead of a local agency. In addition, the National Center for Education Statistics does not routinely impute missing values at the district or school level even when state totals are imputed. Use district membership files for district totals and the State Nonfiscal Survey for official state totals.

**Q: What do negative numbers like -1, -2, and -9 mean in NCES CCD files?**
A: In historical CCD documentation from the National Center for Education Statistics, -1 marks an expected value that is missing, -2 means not applicable, and -9 marks a suppressed value. Never sum these codes raw or convert them blindly to zero; decode them before aggregation, keep the reason codes alongside parsed values, and report suppression coverage separately.

**Q: Why do NCES CCD totals get cut off or joins fail when loaded into spreadsheets or numeric columns?**
A: NCES warns that raw CCD files exceed Excel's sheet row limit, which can produce incomplete totals on import. Separately, 12-character NCESSCH school IDs and 7-character district IDs contain leading zeros—such as 1,528 distinct NCESSCH values in an Urban Institute Alabama 2022 slice—so numeric parsing strips the leading zero and breaks fixed-width joins. Use a database or dataframe reader (or ElSi for subtotals) and keep all identifiers as text.
