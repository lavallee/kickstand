# Building Permits Survey: count the Units columns, not the Bldgs columns

- **Dataset:** Building Permits Survey: new housing units authorized (`census-bps`)
- **Publisher:** U.S. Census Bureau (https://www.census.gov/construction/bps/index.html)
- **Domain:** housing
- **Cited notes:** 9 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/census-bps/

## Direct answer

For a full year take the annual file, such as co2025a.txt for counties, and add its four Units columns. The first column for each structure type counts buildings: adding those gives 951,960 for 2025, while 1,431,616 homes were permitted. Use the first block of columns, which includes estimates for offices that did not report, and say so.

## Get the right file

Open the folder for your level: State, County, Place (four regional files per period) or CBSA. In each file name, "a" is the final year (co2025a.txt), "y" is year to date (co2512y.txt) and "c" is one month only (co2512c.txt). For a past year take the "a" file. Do not take the "Master Data Set" zip as current: it stopped with September 2026 data.

- **What went wrong when we tried:** Every file downloaded on the first try with a plain tool name as the user agent. Two things are changing: updates to the single compiled master file are on hold after September 2026, and from the February 24, 2027 release place data will come only as one national file (Place/Combined Regions), with 2026 months republished in that format.
- **Is it the latest?** Sort the folder by date. On December 24, 2026 the newest month was November 2026 (co2611c.txt and co2611y.txt), and the newest final year was 2025. Monthly and year-to-date numbers are preliminary until the annual file appears, normally in May.
- **Tested edition:** 2025 final annual files (released May 14, 2026)
- **One row is:** County annual file: one row per county or county equivalent with permit offices (3,029 rows in the file we opened)
- **Reading it:** Comma-separated text with no quotes. Two header rows and a blank line come before the data; names are padded with spaces. Read state and county codes as text to keep leading zeros. The date is 2025 in county and place annual files but 202599 in the state one. A county with no row may have no permit office (or be missing, like Nye County, Nevada), which is not the same as zero. The place annual files have 20,070 rows across four regions.
- **File:** https://www2.census.gov/econ/bps/County/co2025a.txt (fetched 2026-12-24, sha256 5d523b1ff172c886ee7f2bc770c82c8c5470b5aaaec5f63441a18c621c80b30e)
- **File:** https://www2.census.gov/econ/bps/State/st2025a.txt (fetched 2026-12-24, sha256 eab29258ada8389b9f469c566eb6eb074cf128aa94c471e89f818a20a4d83afb)
- **File:** https://www2.census.gov/econ/bps/County/co2512y.txt (fetched 2026-12-24, sha256 fc03cd7c27e6beb8c296dbecb979a42196bc983a528b6d1f1e201f3d20209762)
- **File:** https://www2.census.gov/econ/bps/County/co2021a.txt (fetched 2026-12-24, sha256 ce2c9aa7b7c036ddbc99d6dc398ddf71e4a0ad0fc2782db883b559ca264f14b6)
- **File:** https://www2.census.gov/econ/bps/Place/Midwest%20Region/mw2025a.txt (fetched 2026-12-24, sha256 e4d21352c78155af560517e0d7e0c92687cc5f8a5c92cb845af97e042df48681)
- **File:** https://www2.census.gov/econ/bps/Place/Northeast%20Region/ne2025a.txt (fetched 2026-12-24, sha256 69d27190a552942370ef317a67918da3eae3c8d23ec8200229296f76434f4875)
- **File:** https://www2.census.gov/econ/bps/Place/South%20Region/so2025a.txt (fetched 2026-12-24, sha256 6987bd46cbd0a984b2237f03b1afca554262c1159ea4fccbfdb3d9938fab2ab6)
- **File:** https://www2.census.gov/econ/bps/Place/West%20Region/we2025a.txt (fetched 2026-12-24, sha256 c8208d2708ad75003c7c890e201dd522816e503a5fc1150f85b272b725f9d8c5)
- **File:** https://www2.census.gov/econ/bps/County/co2501c.txt (fetched 2026-12-24, sha256 e4972625fe12f80ff53c02b8054f7c438bbafb9166f5a1919ee5568f75a7f504)
- **File:** https://www2.census.gov/econ/bps/County/co2502c.txt (fetched 2026-12-24, sha256 e22779a1fc8297cd44a2d9d2d4db01054ea86e95e5ad3d45c42fcd0f8f9f3e85)
- **File:** https://www2.census.gov/econ/bps/County/co2503c.txt (fetched 2026-12-24, sha256 06e08b43e336e3db58acbf543673b64a1bad2fcb78cbf1b3e13ce51c5bc3b4cf)
- **File:** https://www2.census.gov/econ/bps/County/co2504c.txt (fetched 2026-12-24, sha256 33aec74877443cc89f3d7fc17522e150f79170745c10c37393465b36a3f787f8)
- **File:** https://www2.census.gov/econ/bps/County/co2505c.txt (fetched 2026-12-24, sha256 6db579c0cccce66bc72b25a0055c0e06acc6b345a018a5007872675466af5476)
- **File:** https://www2.census.gov/econ/bps/County/co2506c.txt (fetched 2026-12-24, sha256 5dee024315f827434c2a553c05148b9a503b9fe24808923d87c100bf12e67a9f)
- **File:** https://www2.census.gov/econ/bps/County/co2507c.txt (fetched 2026-12-24, sha256 25891f4119e4aa7a398a5c2d6ee3e8645bbf5cd5b05278f95e272071de83497a)
- **File:** https://www2.census.gov/econ/bps/County/co2508c.txt (fetched 2026-12-24, sha256 59c4431d87b1d4dcdd92fc775139562277cb67df873442f9b4d77f17238135bd)
- **File:** https://www2.census.gov/econ/bps/County/co2509c.txt (fetched 2026-12-24, sha256 cc2e2138d397fdeffbc98e2d7eade84fee5875c395678399c04566b09c9528ce)
- **File:** https://www2.census.gov/econ/bps/County/co2510c.txt (fetched 2026-12-24, sha256 51b18178c40a261a8612546cf7bdf0f06afe2038db9da4e0f727ca287128b872)
- **File:** https://www2.census.gov/econ/bps/County/co2511c.txt (fetched 2026-12-24, sha256 ca2d2186ce51e8cd90182afb671b79af0c78ab56b5745c069c3d523c89d62427)
- **File:** https://www2.census.gov/econ/bps/County/co2512c.txt (fetched 2026-12-24, sha256 bfce2bedc80dd1a85bfdf751f94e014db8d25352f998e68ae825310e8180097f)

## Check your total

- New privately owned housing units authorized, US, 2025: 1,431,616 housing units from the file; 1,431,616 published at https://www.census.gov/construction/bps/pdf/annual_highlights.pdf. Match.
- Total value of residential permits, US, 2025: 379.05 billion dollars from the file; 378.99 published at https://www.census.gov/construction/bps/pdf/annual_highlights.pdf. Within 0.5%. The county file and the US row of the state file both add up to $379.05 billion, about $60 million (0.02%) more than the highlights page. We could not explain the gap.

## Questions it can answer

- How many new homes were permitted in my county last year, and how many were apartments? co2025a.txt: add the four Units columns in the first block; the 5+ units column is the apartment figure for larger buildings.
- Which cities are permitting the most housing? The four 2025a place files: add the Units columns by state and FIPS place code, and check Number of Months Rep.
- Is permitting up or down this year? The latest county or state "y" file against the "y" file for the same month last year.

## What it cannot answer

- How many homes were built? A permit is permission to build. Some are never used, and completion can take years. Use instead: Census New Residential Construction (starts and completions; national and regional only)
- How much did the housing stock grow? Demolitions, conversions of existing buildings and manufactured homes are not counted. Use instead: Census Population Estimates Program housing unit estimates
- How much affordable or public housing was approved? Publicly owned housing is excluded and nothing in the file marks rent or income limits. Use instead: HUD Low-Income Housing Tax Credit database or local housing agency records

## What we did not check

- Why the published value total is $0.06 billion below the files.
- Why Nye County, Nevada has no row in the county file. The methodology sentence quoted in the note is a likely reason, not a confirmed one.
- The CBSA and island area files, the combined place file and the compiled master file were not tested.
- How accurate the filled-in estimates are for offices that did not report.
- Whether 2026 year-to-date files show the same traps; only 2025 (and 2021 county codes) was measured.

## Worked scenario

- **Question:** How many new homes were permitted in my county last year?
- **Easy mistake:** Add the Bldgs columns and you get 951,960; the number of homes permitted is 1,431,616.
- **What to do:** For homes, add the four Units columns (1-unit, 2-units, 3-4 units, 5+ units) from the first block. No total column exists.

## Top caveats

### Bldgs counts buildings; Units counts homes (`census-bps-01`)
- **What happens:** Add the Bldgs columns and you get 951,960; the number of homes permitted is 1,431,616.
- **What to do:** For homes, add the four Units columns (1-unit, 2-units, 3-4 units, 5+ units) from the first block. No total column exists.
- **Source:** https://www.census.gov/construction/bps/definitions.html (publisher, retrieved 2026-12-24)

### The state file also holds US, region and division rows (`census-bps-02`)
- **What happens:** Sum the state file and you get 5,730,262 units; the US row says 1,431,616.
- **What to do:** Keep rows with a numeric state code of 56 or less for states, or take the row coded US for the nation.
- **Source:** https://www2.census.gov/econ/bps/Documentation/stateasc.pdf (publisher, retrieved 2026-12-24)

### The "rep" columns leave out offices that did not report (`census-bps-03`)
- **What happens:** Use the "rep" columns and Hudson County permitted 308 homes; the published estimate is 3,352, because Jersey City reported no months.
- **What to do:** Use the first block to match published totals. For a local story, check the place file's "Number of Months Rep" and compare the two blocks before calling a change real.
- **Source:** https://www.census.gov/construction/bps/about.html (publisher, retrieved 2026-12-24)

### Twelve monthly files do not add up to the annual total (`census-bps-04`)
- **What happens:** Add the 12 monthly county files and you get 1,416,106; the final annual file gives 1,431,616. The December year-to-date file gives 1,426,723.
- **What to do:** For a full year use the annual file (co2025a.txt). For the current year use the latest year-to-date file (ending in y). Do not add up the monthly files (ending in c).
- **Source:** https://www.census.gov/construction/bps/about.html (publisher, retrieved 2026-12-24)

### The state file gives value in thousands of dollars (`census-bps-05`)
- **What happens:** Read the US value in the state file as dollars and you get $379 million; the county file adds up to $379 billion.
- **What to do:** Multiply state-file values by 1,000 before comparing them with county or place values.
- **Source:** https://www2.census.gov/econ/bps/Documentation/stateasc.pdf (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: New privately owned housing units authorized, US, 2025 is 1,431,616 housing units.
- Compare your total with the published one: Total value of residential permits, US, 2025 is 378.99 billion dollars.
- For homes, add the four Units columns (1-unit, 2-units, 3-4 units, 5+ units) from the first block. No total column exists.
- Keep rows with a numeric state code of 56 or less for states, or take the row coded US for the nation.
- Use the first block to match published totals. For a local story, check the place file's "Number of Months Rep" and compare the two blocks before calling a change real.
- For a full year use the annual file (co2025a.txt). For the current year use the latest year-to-date file (ending in y). Do not add up the monthly files (ending in c).
- Multiply state-file values by 1,000 before comparing them with county or place values.

## FAQs

**Q: How many homes were built?**
A: A permit is permission to build. Some are never used, and completion can take years. Use instead: Census New Residential Construction (starts and completions; national and regional only)

**Q: How much did the housing stock grow?**
A: Demolitions, conversions of existing buildings and manufactured homes are not counted. Use instead: Census Population Estimates Program housing unit estimates

**Q: How much affordable or public housing was approved?**
A: Publicly owned housing is excluded and nothing in the file marks rent or income limits. Use instead: HUD Low-Income Housing Tax Credit database or local housing agency records
