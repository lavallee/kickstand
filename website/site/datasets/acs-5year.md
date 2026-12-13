# US Census ACS 5-Year: overlapping periods, wide margins of error, and shifting tracts

- **Dataset:** US Census American Community Survey (ACS 5-Year) (`acs-5year`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/programs-surveys/acs)
- **Domain:** Demographics & Housing
- **Verified public items:** 48
- **Canonical URL:** https://kickstand.fyi/datasets/acs-5year/

## Direct answer

The U.S. Census Bureau advises against comparing overlapping 5-year American Community Survey (ACS) periods because adjacent releases share sample years, which obscures real change and invalidates standard independence tests. To measure trends over time, compare nonoverlapping five-year windows—such as 2015–2019 against 2020–2024—and check release-specific guidance for boundary, definition, or pandemic shifts. Because tract and block-group estimates often carry wide 90% margins of error, always report the margin alongside the estimate and run a significance test before treating a ranking or difference as real.

## Worked scenario

- **Question:** Did median household income in downtown Tucson's census tracts rise from 2022 to 2023, and which tract had the biggest gain?
- **Naive agent mistake:** An unguided agent pulls the 2018–2022 and 2019–2023 ACS 5-Year releases for B19013_001E, subtracts the two nominal point estimates for each tract, and ranks the tracts by raw dollar gain—violating acs-5year-moe-period-overlap by comparing windows that share four of five sample years, while also omitting 90% margins of error (acs-5year-moe-report) and inflation rebasing (acs-5year-11).
- **Editor's Receipt check:** Editor's Receipt flag (acs-5year-moe-period-overlap): The 2018–2022 and 2019–2023 ACS 5-Year releases overlap on four sample years; switch to nonoverlapping 5-year windows (such as 2015–2019 vs. 2020–2024), rebase both editions to a common dollar year, and test tract differences against their 90% margins of error before ranking gains.

## Top verified traps

### Overlapping 5-year windows share sample years (`acs-5year-moe-period-overlap`)
- **What happens:** Adjacent ACS 5-Year releases share sample years for the same geography, which obscures real change and invalidates the independence assumption behind a standard two-estimate significance test.
- **What to do:** Compare nonoverlapping 5-year windows, such as 2015–2019 against 2020–2024, and check geography, definitions, and release-specific guidance before testing differences. If overlap is unavoidable, use a method that accounts for shared sample years and explain the comparison.
- **Source:** https://www.census.gov/newsroom/blogs/random-samplings/2022/03/period-estimates-american-community-survey.html (publisher, retrieved 2026-12-05)

### Wide margins of error invalidate neighborhood rankings (`acs-5year-moe-report`)
- **What happens:** ACS publishes margins of error at 90% confidence, and tract or block-group estimates—especially for small subgroups—often have large margins relative to the estimate itself. Reporting point estimates alone can mislead readers into treating sampling noise as an established population difference.
- **What to do:** Report every estimate alongside its 90% margin of error or confidence interval, and test differences statistically before treating a point-estimate ranking or comparison as a real population gap.
- **Source:** https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch07.pdf (publisher, retrieved 2026-12-05)

### Averaging or summing tract medians produces invalid figures (`acs-5year-moe-median`)
- **What happens:** The U.S. Census Bureau identifies medians as non-additive quantities that cannot be aggregated across geographies. A weighted average of component medians can yield the wrong middle value, and combining component median MOEs in quadrature produces no valid pooled margin of error.
- **What to do:** Use a published median for the target area whenever available. Otherwise, pool compatible underlying distributions to estimate the combined median, recomputing across replicate distributions for uncertainty or disclosing interpolation and the absence of a pooled MOE.
- **Source:** https://www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2016-01.html (publisher, retrieved 2026-12-05)

### Matching tract GEOIDs can hide boundary changes (`acs-5year-25`)
- **What happens:** A census tract can keep the same GEOID across decades even when its boundaries split or shift—for example, tract 34001001200 has positive 2010-to-2020 land area in two tracts, including the one with the same GEOID. Joining multi-decade releases solely on GEOID silently compares different physical areas.
- **What to do:** Check the Census Bureau's tract relationship file before interpreting multi-decade change, and keep in mind that land-area intersections alone do not provide population weights.
- **Source:** https://www.census.gov/programs-surveys/acs (probe, retrieved 2026-12-05)

### Nominal income comparisons ignore release-year dollar adjustments (`acs-5year-11`)
- **What happens:** Income variables such as B19013_001E (median household income) are published in each release's own inflation-adjusted dollars. Comparing nominal values across different five-year editions misstates real income change.
- **What to do:** Rebase both ACS editions to a common dollar year before comparing income or other dollar-denominated estimates over time.
- **Source:** https://api.census.gov/data/2024/acs/acs5/groups/B19013.html (publisher, retrieved 2026-12-05)

### Negative sentinel codes distort sums and averages (`acs-5year-impl-11`)
- **What happens:** Census API responses encode missing or unavailable values as repeated-digit negative sentinel codes in numeric and character columns. Treating those sentinel values as real estimates severely distorts sums, averages, and downstream summaries.
- **What to do:** Map the exact repeated-digit negative sentinel codes to missing before computing summaries, and retain estimate and MOE annotation fields (such as EA and MA) when analyzing why values are unavailable.
- **Source:** https://www.census.gov/programs-surveys/acs (code, retrieved 2026-12-05)

## Agent & analyst checklist

- Compare only nonoverlapping 5-year ACS windows (such as 2015–2019 vs. 2020–2024), never mix 1-year and 5-year period lengths, and check release-specific guidance for windows that include 2020 or a change in Census population controls.
- Retrieve estimate (E), 90% margin of error (M), and annotation (EA/MA) fields together, and run a 90% significance test (|z| > 1.645) before claiming a difference or ranking.
- Convert repeated-digit negative sentinel codes to missing values before summarizing, and never sum or average medians across tracts.
- Rebase dollar-denominated estimates (such as median household income in B19013_001E) to a common dollar year before comparing across editions.
- Check tract relationship files before joining multi-decade releases on GEOID, and review the U.S. Census Bureau's ACS errata and user-notes indexes for the release year.

## FAQs

**Q: Can I compare adjacent ACS 5-Year releases like 2018–2022 and 2019–2023?**
A: No. The U.S. Census Bureau advises against comparing overlapping 5-year ACS periods because adjacent releases share sample years, which obscures real change and invalidates the independence assumption of standard significance tests. Compare nonoverlapping windows—such as 2015–2019 and 2020–2024—and review release-specific guidance for boundary, control-vintage, or 2020 pandemic caveats.

**Q: Should I use ACS 5-Year estimates for official city or county population totals?**
A: Not when an official count or intercensal estimate is available. The U.S. Census Bureau recommends decennial census counts for population totals at census dates and the Population Estimates Program (PEP) between censuses for covered geographies, because survey estimates and official totals answer different questions.

**Q: How do I combine ACS 5-Year median income estimates across multiple census tracts?**
A: You cannot average or sum tract medians to obtain a combined area median, and combining component median MOEs in quadrature does not produce a valid pooled margin of error. Use a published median for the target area if available; otherwise, pool compatible underlying distributions to estimate the combined median and recompute across replicate distributions for uncertainty, or disclose interpolation and that a pooled MOE is unavailable.
