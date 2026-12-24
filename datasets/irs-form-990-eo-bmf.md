# IRS exempt organizations list: zero revenue rarely means no revenue

- **Dataset:** IRS Exempt Organizations Business Master File extract (EO BMF) (`irs-form-990-eo-bmf`)
- **Publisher:** Internal Revenue Service (https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf)
- **Domain:** nonprofits
- **Cited notes:** 9 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/irs-form-990-eo-bmf/

## Direct answer

Download the four region files, eo1.csv to eo4.csv, and stack them. In the December 2026 files, 653,765 charities show zero revenue, but only 1,218 of them are required to file Form 990 or 990-EZ, the returns that column is taken from. Most of the rest are small groups that file a postcard. Treat their zero as "amount not given", and limit revenue statistics to FILING_REQ_CD 01.

## Get the right file

Download the four region files, eo1.csv to eo4.csv, and stack them; together they are the whole list. Or take one state file such as eo_ny.csv. Do not stack region and state files together: they hold the same organizations. This is the list of organizations, not the Form 990 returns, which are a separate download.

- **What went wrong when we tried:** Nothing was blocked; all four region files downloaded with a plain tool name. The server sent no file size for the state files, so we could not compare state and region files without downloading all of them.
- **Is it the latest?** The page prints "Updated data posting date". The file is replaced each month and old versions are not listed there, so keep your own copy.
- **Tested edition:** Posted December 8, 2026
- **One row is:** One row per tax-exempt organization (EIN). No EIN repeats across the four region files. (1,990,059 rows in the file we opened)
- **Reading it:** Read every column as text. EIN, ZIP, GROUP, SUBSECTION, FOUNDATION and FILING_REQ_CD have leading zeros. One header row per file. TAX_PERIOD and RULING are YYYYMM. Blank money means no amount on file; zero has a different meaning (see notes).
- **File:** https://www.irs.gov/pub/irs-soi/eo1.csv (fetched 2026-12-24, sha256 940690f5a66f4620e835ba71be0f4fc2c56ad19f549d6b4e22c1767cfe526162)
- **File:** https://www.irs.gov/pub/irs-soi/eo2.csv (fetched 2026-12-24, sha256 d97e07b3c8ffb152b21a0e496a84865b4751c4e82c26b3fb80394b13a087d62e)
- **File:** https://www.irs.gov/pub/irs-soi/eo3.csv (fetched 2026-12-24, sha256 04968a21fd88623ced3150fd3c438c36beb8b5b3d35b5936c2404bd22395df15)
- **File:** https://www.irs.gov/pub/irs-soi/eo4.csv (fetched 2026-12-24, sha256 3da1655ccc347cdaa8b81b773a474d7588aeec573df680f9d7409a2bfcdfa007)

## Check your total

- Records in the file, December 2026 posting: 1,990,059 organizations from the file; 1,980,059 published at https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf. Does not match. The four region files hold exactly 10,000 more records than the page states, and no EIN repeats. We could not explain the difference.
- 501(c)(3) organizations: 1,664,429 organizations from the file; 1,596,231 published at https://www.irs.gov/pub/irs-pdf/p55b.pdf. Does not match. The published figure is for fiscal year 2025 (ended September 30, 2025). The file was posted more than 14 months later and is 4.3% higher. We did not test the cause.
- 501(c)(4) social welfare organizations: 68,571 organizations from the file; 69,617 published at https://www.irs.gov/pub/irs-pdf/p55b.pdf. Does not match. 1.5% lower than the fiscal year 2025 count. The dates differ by more than 14 months; we did not test the cause.

## Questions it can answer

- How many 501(c)(3) organizations are there in my state? Filter SUBSECTION = 03 and STATE. Say it counts organizations by filing address, and that it includes local chapters under a group ruling (AFFILIATION = 9).
- Is this organization on the IRS list of exempt organizations, and as what type? Look up the nine-digit EIN as text; read SUBSECTION, FOUNDATION and DEDUCTIBILITY.
- Which are the largest private foundations? PF_FILING_REQ_CD = 1, sort by ASSET_AMT. Do not use REVENUE_AMT, which is blank for almost all of them.

## What it cannot answer

- How much did a charity spend, or pay its executives? The file has only assets, income and revenue from the latest return. Use instead: IRS Form 990 series XML files, on the Tax Exempt Organization Search bulk data page
- Which nonprofits lost their exemption? Revoked organizations are removed from the file. Use instead: IRS automatic revocation of exemption list, same bulk data page
- How many churches are there? Churches do not have to apply, and those that have not are absent. Use instead: U.S. Religion Census, which counts congregations by county for the religious groups that take part

## What we did not check

- State files were not downloaded, so we did not check that they add up to the region files.
- FILING_REQ_CD says which return an organization must file, not which one it actually filed.
- A few SUBSECTION codes in the file (00, 82, 91) are not in the information sheet's code table.
- We did not check any amounts against the Form 990 returns themselves.

## Worked scenario

- **Question:** How many charities had no revenue?
- **Easy mistake:** Count REVENUE_AMT = 0 and you get 653,765 charities; only 1,218 of them are required to file Form 990 or 990-EZ, the returns this column is taken from.
- **What to do:** Treat zero as "small, amount not given" when FILING_REQ_CD is 02, and blank as "not known". For revenue statistics use FILING_REQ_CD = 01 and say that they cover only organizations required to file Form 990 or 990-EZ.

## Top caveats

### Zero revenue usually means a small postcard filer (`irs-form-990-eo-bmf-01`)
- **What happens:** Count REVENUE_AMT = 0 and you get 653,765 charities; only 1,218 of them are required to file Form 990 or 990-EZ, the returns this column is taken from.
- **What to do:** Treat zero as "small, amount not given" when FILING_REQ_CD is 02, and blank as "not known". For revenue statistics use FILING_REQ_CD = 01 and say that they cover only organizations required to file Form 990 or 990-EZ.
- **Source:** https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf (publisher, retrieved 2026-12-24)

### Private foundations have no revenue figure (`irs-form-990-eo-bmf-02`)
- **What happens:** Keep rows with a revenue amount and 425 private foundations remain, about half of them showing zero; 120,978 have an asset amount on file.
- **What to do:** Rank foundations by ASSET_AMT. INCOME_AMT is filled but is a gross figure that adds back the cost of assets sold: the Gates Foundation Trust shows income of $242 billion on assets of $90 billion.
- **Source:** https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf (publisher, retrieved 2026-12-24)

### The list is not only charities (`irs-form-990-eo-bmf-03`)
- **What happens:** Count all rows as charities and you get 1,990,059; 501(c)(3) organizations number 1,664,429.
- **What to do:** Filter SUBSECTION = 03 before writing "charities". The code is text with a leading zero.
- **Source:** https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf (publisher, retrieved 2026-12-24)

### Local chapters have their own rows (`irs-form-990-eo-bmf-04`)
- **What happens:** Count every 501(c)(3) row and you get 1,664,429; leaving out subordinates of group rulings gives 1,426,945.
- **What to do:** Decide whether a chapter counts as a separate organization. To count those that are not chapters, drop AFFILIATION = 9; the GROUP number links chapters to their parent.
- **Source:** https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf (publisher, retrieved 2026-12-24)

### Topic codes miss more than half of churches (`irs-form-990-eo-bmf-05`)
- **What happens:** Of the 294,188 organizations with FOUNDATION = 10 (church), a search for NTEE codes starting with X finds only 128,937.
- **What to do:** To find churches use FOUNDATION = 10, not NTEE codes starting with X. For any subject count from NTEE, report how many are blank.
- **Source:** https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Records in the file, December 2026 posting is 1,980,059 organizations.
- Compare your total with the published one: 501(c)(3) organizations is 1,596,231 organizations.
- Treat zero as "small, amount not given" when FILING_REQ_CD is 02, and blank as "not known". For revenue statistics use FILING_REQ_CD = 01 and say that they cover only organizations required to file Form 990 or 990-EZ.
- Rank foundations by ASSET_AMT. INCOME_AMT is filled but is a gross figure that adds back the cost of assets sold: the Gates Foundation Trust shows income of $242 billion on assets of $90 billion.
- Filter SUBSECTION = 03 before writing "charities". The code is text with a leading zero.
- Decide whether a chapter counts as a separate organization. To count those that are not chapters, drop AFFILIATION = 9; the GROUP number links chapters to their parent.
- To find churches use FOUNDATION = 10, not NTEE codes starting with X. For any subject count from NTEE, report how many are blank.

## FAQs

**Q: How much did a charity spend, or pay its executives?**
A: The file has only assets, income and revenue from the latest return. Use instead: IRS Form 990 series XML files, on the Tax Exempt Organization Search bulk data page

**Q: Which nonprofits lost their exemption?**
A: Revoked organizations are removed from the file. Use instead: IRS automatic revocation of exemption list, same bulk data page

**Q: How many churches are there?**
A: Churches do not have to apply, and those that have not are absent. Use instead: U.S. Religion Census, which counts congregations by county for the religious groups that take part
