# Why does the EAVS show no mail votes for California in 2024?

Use the Version 2 CSV from February 2026. Mail votes are split: F1d alone gives 21.9 million, while F1d plus F1g gives the published 46.8 million, because all-mail places such as California report in F1g. Add the two columns after dropping negative codes. Iowa, Mississippi and Montana reported neither, so even the published total is incomplete.

## Checklist

- Compare your total with the published one: Voters whose ballots were counted, all states and territories, November 2024 is 158,211,780 voters.
- Compare your total with the published one: Mail ballots cast and counted, excluding military and overseas ballots is 46,846,449 ballots.
- Add F1d and F1g to count mail voting, and say that Iowa, Mississippi and Montana reported neither. Column C8a, mail ballots counted, does have Iowa (220,041) and Montana (430,159).
- Turn every negative value into missing before any sum, average or minimum. Do not take a correct ballot total as proof that the other columns are clean.
- For a national percentage, keep only states that have a number in both columns, as the EAC does.
- Use the Version 2 file and check list-maintenance figures against the February 2026 errata note, not the 2025 report.
- Pad codes to 10 digits and take the first five as the county only outside Wisconsin. Separately check the seven Illinois and Missouri city rows: Danville, Illinois starts with Wabash County's code. For Wisconsin, use the county named after the last dash in Jurisdiction_Name, and handle places marked MULTIPLE COUNTIES by hand.

Full dataset guide: https://kickstand.fyi/datasets/eac-eavs/
