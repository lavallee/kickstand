# CFPB complaints: credit reporting is 83% of rows and drives every overall trend

- **Dataset:** Consumer Complaint Database (`cfpb-consumer-complaints`)
- **Publisher:** Consumer Financial Protection Bureau (https://www.consumerfinance.gov/data-research/consumer-complaints/)
- **Domain:** consumer finance
- **Cited notes:** 8 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/cfpb-consumer-complaints/

## Direct answer

Use the full complaints.csv.zip, not the filtered export, which stops at 100,000 rows. All complaints grew 11-fold from 2021 to 2025, but without credit reporting they grew 3.4-fold. Count credit reporting separately, using all three of its product labels. Complaint texts are no longer in this file; the CFPB keeps earlier ones in a separate archive in its FOIA reading room.

## Get the right file

Choose Download complaint data to get complaints.csv.zip, which has every complaint since December 2011. Do not use the filtered export for anything large: it stops at 100,000 complaints. It has no complaint texts. For those, use the CFPB's separate narratives archive in its FOIA reading room: 21 zip files covering December 2011 to August 2026.

- **What went wrong when we tried:** The download worked on the first try. The file is 382 MB zipped and 6.1 GB unzipped, with 20 million rows, so it will not open whole in Excel, which stops at 1,048,576 rows. The file is replaced about daily, so the hash recorded here will not match a later download.
- **Is it the latest?** Check the newest Date received in the file and the release notes at cfpb.github.io/api/ccdb/release-notes.html. The most recent weeks are always incomplete.
- **Tested edition:** Full CSV export published December 24, 2026
- **One row is:** One row per complaint sent to one company. One person can file several, for example one against each credit bureau. (20,078,363 rows in the file we opened)
- **Reading it:** Read everything as text, especially ZIP code and Complaint ID. UTF-8, one header row, quoted commas in product names, 15 columns. Hidden ZIP digits are X: 606XX or XXXXX.
- **File:** https://files.consumerfinance.gov/ccdb/complaints.csv.zip (fetched 2026-12-24, sha256 f319eb85117ad5cc5c9e2e9bedef399b740dce31ae5a4cbe45c4b4239e45a0ff)
- **File:** https://files.consumerfinance.gov/f/documents/CCDB_Export_8_November_2024_through_December_2024.zip (fetched 2026-12-24, sha256 24b3326a954c0edeff33318b157d12eef5a59547f6f274f9236f1ceaba988a74)

## Check your total

- Complaints received in 2025 that companies closed with an explanation or relief: 5,433,510 complaints from the file; 5,416,600 published at https://files.consumerfinance.gov/f/documents/cfpb_2025-cr-annual-report_2026-03.pdf. Within 0.5%. The file is 16,910 higher (0.3%). The report is rounded and uses data as of March 2, 2026, while this file is from December 24, 2026. Complaints still under review in March and closed later probably explain it, but that could not be confirmed.

## Questions it can answer

- How many complaints were published about a company, and what about? Filter Company (check older and predecessor names first), then count by Product and Issue. Give the date range.
- Which companies pay money back after a complaint? Share of rows where Company response to consumer is Closed with monetary relief, within one Product, leaving out In progress.
- Are complaints about mortgages, cards or bank accounts rising? Count by the year of Date received within that product, joining its old and new labels, and always apart from credit reporting. Leave out the last few weeks.

## What it cannot answer

- Which bank treats customers worst? Complaints are not a sample of customers, and large companies get more of them. Use instead: Compare within one product and divide by a size measure such as accounts or deposits, or use CFPB enforcement actions.
- What did consumers say happened? The CFPB announced on August 14, 2026 that it would stop publishing complaint texts here, and its September 2026 release notes say they have been removed. Use instead: The CFPB's own archive of previously published complaints, in its FOIA reading room (https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/). It ends in August 2026 and includes only texts people agreed to publish.
- How many complaints did the CFPB receive? Complaints sent to other regulators, judged not actionable, or returned by companies as fraudulent are not published. For 2025 the CFPB reported about 6,635,400 received; this file has 5,442,901. Use instead: The CFPB's Consumer Response Annual Report.

## What we did not check

- How many rows in this file are false or repeated filings cannot be told from the published columns.
- How many different people filed the complaints is not published.
- Company size was not joined in, so no complaint rates per customer were computed.
- Only the merger named above was traced. Other renamed or merged companies may also be split.
- Only one of the 21 archive files (November and December 2024) is measured here. The archive was not compared row by row with this file.

## Worked scenario

- **Question:** Are complaints about banks and lenders rising, apart from credit reporting?
- **Easy mistake:** All complaints grew 11-fold from 2021 to 2025; without credit reporting they grew 3.4-fold.
- **What to do:** Show credit reporting separately, and compute trends for other products without it.

## Top caveats

### Credit reporting drives the overall complaint trend (`cfpb-consumer-complaints-02`)
- **What happens:** All complaints grew 11-fold from 2021 to 2025; without credit reporting they grew 3.4-fold.
- **What to do:** Show credit reporting separately, and compute trends for other products without it.
- **Source:** https://files.consumerfinance.gov/f/documents/cfpb_2025-cr-annual-report_2026-03.pdf (publisher, retrieved 2026-12-24)

### Complaint texts moved out of the database to a CFPB archive (`cfpb-consumer-complaints-01`)
- **What happens:** Look for complaint texts in the current file and you find 0; the CFPB's archive has 154,916 for November and December 2024 alone.
- **What to do:** For complaint texts, download the CFPB's narratives archive, which has the old layout and ends in August 2026. Say that it covers only people who agreed to publish their account.
- **Source:** https://cfpb.github.io/api/ccdb/release-notes.html (publisher, retrieved 2026-12-24)

### Product labels changed in 2017 and 2023 (`cfpb-consumer-complaints-03`)
- **What happens:** Filter 2023 on the current label and you get 402,053 credit reporting complaints; all labels together give 1,046,866.
- **What to do:** Map old and new labels to one group before counting over time. For credit reporting, take every Product that starts with "Credit reporting". The 2017 to 2023 label also includes about 5,000 credit repair complaints.
- **Source:** https://www.consumerfinance.gov/data-research/consumer-complaints/ (publisher, retrieved 2026-12-24)

### Credit reporting hides how often people get money back (`cfpb-consumer-complaints-04`)
- **What happens:** Across all 2025 complaints 0.48% ended in monetary relief; without credit reporting it was 3.98%.
- **What to do:** Work out relief rates within one product, or at least without credit reporting.
- **Source:** https://files.consumerfinance.gov/ccdb/complaints.csv.zip (probe, retrieved 2026-12-24)

### Merged banks stay under their old names (`cfpb-consumer-complaints-05`)
- **What happens:** Search for Truist and you get 26,315 complaints; with SunTrust and BB&T it is 41,471.
- **What to do:** List every Company value that matches the current name, former names and merged companies, then decide which to include and say so.
- **Source:** https://www.federalreserve.gov/newsevents/pressreleases/orders20191119a.htm (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Complaints received in 2025 that companies closed with an explanation or relief is 5,416,600 complaints.
- Show credit reporting separately, and compute trends for other products without it.
- For complaint texts, download the CFPB's narratives archive, which has the old layout and ends in August 2026. Say that it covers only people who agreed to publish their account.
- Map old and new labels to one group before counting over time. For credit reporting, take every Product that starts with "Credit reporting". The 2017 to 2023 label also includes about 5,000 credit repair complaints.
- Work out relief rates within one product, or at least without credit reporting.
- List every Company value that matches the current name, former names and merged companies, then decide which to include and say so.

## FAQs

**Q: Which bank treats customers worst?**
A: Complaints are not a sample of customers, and large companies get more of them. Use instead: Compare within one product and divide by a size measure such as accounts or deposits, or use CFPB enforcement actions.

**Q: What did consumers say happened?**
A: The CFPB announced on August 14, 2026 that it would stop publishing complaint texts here, and its September 2026 release notes say they have been removed. Use instead: The CFPB's own archive of previously published complaints, in its FOIA reading room (https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/). It ends in August 2026 and includes only texts people agreed to publish.

**Q: How many complaints did the CFPB receive?**
A: Complaints sent to other regulators, judged not actionable, or returned by companies as fraudulent are not published. For 2025 the CFPB reported about 6,635,400 received; this file has 5,442,901. Use instead: The CFPB's Consumer Response Annual Report.
