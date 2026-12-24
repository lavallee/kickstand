# Why most one-year changes in SAIPE county poverty rates are inconclusive

Use est25all.txt for counties and states and ussd25.txt for school districts. County rates come from a statistical model and carry a 90 percent interval. Between 2024 and 2025 the rate was higher in 1,207 counties, but in only 31 was the rise larger than the combined margin of error. Report a change only when it passes that test.

## Checklist

- Compare your total with the published one: People in poverty, US, 2025 (sum of 3,143 counties) is 39,264,183 people.
- Compare your total with the published one: Highest county median household income, 2025 (Loudoun County, Virginia) is 191,457 dollars.
- Turn each interval into a margin (half its width), combine the two years as the square root of the sum of squares, and report only larger changes. The Census Bureau calls this an approximate upper bound, so some real changes may be missed.
- Add up the child columns, never the total population column. Take state and national population from the Population Estimates Program.
- Use rows with county code 0 for states (state code 00 is the US) and rows with any other county code for counties.
- Drop the row with state code 72 from the spreadsheet when the total should match the 50 states and DC.
- For trends that cross 2022, show Connecticut as a state only, or start in 2022.

Full dataset guide: https://kickstand.fyi/datasets/census-saipe/
