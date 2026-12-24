# Why my 12-month CPI inflation rate does not match the published one

Use series CUUR0000SA0 from the BLS public API and match each month to the same month a year earlier. BLS could not collect October 2025 prices during the government shutdown, so counting back 12 rows lands on the wrong month. For September 2026 that gives 4.0% inflation; the correct figure is 3.7%. No 12-month change can be calculated for October 2026.

## Checklist

- Compare your total with the published one: CPI-W average for July to September 2026, as used by Social Security is 328.746 index, 1982-84=100.
- Compare your total with the published one: CPI-U, U.S. city average, all items, not seasonally adjusted, February 2026 is 326.785 index, 1982-84=100.
- Join each month to the same calendar month a year earlier. Do not use a 12-row shift. Report no 12-month change for October 2026.
- Request 10 years or fewer at a time, read the message field, and check that the newest month is the one you expect.
- Divide the later value by the earlier one and subtract 1. Write "percent" only for that result.
- Use CUSR0000SA0 for month-to-month changes and CUUR0000SA0 for 12-month changes, and say which one you used.
- Average CWUR0000SA0 for July, August and September, round to three decimals, and compare with the same average a year earlier.

Full dataset guide: https://kickstand.fyi/datasets/bls-cpi/
