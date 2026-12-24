# Why my county's unemployment rate jumps from one month to the next

Look up your county in the BLS public API, and compare a month with the same month a year earlier. Most county figures are not seasonally adjusted. In Los Angeles County, unadjusted figures show 13,000 more unemployed people in November 2026 than in October; the adjusted figures show 1,500 fewer. October 2025 was never collected, so no October 2026 yearly change can be calculated.

## Checklist

- Compare your total with the published one: Unemployment rate, Bronx County, October 2026, not seasonally adjusted (API value against New York's release) is 6.7 percent.
- Compare your total with the published one: Unemployment rate, New York County (Manhattan), October 2026, not seasonally adjusted (API value against New York's release) is 4.5 percent.
- Compare an unadjusted month with the same month a year earlier. For a month-to-month story, use an adjusted series if one exists and say so.
- Match on month and year, not on a 12-row shift. Do not report a year-over-year change for October 2026.
- Filter Seasonally Adjusted(Y/N) = N before adding up or ranking counties.
- Take every year of a comparison from one download made on one date. Do not add a new year to an old spreadsheet.
- Add up unemployed people and labor force across the counties, then divide.

Full dataset guide: https://kickstand.fyi/datasets/bls-laus/
