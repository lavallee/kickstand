# Chicago Crimes (2001–Present): victim-level homicides, seven-day cutoffs, and geocode gaps

- **Dataset:** Chicago Crimes — 2001 to Present (`chi-ijzp-q8t2`)
- **Publisher:** City of Chicago (https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2)
- **Domain:** Crime & Policing
- **Cited notes:** 6 (1 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/chi-ijzp-q8t2/

## Direct answer

In the City of Chicago's Crimes — 2001 to Present dataset, murder records are logged by victim rather than by incident, so multiple homicide victims can share one case number. In a 2024 HOMICIDE API extract, 598 rows correspond to 569 distinct case numbers; deduplicating by case number erases 29 victim records. To report homicide victim totals accurately, count rows by their row ID, and use distinct case numbers only when your measure specifically asks for separate incidents.

## Worked scenario

- **Question:** How many homicide victims were recorded in Chicago in 2024?
- **Naive agent mistake:** An unguided agent filters the 2024 extract to HOMICIDE and deduplicates on case number to remove what it assumes are duplicate rows, reporting 569 instead of 598 and erasing 29 victims (chi-ijzp-q8t2/homicide-victim-grain).
- **Editor's Receipt check:** Editor's Receipt: Murder records in Chicago Crimes are logged by victim, not by incident (598 rows vs. 569 distinct case numbers in the 2024 HOMICIDE extract). Count by row ID for victims, and reserve distinct case numbers for incident counts.

## Top caveats

### Deduplicating by case number erases homicide victims (`chi-ijzp-q8t2/homicide-victim-grain`)
- **What happens:** Murder records are logged by victim rather than by incident, so a 2024 HOMICIDE API extract contains 598 rows across 569 distinct case numbers. Deduplicating on case number silently erases 29 victim rows in that extract.
- **What to do:** Count homicide victim records by row ID. Use distinct case numbers only when the measure specifically calls for distinct cases.
- **Source:** https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2 (probe, retrieved 2026-12-05)

### Seven-day occurrence lag mimics a crime drop (`chi-ijzp-q8t2/date-cutoff`)
- **What happens:** The latest occurrence date and latest update date differ by seven calendar days in the captured query, reflecting the portal's seven-day occurrence exclusion. Treating the update timestamp as the last covered occurrence day creates an apparent drop in recent crime.
- **What to do:** Compare periods using matched occurrence-date cutoffs rather than update timestamps, and record your retrieval timestamp alongside the data.
- **Source:** https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2 (probe, retrieved 2026-12-05)

### Missing coordinates turn geocode outages into drops (`chi-ijzp-q8t2/geocode-outage-residual`)
- **What happens:** In the captured API, latitude is blank for 489 of 663 rows on September 28, 2025 and 151 of 713 rows on September 29, 2025. When unmapped rows fall off a point map, an outage looks like a neighborhood or citywide drop in crime.
- **What to do:** Publish per-day geocode completeness alongside maps and compare mapped point totals against unfiltered incident counts.
- **Source:** https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2 (probe, retrieved 2026-12-05)

### Downloader fallbacks can mix synthetic or partial rows (`chi-ijzp-q8t2/synthetic-on-error`)
- **What happens:** Third-party tooling such as CrimeScope writes synthetic records to the normal output path after a download exception, and can save partial pages after a non-200 response if earlier pages succeeded. Downstream dashboards can mistake those synthetic or partial files for real Chicago observations.
- **What to do:** Use a fail-closed fetch for analytical work, verify requested coverage against what was returned, and require a provenance receipt alongside the saved file.
- **Source:** https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2 (code, retrieved 2026-12-05)

### Rewritten homicide case numbers break portal joins (`chi-ijzp-q8t2/case-number-rewrite`)
- **What happens:** The CBS loader appends sequence numbers to repeated homicide case numbers to make identifiers unique. Joining that rewritten identifier directly back to Chicago Police Department case numbers misses repeated-case victims.
- **What to do:** Preserve the original case number alongside any derived record identifier whenever joining external tables to the city portal.
- **Source:** https://data.cityofchicago.org/Public-Safety/Crimes-2001-to-Present/ijzp-q8t2 (code, retrieved 2026-12-05)

### Switching crime rollups from primary type to FBI code (`chi-ijzp-q8t2/fbi-code-rollups`)
- **What happens:** Open City migrated its historical crime rollups from primary_type groupings to fbi_code groupings and had to rebuild both subcategory and monthly tables. Joining outputs across such a migration can mistake a classification change for a real shift in crime.
- **What to do:** Document the exact group definition and rebuild all comparison periods using the same classification before comparing counts.
- **Source:** https://github.com/open-city/crime-in-chicago/pull/5 (issue, retrieved 2026-12-05)

## Agent & analyst checklist

- Count homicide victims by row ID, and deduplicate by case number only when reporting distinct cases.
- Align trend comparisons to matched occurrence-date cutoffs rather than the portal's update timestamp, accounting for the seven-day occurrence exclusion, and log the retrieval timestamp.
- Measure per-day latitude completeness and compare mapped point counts against unfiltered row totals before reporting neighborhood or citywide map trends.
- Fetch data fail-closed with coverage checks and a provenance receipt so partial API pages or synthetic fallback rows cannot enter analysis.
- Preserve original case numbers during joins and rebuild all comparison periods under one consistent grouping scheme (primary_type or fbi_code).

## FAQs

**Q: Why does deduplicating Chicago Crimes by case number undercount homicides?**
A: The City of Chicago records murder data by victim rather than by incident, so multiple victims can share one case number. In a 2024 HOMICIDE API extract, 598 rows map to 569 distinct case numbers; deduplicating by case number drops 29 victims. Count homicide victims by row ID, and use case number only for distinct cases.

**Q: Why do the most recent seven days of Chicago crime data look artificially low?**
A: The City of Chicago portal applies a seven-day occurrence exclusion, so the latest occurrence date trails the latest update date by seven calendar days. Treating the update timestamp as the last covered occurrence day creates an apparent drop; compare periods through matched occurrence-date cutoffs and record retrieval timestamps instead.

**Q: Why can a Chicago crime map show a sudden drop when total crime did not fall?**
A: Geocoding outages leave latitude blank on a large share of rows—for example, 489 of 663 rows on September 28, 2025 and 151 of 713 rows on September 29, 2025 in the captured API. Point maps drop unmapped rows, so publish per-day geocode completeness and check mapped totals against unfiltered counts.
