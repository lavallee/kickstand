# Why the FHFA House Price Index gives different answers for the same metro area

Use hpi_master.csv and filter to the traditional, purchase-only index before anything else. The master file splits 13 large metro areas into divisions, and its only Washington row covers one division: prices there fell 4.90% in the year to 2026Q3, while the whole metro area fell 1.63%. For those 13 areas take the whole-metro figure from hpi_po_multid_metro.xlsx, and name the index you used.

## Checklist

- Compare your total with the published one: US house price change, 2025Q3 to 2026Q3, purchase-only, seasonally adjusted is 2.52 percent.
- Compare your total with the published one: States with higher prices than a year earlier, 2026Q3 is 48 states.
- For a whole-metro figure in those 13 areas take hpi_po_multid_metro.xlsx (or the _at_ or _exp_ version). Do not relabel a division as the metro area, and do not average divisions.
- Always filter `frequency` before `period`. For "Q3" use frequency = quarterly and period = 3.
- Use hpi_type = traditional, hpi_flavor = purchase-only and `index_sa` to match FHFA headlines. Purchase-only covers only 100 metro areas and divisions; elsewhere use all-transactions or expanded-data and name the index you used.
- Before comparing two series, divide each by its own value in a shared quarter. Do not subtract or chart raw levels together.
- Use `index_sa` for quarter-to-quarter or month-to-month changes. If only `index_nsa` exists, compare with the same quarter a year earlier.

Full dataset guide: https://kickstand.fyi/datasets/fhfa-hpi/
