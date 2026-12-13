# Why UCDP GED point coordinates can't be mapped to exact towns without checking where_prec

In the Uppsala Conflict Data Program's Georeferenced Event Dataset (GED 26.1), point coordinates do not always pinpoint an exact locality. When source reporting locates an event only at the ADM2 level, UCDP assigns the ADM2 centroid, or a representative town if the centroid is unavailable, as the coordinate. Running a small-area spatial join on those points can assign district-level observations to an arbitrary locality. Before mapping or aggregating events to fine geographies, check where_prec and treat where_prec 3 coordinates as ADM2-scale observations.

## Checklist

- Check where_prec before any small-area spatial join, and treat where_prec 3 coordinates as ADM2-scale observations rather than exact localities.
- Inspect date_start, date_end, and date_prec for multi-day spans instead of assigning every event to date_start alone.
- Keep periods outside GED 26.1 coverage (1989-01-01 through 2025-12-31) as missing when filling a panel rather than imputing zeros.
- Count event rows directly without filtering on best > 0, and retain reported low, best, and high estimates without sorting inverted clarity-2 rows.
- Match GED editions on persistent id across versions 1.9 through 26.1 rather than stacking releases, and split multi-source fields on semicolons rather than commas.

Full dataset guide: https://kickstand.fyi/datasets/ucdp-ged/
