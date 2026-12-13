# NOAA GHCN-Daily: -9999 missing sentinels, quality flags, and tenths-of-a-degree scaling

- **Dataset:** NOAA Global Historical Climatology Network (GHCN-Daily) (`noaa-ghcn-daily`)
- **Publisher:** NOAA NCEI (https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily)
- **Domain:** Climate & Weather
- **Verified public items:** 10
- **Canonical URL:** https://kickstand.fyi/datasets/noaa-ghcn-daily/

## Direct answer

In NOAA NCEI's Global Historical Climatology Network (GHCN-Daily) fixed-width .dly files, -9999 marks a missing value—including padded slots after the last calendar day of shorter months—and a non-blank quality flag marks an observation that failed a NOAA quality check. Computing averages or totals directly on raw numeric values lets -9999 dominate the result and retains flagged readings. Always convert -9999 to missing, drop invalid calendar-day slots, parse quality flags alongside values, and state your flag-inclusion policy before scaling or summarizing.

## Worked scenario

- **Question:** What was the average daily high temperature at the Phoenix airport weather station in February over the past five years?
- **Naive agent mistake:** An unguided agent reads the station's fixed-width .dly records and averages all numeric slots for February without converting -9999 to missing (noaa-ghcn-daily/missing-value-sentinel), letting the -9999 sentinel values—including those in padded slots past the end of February—drag the average far below reality.
- **Editor's Receipt check:** The Editor's Receipt flags that NOAA GHCN-Daily .dly records encode missing observations as -9999 and pad short months to 31 slots, requiring -9999 to be decoded as missing and invalid calendar days removed before any average is calculated.

## Top verified traps

### Missing values encoded as -9999 (`noaa-ghcn-daily/missing-value-sentinel`)
- **What happens:** In .dly station records, NOAA NCEI encodes missing observations as -9999 instead of blanks. If an analysis averages temperatures or sums precipitation without replacing -9999 first, the sentinel value dominates the summary.
- **What to do:** Convert every -9999 entry to missing before scaling values or computing any climate summaries.
- **Source:** https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt (publisher, retrieved 2026-12-05)

### Failed quality checks hidden in flag column (`noaa-ghcn-daily/quality-flag`)
- **What happens:** The .dly quality field marks observations that failed quality checks, with only a blank indicating that no check failed. Checking numeric values alone can retain observations that NOAA already flagged.
- **What to do:** Parse quality flags alongside their numeric values and state your inclusion policy before computing climate statistics.
- **Source:** https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt (publisher, retrieved 2026-12-05)

### Temperatures returned at ten times Celsius (`noaa-ghcn-daily/rnoaa-temperature-scale`)
- **What happens:** A GHCND ncdc() user confirmed that an apparent temperature anomaly came from returned values scaled at ten times degrees Celsius. Reading those raw values as degrees Celsius overstates temperatures by a factor of ten.
- **What to do:** Check the reported units on GHCND ncdc() temperature results before converting or comparing values.
- **Source:** https://github.com/ropensci/rnoaa/issues/378 (issue, retrieved 2026-12-05)

### Short months padded with impossible calendar days (`noaa-ghcn-daily/calendar-padding`)
- **What happens:** In .dly records, each monthly line has 31 day slots and sets slots after the last calendar day of the month to missing. Counting all 31 slots creates impossible dates and inflates missingness.
- **What to do:** Construct dates only for valid calendar days in each month and decode -9999 as missing.
- **Source:** https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt (publisher, retrieved 2026-12-05)

### Historical values and flags change on re-download (`noaa-ghcn-daily/reprocessed-values`)
- **What happens:** NOAA NCEI notes that both a recorded value and its quality flag can change after archive-quality sources are integrated. A new download of the same station can change historical results.
- **What to do:** Record the GHCN-Daily version and hash the exact bytes used in an analysis.
- **Source:** https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily (publisher, retrieved 2026-12-05)

### Trace rainfall and snow hidden in MFLAG (`noaa-ghcn-daily/trace-precipitation`)
- **What happens:** NOAA NCEI uses measurement flag T to mark a trace of precipitation, snowfall, or snow depth. Applying a threshold based only on numeric values can miscount trace events as no precipitation.
- **What to do:** Retain MFLAG whenever you classify dry days or count trace precipitation events.
- **Source:** https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Convert every -9999 sentinel in .dly records to missing before scaling units or computing summaries.
- Parse the month and element before expanding day slots, and keep only valid calendar days so 31-slot padding does not create impossible dates or inflate missingness.
- Parse quality flags alongside numeric values and state your inclusion policy for observations with non-blank quality flags.
- Verify reported units on GHCND ncdc() temperature responses so values at ten times degrees Celsius are not read as whole degrees.
- Retain MFLAG when counting dry days or trace events, and record the GHCN-Daily version plus a hash of the downloaded bytes.

## FAQs

**Q: Why are my NOAA GHCN-Daily averages showing huge negative numbers?**
A: In GHCN-Daily .dly records, NOAA NCEI uses -9999 to signify a missing value, including padded slots after the last calendar day of shorter months. Convert -9999 to missing and construct dates only for valid calendar days before scaling values or computing summaries.

**Q: How do I tell if a GHCN-Daily reading failed NOAA quality checks?**
A: Inspect the quality flag paired with each daily value in the .dly file. A blank quality flag indicates that no quality check failed, while a non-blank flag marks an observation flagged by NOAA; parse quality flags with their values and state your inclusion policy before computing statistics.

**Q: Why did my historical GHCN-Daily results change after a fresh download?**
A: NOAA NCEI documents that both a value and its quality flag can change after archive-quality sources are integrated, and version 3.30 also gave source W precedence over source D for stations with both sources. Record the GHCN-Daily version, compare source flags when auditing changes around version 3.30, and hash the bytes used in your analysis.
