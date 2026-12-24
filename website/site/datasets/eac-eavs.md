# EAVS 2024: counting mail votes with column F1d alone misses over half of them

- **Dataset:** Election Administration and Voting Survey (EAVS) (`eac-eavs`)
- **Publisher:** U.S. Election Assistance Commission (https://www.eac.gov/research-and-data/studies-and-reports)
- **Domain:** elections
- **Cited notes:** 7 (6 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/eac-eavs/

## Direct answer

Use the Version 2 CSV from February 2026. Mail votes are split: F1d alone gives 21.9 million, while F1d plus F1g gives the published 46.8 million, because all-mail places such as California report in F1g. Add the two columns after dropping negative codes. Iowa, Mississippi and Montana reported neither, so even the published total is incomplete.

## Get the right file

On the Studies and Reports page find the 2024 EAVS section and take the Version 2 CSV, 2024_EAVS_for_Public_Release_nolabel_V2_csv.zip, plus the 2024 codebook and the February 2026 errata note. Do not take the Version 1 files, which are still listed on the same page. Do not take the Policy Survey files unless you want state rules: that is a separate state-level survey.

- **What went wrong when we tried:** Nothing failed. The older address /research-and-data/datasets-codebooks-and-surveys redirects to the Studies and Reports page. The Excel copy writes the missing-value codes as words such as "Does not apply", so a script written for the CSV will not work on it unchanged.
- **Is it the latest?** Look for a higher version number and a newer errata note on the same page. On December 24, 2026 the newest data was 2024 Version 2. The page already carried the 2026 survey form, but no 2026 results.
- **Tested edition:** 2024 general election, version 2 dataset (February 2026)
- **One row is:** One row per reporting jurisdiction: usually a county, but a city, town or village in Wisconsin and most of New England, and one row for all of Alaska. Maine has an extra statewide row for overseas and military voters. (6,461 rows in the file we opened)
- **Reading it:** Read FIPSCode as text. Most codes are 10 digits, Wisconsin's are 5 with no state prefix, Maine's extra row is "23", and two California rows (Alameda and Calaveras) lost their leading zero. One header row. In every numeric column -77, -88 and -99 mean valid skip, does not apply and data not available; blanks also occur.
- **File:** https://www.eac.gov/sites/default/files/2026-02/2024_EAVS_for_Public_Release_nolabel_V2_csv.zip (fetched 2026-12-24, sha256 4073b9f48e1791d44a78ddc543379f6c040c31ce733dfa47676330b4d7f6d6df)
- **File:** https://www.eac.gov/sites/default/files/2025-06/2024_EAVS_for_Public_Release_nolabel_V1_csv.zip (fetched 2026-12-24, sha256 7e04f8edc5a11c54b5692e714bc31f6e3609436af4c50ba1d4e5679f74486743)
- **File:** https://www.eac.gov/sites/default/files/2026-02/2024_EAVS_for_Public_Release_V2.xlsx (fetched 2026-12-24, sha256 e0e5ed4e53da207b206b07a48ea37841a7fa10d2f7ad4a5bb4ecf4d2bb3b702c)
- **File:** https://www.eac.gov/sites/default/files/2025-06/2024_EAVS_Codebook.xlsx (fetched 2026-12-24, sha256 8ad78412e20f930c750b34f5123edef40b57a56f2088c44321080247025aac24)

## Check your total

- Voters whose ballots were counted, all states and territories, November 2024: 158,211,780 voters from the file; 158,211,780 published at https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf. Match.
- Mail ballots cast and counted, excluding military and overseas ballots: 46,846,449 ballots from the file; 46,846,449 published at https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf. Match.
- Confirmation notices sent, version 2 data: 38,803,086 notices from the file; 38,803,086 published at https://www.eac.gov/sites/default/files/2026-02/Errata_Note_2024_EAVS_v2.pdf. Match.

## Questions it can answer

- How many ballots were counted in my state or county in November 2024? V2 CSV, F1a, dropping negative values, summed by State_Abbr. In Wisconsin and the New England town states, sum the town rows to reach a county.
- How many people voted by mail, early in person, and on Election Day? V2 CSV: mail is F1d + F1g, early in person is F1f, Election Day in person is F1b. The mail items are meant to exclude military and overseas ballots. Some states left one or more of these blank (Montana all of them), so name the states missing from each total.
- How many voters were removed from the rolls, and why? V2 CSV: A12a for the total, then the other A12 columns for reasons. It covers about two years, from the close of registration for the 2022 election to the close for 2024.
- How many mail or provisional ballots were rejected? V2 CSV: C9a for rejected mail ballots against C1b returned; E1d for rejected provisional ballots against E1a. Use only states with a number in both columns.

## What it cannot answer

- Who won, or how many votes did each candidate get? The survey counts voters and ballots and has no candidate results. Use instead: State certified results, or the MIT Election Data and Science Lab returns.
- How many people newly registered to vote this year? Registration items cover the roughly two years between general elections, and most transactions are updates to existing records. Use instead: Your state election office's monthly registration statistics; use A3b here for the two-year count of new valid registrations.
- How many poll workers were there in every state? Nine states and territories gave no number, including Wisconsin. One of them, Washington, told the EAC it does not use poll workers. Use instead: The state election office for the states that did not answer.

## What we did not check

- Only the 2024 edition was opened. Column numbers and wording changed in earlier editions, and no crosswalk was tested.
- The Stata, SPSS and SAS copies were not opened, and the Excel copy was checked only for its first few rows.
- Turnout rates were not recomputed, because the citizen voting-age population figures come from the Census Bureau and are not in this file.
- Whether local offices answered the questions the same way was not checked. The comment columns explain many oddities and were not reviewed in full.

## Worked scenario

- **Question:** How many people voted by mail in November 2024?
- **Easy mistake:** Use F1d alone and you get 21.9 million mail ballots; adding F1g gives the published 46.8 million, which still lacks three states.
- **What to do:** Add F1d and F1g to count mail voting, and say that Iowa, Mississippi and Montana reported neither. Column C8a, mail ballots counted, does have Iowa (220,041) and Montana (430,159).

## Top caveats

### Mail votes are split between columns F1d and F1g (`eac-eavs-02`)
- **What happens:** Use F1d alone and you get 21.9 million mail ballots; adding F1g gives the published 46.8 million, which still lacks three states.
- **What to do:** Add F1d and F1g to count mail voting, and say that Iowa, Mississippi and Montana reported neither. Column C8a, mail ballots counted, does have Iowa (220,041) and Montana (430,159).
- **Source:** https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf (publisher, retrieved 2026-12-24)

### Negative missing-value codes shrink totals (`eac-eavs-01`)
- **What happens:** Sum column D7a as it stands and you get 488,930 poll workers; drop the negative codes and you get 772,433, the published figure, which itself lacks nine states and territories.
- **What to do:** Turn every negative value into missing before any sum, average or minimum. Do not take a correct ballot total as proof that the other columns are clean.
- **Source:** https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf (publisher, retrieved 2026-12-24)

### National percentages need the same states top and bottom (`eac-eavs-03`)
- **What happens:** Divide the two national totals and 58.5% of notices went unreturned; keep only states that reported both and it is 68.9%, as in the EAC's corrected table.
- **What to do:** For a national percentage, keep only states that have a number in both columns, as the EAC does.
- **Source:** https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf (publisher, retrieved 2026-12-24)

### Version 2 corrected Maryland and Indiana (`eac-eavs-04`)
- **What happens:** The Version 1 file gives 39.7 million confirmation notices nationally; the corrected Version 2 file gives 38.8 million.
- **What to do:** Use the Version 2 file and check list-maintenance figures against the February 2026 errata note, not the 2025 report.
- **Source:** https://www.eac.gov/sites/default/files/2026-02/Errata_Note_2024_EAVS_v2.pdf (publisher, retrieved 2026-12-24)

### Wisconsin codes look like other states' counties (`eac-eavs-05`)
- **What happens:** Join on the first five characters and Powder River County, Montana has 15,181 ballots, because a Wisconsin town shares its code; it really had 1,123.
- **What to do:** Pad codes to 10 digits and take the first five as the county only outside Wisconsin. Separately check the seven Illinois and Missouri city rows: Danville, Illinois starts with Wabash County's code. For Wisconsin, use the county named after the last dash in Jurisdiction_Name, and handle places marked MULTIPLE COUNTIES by hand.
- **Source:** https://www.eac.gov/sites/default/files/2025-07/2024_EAVS_Report_508.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Voters whose ballots were counted, all states and territories, November 2024 is 158,211,780 voters.
- Compare your total with the published one: Mail ballots cast and counted, excluding military and overseas ballots is 46,846,449 ballots.
- Add F1d and F1g to count mail voting, and say that Iowa, Mississippi and Montana reported neither. Column C8a, mail ballots counted, does have Iowa (220,041) and Montana (430,159).
- Turn every negative value into missing before any sum, average or minimum. Do not take a correct ballot total as proof that the other columns are clean.
- For a national percentage, keep only states that have a number in both columns, as the EAC does.
- Use the Version 2 file and check list-maintenance figures against the February 2026 errata note, not the 2025 report.
- Pad codes to 10 digits and take the first five as the county only outside Wisconsin. Separately check the seven Illinois and Missouri city rows: Danville, Illinois starts with Wabash County's code. For Wisconsin, use the county named after the last dash in Jurisdiction_Name, and handle places marked MULTIPLE COUNTIES by hand.

## FAQs

**Q: Who won, or how many votes did each candidate get?**
A: The survey counts voters and ballots and has no candidate results. Use instead: State certified results, or the MIT Election Data and Science Lab returns.

**Q: How many people newly registered to vote this year?**
A: Registration items cover the roughly two years between general elections, and most transactions are updates to existing records. Use instead: Your state election office's monthly registration statistics; use A3b here for the two-year count of new valid registrations.

**Q: How many poll workers were there in every state?**
A: Nine states and territories gave no number, including Wisconsin. One of them, Washington, told the EAC it does not use poll workers. Use instead: The state election office for the states that did not answer.
