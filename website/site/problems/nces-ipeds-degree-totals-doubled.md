# Why IPEDS degree counts come out twice as high as the real total

Take the file for your survey from the Complete Data Files page and use the version ending in _rv, the final release. The degrees file stores the all-programs total as an ordinary row beside the detail. Sum every bachelor's row for 2022-23 and you get 4,164,318; the correct count is 1,985,762. Keep CIPCODE 99 and MAJORNUM 1.

## Checklist

- Compare your total with the published one: Fall 2023 enrollment, degree-granting institutions, 50 states and DC (provisional file) is 19,039,584 students.
- Compare your total with the published one: Fall 2023 enrollment of women, same institutions (provisional file) is 10,973,084 students.
- For degrees awarded, use CIPCODE = 99 and MAJORNUM = 1. For one subject, drop CIPCODE 99 and decide whether to include second majors.
- Before dividing money by students, use PRCH_F and IDX_F in the FLAGS file to add up enrollment for every campus the parent reports for. Match the years: 2022-23 finance goes with fall 2022 enrollment. Check hospital spending (F2E091) before calling the result a cost of education.
- For public institutions, combine F1A and F2 and filter on CONTROL = 1 from the HD file. The column names differ: F1C191 and F2E131.
- To match published college counts and totals, keep DEGGRANT = 1, PSET4FLG 1 or 3, and FIPS 56 or below. Older guides say PSET4FLG = 1 only.
- Use the fall count to compare with most published totals. Use the 12-month count for colleges with rolling starts, and name which one you used.

Full dataset guide: https://kickstand.fyi/datasets/nces-ipeds/
