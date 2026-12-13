# Why deduplicating Chicago Crimes by case number undercounts homicides

In the City of Chicago's Crimes — 2001 to Present dataset, murder records are logged by victim rather than by incident, so multiple homicide victims can share one case number. In a 2024 HOMICIDE API extract, 598 rows correspond to 569 distinct case numbers; deduplicating by case number erases 29 victim records. To report homicide victim totals accurately, count rows by their row ID, and use distinct case numbers only when your measure specifically asks for separate incidents.

## Checklist

- Count homicide victims by row ID, and deduplicate by case number only when reporting distinct cases.
- Align trend comparisons to matched occurrence-date cutoffs rather than the portal's update timestamp, accounting for the seven-day occurrence exclusion, and log the retrieval timestamp.
- Measure per-day latitude completeness and compare mapped point counts against unfiltered row totals before reporting neighborhood or citywide map trends.
- Fetch data fail-closed with coverage checks and a provenance receipt so partial API pages or synthetic fallback rows cannot enter analysis.
- Preserve original case numbers during joins and rebuild all comparison periods under one consistent grouping scheme (primary_type or fbi_code).

Full dataset guide: https://kickstand.fyi/datasets/chi-ijzp-q8t2/
