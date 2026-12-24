# Why does a census tract have a different SVI score in the US file and the state file?

To rank places inside one state, download that state's own SVI file; to compare places in different states, use the United States file. Both have the same column names, but the ranks are against different sets of tracts. In the 2022 edition, 2,642 Texas tracts score 0.75 or higher in the US file and 1,708 do in the Texas file. Remove rows with a rank of -999 first: that value means no rank.

## Checklist

- Compare your total with the published one: US population (50 states and DC), 2018-2022 survey estimate, summed over tracts is 331,097,593 people.
- Compare your total with the published one: Zero-population tracts kept in the SVI 2022 files, US and Puerto Rico together is 520 census tracts.
- For a question about one state, use that state's file. For more than one state, use the US file. Never stack state files to make a national list.
- Drop rows where RPL_THEMES is below 0 before any average, sort or cutoff. Check each EP_ and EPL_ column too; their -999 rows differ.
- Do not subtract RPL_ or EPL_ values between editions. Compare EP_ percentages instead. Allow for margins of error and for the shared survey years: 2016-2020 and 2018-2022 overlap.
- Before joining SVI 2022 to older county data, or to any file still using Connecticut counties, count unmatched rows. Use a Census Bureau county-to-planning-region crosswalk or report Connecticut separately.
- Take county ranks from the county file. Never average RPL_ values into a larger area.

Full dataset guide: https://kickstand.fyi/datasets/cdc-svi/
