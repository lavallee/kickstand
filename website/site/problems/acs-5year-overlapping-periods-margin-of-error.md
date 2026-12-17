# Why you can't compare overlapping 5-year ACS periods or rank tracts without margins of error

The U.S. Census Bureau advises against comparing overlapping 5-year American Community Survey (ACS) periods because adjacent releases share sample years, which obscures real change and invalidates standard independence tests. To measure trends over time, compare nonoverlapping five-year windows—such as 2015–2019 against 2020–2024—and check release-specific guidance for boundary, definition, or pandemic shifts. Because tract and block-group estimates often carry wide 90% margins of error, always report the margin alongside the estimate and run a significance test before treating a ranking or difference as real.

## Checklist

- Compare only nonoverlapping 5-year ACS windows (such as 2015–2019 vs. 2020–2024), never mix 1-year and 5-year period lengths, and check release-specific guidance for windows that include 2020 or a change in Census population controls.
- Retrieve estimate (E), 90% margin of error (M), and annotation (EA/MA) fields together, and run a 90% significance test (|z| > 1.645) before claiming a difference or ranking.
- Convert repeated-digit negative sentinel codes to missing values before summarizing, and never sum or average medians across tracts.
- Rebase dollar-denominated estimates (such as median household income in B19013_001E) to a common dollar year before comparing across editions.
- Check tract relationship files before joining multi-decade releases on GEOID, and review the U.S. Census Bureau's ACS errata and user-notes indexes for the release year.

Full dataset guide: https://kickstand.fyi/datasets/acs-5year/
