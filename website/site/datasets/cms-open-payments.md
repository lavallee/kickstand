# CMS Open Payments: a third of the general payments total did not go to physicians

- **Dataset:** CMS Open Payments (industry payments to doctors and teaching hospitals) (`cms-open-payments`)
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://www.cms.gov/priorities/key-initiatives/open-payments)
- **Domain:** health
- **Cited notes:** 9 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/cms-open-payments/

## Direct answer

Use the general payments file and keep only rows where Covered_Recipient_Type is Covered Recipient Physician. In 2025 the whole file adds up to $3.92 billion, but physicians received $2.62 billion; the rest went to teaching hospitals and to practitioners such as nurse practitioners. Report research separately: $9.31 billion names a physician, but almost all of it was paid to institutions.

## Get the right file

Download https://download.cms.gov/openpayments/PGYR2025_P06302026_06032026.zip (1.2 GB). It holds three data files and a README: OP_DTL_GNRL (general payments such as meals, fees and royalties, 9.2 GB unpacked), OP_DTL_RSRCH (research) and OP_DTL_OWNRSHP (ownership stakes). For 'payments to doctors' start with GNRL. Do NOT treat OWNRSHP as payments. In the file name, PGYR is the year payments were made and P06302026 is the publication date. The data.gov pages for 2025 general, research and ownership data link to the same CSVs one by one.

- **What went wrong when we tried:** openpaymentsdata.cms.gov, the normal search and download site, returned 403 Access Denied to a plain tool identifier on every page tried, including its dataset list. download.cms.gov, which holds the files, was open, and data.gov listed the addresses. A guessed file name returned 404, so take the exact name from data.gov.
- **Is it the latest?** CMS publishes a new year by 30 June and refreshes it the following January. Check 'Last Modified' and the program year on https://www.cms.gov/priorities/key-initiatives/open-payments/data, and the P-date in the file name. The file opened here is the first publication of 2025; the refresh had not appeared on the pages read.
- **Tested edition:** Program year 2025, first publication of 30 June 2026
- **One row is:** General file: one row per payment, or per group of similar payments, from one company to one recipient. Rows do not equal individual payments; see Number_of_Payments_Included_in_Total_Amount. (16,131,856 rows in the file we opened)
- **Reading it:** Comma-separated, one header row, quoted fields. Read NPI, profile ID, CCN, ZIP, NDC and Record_ID as text. Dates are MM/DD/YYYY; amounts are plain dollars. Blanks mean not applicable. The general file has 16.1 million rows, and Excel stops at 1,048,576. Load only the columns you need.
- **File:** https://download.cms.gov/openpayments/PGYR2025_P06302026_06032026.zip (fetched 2026-12-24, sha256 03e143773654b26380c240f4111ed69b7834d4cbc7c6f4e29a22c76fd701f4de)

## Check your total

- Companies making payments, all three files, program year 2025: 1,833 companies from the file; 1,833 published at https://www.cms.gov/priorities/key-initiatives/open-payments/data. Match.
- Physicians with payment records, program year 2025 (general and research recipients plus owners; excludes people named only as principal investigators): 667,898 physicians from the file; 667,898 published at https://www.cms.gov/priorities/key-initiatives/open-payments/data. Match.
- General payments, program year 2025: 3,923,550,962.8 US dollars from the file; 3,920,000,000 published at https://www.cms.gov/priorities/key-initiatives/open-payments/data. Within 0.5%. CMS prints the figure rounded; the computed total rounds to it.

## Questions it can answer

- How much did companies pay a particular doctor in 2025, not counting research? OP_DTL_GNRL, filter Covered_Recipient_NPI or Covered_Recipient_Profile_ID, sum Total_Amount_of_Payment_USDollars, split by Nature_of_Payment_or_Transfer_of_Value.
- Which companies paid doctors the most, and for what? OP_DTL_GNRL, Covered_Recipient_Type = 'Covered Recipient Physician', group by Applicable_Manufacturer_or_Applicable_GPO_Making_Payment_ID and Nature_of_Payment_or_Transfer_of_Value.
- Which research payments name this doctor? OP_DTL_RSRCH, match the ID against Covered_Recipient_Profile_ID and all five Principal_Investigator_N_Profile_ID columns. Describe the result as research funding associated with the doctor, not income.
- How much was spent on payments linked to a drug? OP_DTL_GNRL, match the name, ignoring case, in all five Name_of_Drug_or_Biological_or_Device_or_Medical_Supply columns, and count each row once.

## What it cannot answer

- Did the payments change what this doctor prescribes? The file has no prescriptions, and CMS says a financial tie does not by itself show anything improper. Use instead: Join by NPI to CMS Medicare Part D Prescribers by Provider, and report an association, not a cause.
- What is this doctor's total income from industry? Only reportable payments from covered drug and device makers and group purchasing organizations are included. Some research payments can be withheld for up to four years. Use instead: No public total exists; use the doctor's own journal or employer disclosures alongside this.
- How much did companies pay registered nurses, pharmacists or patient groups? Recipients are physicians, six kinds of advanced practitioners (such as nurse practitioners and physician assistants) and teaching hospitals only. Use instead: IRS Form 990 filings for nonprofit groups; there is no national file for the others.

## What we did not check

- Only program year 2025 was opened, so differences from earlier years were not measured.
- Whether 403 responses from openpaymentsdata.cms.gov depend on the tool identifier or on the network address was not tested; no workaround was attempted.
- The separate Covered Recipient Profile Supplement file was not opened.
- CMS prints totals but not breakdowns by product, hospital or company on the pages read, so the figures in the tested notes have no published counterpart.
- Product totals rely on names as typed by companies; misspellings were not searched for.

## Worked scenario

- **Question:** How much did drug and device companies pay doctors last year?
- **Easy mistake:** Sum the general file and call it payments to doctors and you get $3.92 billion; physicians received $2.62 billion.
- **What to do:** Filter Covered_Recipient_Type before writing 'paid to doctors'. Report teaching hospitals separately, and check whether one payment drives a change between years.

## Top caveats

### The general payments total includes hospitals and other practitioners (`cms-open-payments-02`)
- **What happens:** Sum the general file and call it payments to doctors and you get $3.92 billion; physicians received $2.62 billion.
- **What to do:** Filter Covered_Recipient_Type before writing 'paid to doctors'. Report teaching hospitals separately, and check whether one payment drives a change between years.
- **Source:** https://download.cms.gov/openpayments/PGYR2025_P06302026_06032026.zip (probe, retrieved 2026-12-24)

### Research money names the doctor but is paid to institutions (`cms-open-payments-01`)
- **What happens:** Search only the recipient columns and you find $62.5 million in research payments to physicians; add the investigator columns and $9.31 billion names a physician, counting each payment once. Over 99 percent of the $9.31 billion was paid to someone else, mostly institutions.
- **What to do:** Search the recipient ID and all five Principal_Investigator_N_Profile_ID columns. Count each row once, even when it names several investigators. Call it research funding that names the doctor, never money the doctor was paid.
- **Source:** https://www.cms.gov/files/document/methodology-data-dictionary-document.pdf (publisher, retrieved 2026-12-24)

### The $14.67 billion headline includes the value of ownership stakes (`cms-open-payments-03`)
- **What happens:** Add all three files and you get $14.67 billion 'paid'; general and research payments together are $13.42 billion.
- **What to do:** For money paid, add the general and research files only. Report ownership separately as the value of interests held.
- **Source:** https://www.cms.gov/priorities/key-initiatives/open-payments/data (publisher, retrieved 2026-12-24)

### A drug can be in any of five product columns (`cms-open-payments-04`)
- **What happens:** Search only the first product column for Rybelsus and you get $1.40 million; searching all five gives $3.04 million.
- **What to do:** Match the product name, ignoring case, in all five Name_of_Drug_or_Biological_or_Device_or_Medical_Supply columns.
- **Source:** https://download.cms.gov/openpayments/PGYR2025_P06302026_06032026.zip (probe, retrieved 2026-12-24)

### Adding up drug totals counts the same payment more than once (`cms-open-payments-05`)
- **What happens:** Stack the five product columns and sum, and product-linked general payments total $3.11 billion; counting each payment once gives $2.39 billion.
- **What to do:** A drug's total can be given as 'payments that mention it'. Do not add drug totals together; for a group of drugs, count each Record_ID once.
- **Source:** https://download.cms.gov/openpayments/PGYR2025_P06302026_06032026.zip (probe, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Companies making payments, all three files, program year 2025 is 1,833 companies.
- Compare your total with the published one: Physicians with payment records, program year 2025 (general and research recipients plus owners; excludes people named only as principal investigators) is 667,898 physicians.
- Filter Covered_Recipient_Type before writing 'paid to doctors'. Report teaching hospitals separately, and check whether one payment drives a change between years.
- Search the recipient ID and all five Principal_Investigator_N_Profile_ID columns. Count each row once, even when it names several investigators. Call it research funding that names the doctor, never money the doctor was paid.
- For money paid, add the general and research files only. Report ownership separately as the value of interests held.
- Match the product name, ignoring case, in all five Name_of_Drug_or_Biological_or_Device_or_Medical_Supply columns.
- A drug's total can be given as 'payments that mention it'. Do not add drug totals together; for a group of drugs, count each Record_ID once.

## FAQs

**Q: Did the payments change what this doctor prescribes?**
A: The file has no prescriptions, and CMS says a financial tie does not by itself show anything improper. Use instead: Join by NPI to CMS Medicare Part D Prescribers by Provider, and report an association, not a cause.

**Q: What is this doctor's total income from industry?**
A: Only reportable payments from covered drug and device makers and group purchasing organizations are included. Some research payments can be withheld for up to four years. Use instead: No public total exists; use the doctor's own journal or employer disclosures alongside this.

**Q: How much did companies pay registered nurses, pharmacists or patient groups?**
A: Recipients are physicians, six kinds of advanced practitioners (such as nurse practitioners and physician assistants) and teaching hospitals only. Use instead: IRS Form 990 filings for nonprofit groups; there is no national file for the others.
