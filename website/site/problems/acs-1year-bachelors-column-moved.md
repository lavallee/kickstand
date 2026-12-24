# Why the number of college graduates seems to collapse in 2025 ACS data

Take the single file for your table from the 2025 1YRData folder, and look up columns in the 2025 table shells. Table B15003 lost two columns in 2025. B15003_E022 meant bachelor's degree in 2024 but means professional school degree in 2025, so old code reports 5,838,427 people age 25 and over instead of 53,224,312. For a bachelor's degree or higher in 2025, add E020 through E023.

## Checklist

- Compare your total with the published one: US median household income, 2025 is 84,780 2025 dollars.
- Compare your total with the published one: US adults 25 and over with a bachelor's degree or higher, 2025 is 37.4 percent.
- Look up column numbers in the 2025 table shells file. For a bachelor's degree or higher in 2025, add E020 through E023.
- Use the published state or national row for totals. Use 5-year estimates or SAIPE when every county matters.
- Test coverage by looking for the GEO_ID in the file, not by filtering a population list at 65,000. For trends, keep only areas present in every year.
- Compare 1-year with 1-year. If the area is too small for that, compare two 5-year periods that do not overlap.
- Test each change against the combined margin, the square root of the sum of the two squared margins. Do not reuse 2024 margins.

Full dataset guide: https://kickstand.fyi/datasets/acs-1year/
