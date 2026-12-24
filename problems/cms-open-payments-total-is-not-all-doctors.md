# Why is the Open Payments total higher than what doctors were paid?

Use the general payments file and keep only rows where Covered_Recipient_Type is Covered Recipient Physician. In 2025 the whole file adds up to $3.92 billion, but physicians received $2.62 billion; the rest went to teaching hospitals and to practitioners such as nurse practitioners. Report research separately: $9.31 billion names a physician, but almost all of it was paid to institutions.

## Checklist

- Compare your total with the published one: Companies making payments, all three files, program year 2025 is 1,833 companies.
- Compare your total with the published one: Physicians with payment records, program year 2025 (general and research recipients plus owners; excludes people named only as principal investigators) is 667,898 physicians.
- Filter Covered_Recipient_Type before writing 'paid to doctors'. Report teaching hospitals separately, and check whether one payment drives a change between years.
- Search the recipient ID and all five Principal_Investigator_N_Profile_ID columns. Count each row once, even when it names several investigators. Call it research funding that names the doctor, never money the doctor was paid.
- For money paid, add the general and research files only. Report ownership separately as the value of interests held.
- Match the product name, ignoring case, in all five Name_of_Drug_or_Biological_or_Device_or_Medical_Supply columns.
- A drug's total can be given as 'payments that mention it'. Do not add drug totals together; for a group of drugs, count each Record_ID once.

Full dataset guide: https://kickstand.fyi/datasets/cms-open-payments/
