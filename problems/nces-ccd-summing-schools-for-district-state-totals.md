# Why summing NCES CCD school enrollment doesn't match district or state totals

In the National Center for Education Statistics Common Core of Data (CCD), summing school-level enrollment can diverge from district and state totals. Some students served by a district are not assigned to any school in the school universe, some schools are operated by a state board instead of a local agency, and NCES does not routinely impute missing values at the district or school level even when state totals are imputed. Use district membership files for district totals and the State Nonfiscal Survey for official state totals.

## Checklist

- Match the CCD product level to your question: use district membership files for district totals, the State Nonfiscal Survey for official state totals, and check agency type for state-operated schools.
- Record the exact filename, release stage (preliminary versus reviewed), provisional version (such as 1a or 1b), and file hash rather than citing only the school year.
- Filter long-form membership files to the exact grade, sex, and race dimensions required before joining or summing so recurring school and district IDs do not duplicate counts.
- Decode negative sentinel codes (-1 missing, -2 not applicable, -9 suppressed) before aggregation, and retain imputation and membership flags through every join.
- Load CCD files with a database or dataframe reader rather than Excel, and keep 12-character NCESSCH school IDs and 7-character district IDs as text strings so leading zeros are preserved.

Full dataset guide: https://kickstand.fyi/datasets/nces-ccd/
