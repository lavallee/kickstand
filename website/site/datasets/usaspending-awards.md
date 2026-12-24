# USAspending, Small Business Administration only, FY2025: loans show as $0

- **Dataset:** USAspending award data archive: Small Business Administration only, fiscal year 2025 (`usaspending-awards`)
- **Publisher:** U.S. Department of the Treasury, Bureau of the Fiscal Service (https://www.usaspending.gov/download_center/award_data_archive)
- **Domain:** government spending
- **Cited notes:** 7 (7 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/usaspending-awards/

## Direct answer

This page covers one agency, the Small Business Administration, for fiscal year 2025, not the whole government. Use its Full assistance file from the Award Data Archive, plus the separate contracts file. The obligation column adds up to $0 for its 7(a) loans, while the loans approved had a face value of $37.3 billion. Sum face_value_of_loan on new-award rows (action_type_code A1), and call the result loans approved, not government spending.

## Get the right file

In the Award Data Archive choose the agency, the award type and the fiscal year, then take the file with Full in its name. Contracts and assistance (grants, loans, direct payments) are separate files, and you need both for an agency total. Do not take the Delta file, which is not a single year's data. A fiscal year runs from October 1 of the year before to September 30.

- **What went wrong when we tried:** The archive page is built by JavaScript, so a plain download of it returns an empty shell, and the storage folder itself returns 403. What worked was asking the public API for the file list: POST {"agency":66,"fiscal_year":2025,"type":"assistance"} to https://api.usaspending.gov/api/v2/bulk_download/list_monthly_files/ and downloading the address it returns. No key is needed. The agency number there is the API's own id (66), not the agency code (073).
- **Is it the latest?** The date in the file name is the build date, so ask the API again for the current name rather than reusing an old link. On December 24, 2026 the newest files for this agency were dated December 6, 2026, and the CSV files inside them December 10.
- **Tested edition:** Small Business Administration (agency 073), fiscal year 2025, Full archive files dated December 6, 2026: assistance (main file) and contracts
- **One row is:** One row per transaction: the first action on an award, or one later change to it. The row count is for the assistance file; the contracts file has 973 rows. (285,540 rows in the file we opened)
- **Reading it:** Read codes, ZIPs and award ids as text. One header row, UTF-8. Roll up to awards with assistance_award_unique_key or contract_award_unique_key. For loans, dollars are in face_value_of_loan and original_loan_subsidy_cost, and federal_action_obligation adds up to zero.
- **File:** https://files.usaspending.gov/award_data_archive/FY2025_073_Assistance_Full_20261206.zip (fetched 2026-12-24, sha256 974d6f56dc382334cd41ef14fe73e71dc59bd95060f23dc6202f4370f1744171)
- **File:** https://files.usaspending.gov/award_data_archive/FY2025_073_Contracts_Full_20261206.zip (fetched 2026-12-24, sha256 a55f0b7ad0fddcb100d20d804fbbf3726b61635188ca58430a4638d4e3502d3e)
- **File:** https://api.usaspending.gov/api/v2/bulk_download/list_monthly_files/ (fetched 2026-12-24, sha256 0bf07ddc9fa4cbf510cd294eaa1a65f226bf10b47243935812daeb16b4915608)

## Check your total

- SBA 7(a) loans approved, fiscal year 2025: 78,078 loans from the file; 78,078 published at https://data.sba.gov/sites/default/files/distribution/SBA-OCA-CKAN-002/monthlyyearlyactivity-7a-504-202510-1991-to-present.xlsx. Match.
- SBA 7(a) dollars approved, fiscal year 2025: 37,287,816,200.0 dollars from the file; 37,287,816,200 published at https://data.sba.gov/sites/default/files/distribution/SBA-OCA-CKAN-002/monthlyyearlyactivity-7a-504-202510-1991-to-present.xlsx. Match.
- SBA 504 dollars approved, fiscal year 2025: 7,804,172,000.0 dollars from the file; 7,804,172,000 published at https://data.sba.gov/sites/default/files/distribution/SBA-OCA-CKAN-002/monthlyyearlyactivity-7a-504-202510-1991-to-present.xlsx. Match.

## Questions it can answer

- How much did the Small Business Administration (SBA) commit in grants and contracts in fiscal 2025? Sum federal_action_obligation over all rows, negatives included, in SBA's assistance and contracts files. Show pandemic clawbacks separately (cfda_number 59.072, 59.075 and 59.078). Loans are not in this total: report their cost from original_loan_subsidy_cost. This is one agency, not the whole government.
- How many SBA 7(a) or 504 loans were approved, and for how much? Assistance file: action_type_code = A1 and cfda_number 59.012 plus 59.054 for 7(a), or 59.041 for 504. Count rows and sum face_value_of_loan.
- What does the government expect SBA's loans to cost? SBA assistance file: sum original_loan_subsidy_cost for the program you want. It is an estimate, excludes administrative costs, and can be negative, as it is for 7(a) and 504 this year.
- Which SBA contractors do work in my state? SBA contracts file: filter primary_place_of_performance_state_code, not recipient_state_code. Other agencies' contracts are in their own files.

## What it cannot answer

- Which subcontractors or local groups got the money in the end? The archive holds prime awards only. Neither file tested has a sub-award column. Use instead: The sub-award option in USAspending's Custom Award Data download.
- How much was actually paid out this year? These rows record commitments. The outlay columns are lifetime totals for the whole award, repeated on each row. Use instead: USAspending account data (File C), or the Monthly Treasury Statement for agency totals.
- What did SBA, or the whole government, spend in total? These files cover one agency's awards. They leave out other agencies, salaries and other spending that is not an award. Use instead: USAspending agency profile or Custom Account Data.

## What we did not check

- Only one agency and one fiscal year were tested, so none of these amounts describe the whole government. SBA is mostly loans; an agency made up of contracts or grants will show different sizes for these mistakes. Defense contract data was not tested.
- The published check covers loans only. No outside total was found for SBA's grants or contracts for the year, so those totals are not independently confirmed.
- SBA's news release of September 30, 2025 gives rounded, slightly lower loan counts (77,600 and 6,750). It was issued before the year closed; the year-end report matches the file exactly.
- The Analyst's Guide says agencies rarely update loan records after the first report. SBA does so often in this file; other lenders were not checked.
- Sub-award files, outlays and the Delta file were not downloaded or tested.

## Worked scenario

- **Question:** How many SBA 7(a) loans were approved in fiscal 2025, and for how much?
- **Easy mistake:** Sum the obligation column for SBA's 7(a) loans and you get $0; the loans approved had a face value of $37.3 billion.
- **What to do:** For loan programs, report face value as lending and subsidy cost as cost, each under its own name. Never add face value to grant or contract dollars.

## Top caveats

### SBA loans show $0 in the obligation column (`usaspending-awards-01`)
- **What happens:** Sum the obligation column for SBA's 7(a) loans and you get $0; the loans approved had a face value of $37.3 billion.
- **What to do:** For loan programs, report face value as lending and subsidy cost as cost, each under its own name. Never add face value to grant or contract dollars.
- **Source:** https://www.usaspending.gov/data/analyst-guide-download.pdf (publisher, retrieved 2026-12-24)

### Later changes to SBA loans are separate rows (`usaspending-awards-02`)
- **What happens:** Sum face value over every SBA 7(a) row and you get $31.5 billion; new approvals (A1) come to $37.3 billion, matching SBA to the dollar.
- **What to do:** To match SBA's approval figures, keep only rows with action_type_code A1. Use all rows only when you want the net change during the year.
- **Source:** https://www.usaspending.gov/data/analyst-guide-download.pdf (publisher, retrieved 2026-12-24)

### SBA loans approved are not loans paid out (`usaspending-awards-03`)
- **What happens:** Report approvals as money lent and you say $37.3 billion; after same-year cancellations and changes, $33.2 billion of those approvals was left.
- **What to do:** Say approved, not made or received. Even the amount left after later changes is not money paid out. Changes made after September 30 are in the next year's file.
- **Source:** https://files.usaspending.gov/award_data_archive/FY2025_073_Assistance_Full_20261206.zip (probe, retrieved 2026-12-24)

### Whole-contract totals repeat on every SBA contract row (`usaspending-awards-04`)
- **What happens:** Sum total_dollars_obligated and SBA's fiscal 2025 contracts look like $3.2 billion; the year's own commitments were $110.9 million.
- **What to do:** For one year's commitments, sum federal_action_obligation. Use a total_ column only after reducing the file to one row per award.
- **Source:** https://files.usaspending.gov/award_data_archive/FY2025_073_Assistance_Full_20261206.zip (probe, retrieved 2026-12-24)

### Pandemic clawbacks push SBA's assistance total below zero (`usaspending-awards-05`)
- **What happens:** SBA's whole assistance file nets to -$237.5 million; without three closed pandemic programs it is $219.4 million.
- **What to do:** Keep the negatives in an official total, but separate the programs being closed out before describing what the agency awarded this year.
- **Source:** https://www.usaspending.gov/data/analyst-guide-download.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: SBA 7(a) loans approved, fiscal year 2025 is 78,078 loans.
- Compare your total with the published one: SBA 7(a) dollars approved, fiscal year 2025 is 37,287,816,200 dollars.
- For loan programs, report face value as lending and subsidy cost as cost, each under its own name. Never add face value to grant or contract dollars.
- To match SBA's approval figures, keep only rows with action_type_code A1. Use all rows only when you want the net change during the year.
- Say approved, not made or received. Even the amount left after later changes is not money paid out. Changes made after September 30 are in the next year's file.
- For one year's commitments, sum federal_action_obligation. Use a total_ column only after reducing the file to one row per award.
- Keep the negatives in an official total, but separate the programs being closed out before describing what the agency awarded this year.

## FAQs

**Q: Which subcontractors or local groups got the money in the end?**
A: The archive holds prime awards only. Neither file tested has a sub-award column. Use instead: The sub-award option in USAspending's Custom Award Data download.

**Q: How much was actually paid out this year?**
A: These rows record commitments. The outlay columns are lifetime totals for the whole award, repeated on each row. Use instead: USAspending account data (File C), or the Monthly Treasury Statement for agency totals.

**Q: What did SBA, or the whole government, spend in total?**
A: These files cover one agency's awards. They leave out other agencies, salaries and other spending that is not an award. Use instead: USAspending agency profile or Custom Account Data.
