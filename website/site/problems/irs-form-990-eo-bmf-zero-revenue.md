# Why so many charities show zero revenue in the IRS exempt organizations file

Download the four region files, eo1.csv to eo4.csv, and stack them. In the December 2026 files, 653,765 charities show zero revenue, but only 1,218 of them are required to file Form 990 or 990-EZ, the returns that column is taken from. Most of the rest are small groups that file a postcard. Treat their zero as "amount not given", and limit revenue statistics to FILING_REQ_CD 01.

## Checklist

- Compare your total with the published one: Records in the file, December 2026 posting is 1,980,059 organizations.
- Compare your total with the published one: 501(c)(3) organizations is 1,596,231 organizations.
- Treat zero as "small, amount not given" when FILING_REQ_CD is 02, and blank as "not known". For revenue statistics use FILING_REQ_CD = 01 and say that they cover only organizations required to file Form 990 or 990-EZ.
- Rank foundations by ASSET_AMT. INCOME_AMT is filled but is a gross figure that adds back the cost of assets sold: the Gates Foundation Trust shows income of $242 billion on assets of $90 billion.
- Filter SUBSECTION = 03 before writing "charities". The code is text with a leading zero.
- Decide whether a chapter counts as a separate organization. To count those that are not chapters, drop AFFILIATION = 9; the GROUP number links chapters to their parent.
- To find churches use FOUNDATION = 10, not NTEE codes starting with X. For any subject count from NTEE, report how many are blank.

Full dataset guide: https://kickstand.fyi/datasets/irs-form-990-eo-bmf/
