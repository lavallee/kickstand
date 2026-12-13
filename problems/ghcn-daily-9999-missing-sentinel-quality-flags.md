# Why averaging NOAA GHCN-Daily values without stripping -9999 and checking quality flags skews climate statistics

In NOAA NCEI's Global Historical Climatology Network (GHCN-Daily) fixed-width .dly files, -9999 marks a missing value—including padded slots after the last calendar day of shorter months—and a non-blank quality flag marks an observation that failed a NOAA quality check. Computing averages or totals directly on raw numeric values lets -9999 dominate the result and retains flagged readings. Always convert -9999 to missing, drop invalid calendar-day slots, parse quality flags alongside values, and state your flag-inclusion policy before scaling or summarizing.

## Checklist

- Convert every -9999 sentinel in .dly records to missing before scaling units or computing summaries.
- Parse the month and element before expanding day slots, and keep only valid calendar days so 31-slot padding does not create impossible dates or inflate missingness.
- Parse quality flags alongside numeric values and state your inclusion policy for observations with non-blank quality flags.
- Verify reported units on GHCND ncdc() temperature responses so values at ten times degrees Celsius are not read as whole degrees.
- Retain MFLAG when counting dry days or trace events, and record the GHCN-Daily version plus a hash of the downloaded bytes.

Full dataset guide: https://kickstand.fyi/datasets/noaa-ghcn-daily/
