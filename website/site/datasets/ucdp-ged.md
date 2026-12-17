# UCDP Georeferenced Event Dataset (GED): centroid proxies, multi-day spans, and zero-best events

- **Dataset:** UCDP Georeferenced Event Dataset (GED) (`ucdp-ged`)
- **Publisher:** Uppsala Conflict Data Program (https://ucdp.uu.se/downloads/)
- **Domain:** Global Conflict
- **Verified public items:** 14
- **Canonical URL:** https://kickstand.fyi/datasets/ucdp-ged/

## Direct answer

In the Uppsala Conflict Data Program's Georeferenced Event Dataset (GED 26.1), point coordinates do not always pinpoint an exact locality. When source reporting locates an event only at the ADM2 level, UCDP assigns the ADM2 centroid, or a representative town if the centroid is unavailable, as the coordinate. Running a small-area spatial join on those points can assign district-level observations to an arbitrary locality. Before mapping or aggregating events to fine geographies, check where_prec and treat where_prec 3 coordinates as ADM2-scale observations.

## Worked scenario

- **Question:** A humanitarian relief nonprofit asks: 'How many armed conflict events occurred inside the municipal boundary of our partner town over the past three years?'
- **Naive agent mistake:** An unguided agent loads GED 26.1 point coordinates and runs a point-in-polygon spatial join against the town boundary without checking spatial precision, attributing every district-level event placed at the ADM2 centroid or representative town (ucdp-ged-adm2-proxy) to that specific municipality.
- **Editor's Receipt check:** Editor's Receipt flags ucdp-ged-adm2-proxy: rows with where_prec 3 in GED 26.1 are ADM2-scale observations placed at a district centroid or representative town, so small-area spatial joins must exclude or separately report them rather than counting them as town-level events.

## Top verified traps

### District-level events plotted at centroid proxies (`ucdp-ged-adm2-proxy`)
- **What happens:** When a source locates an event only at the ADM2 scale, GED 26.1 assigns the ADM2 centroid or a representative town if the centroid is unavailable. A small-area spatial join can then assign district-level observations to an arbitrary locality.
- **What to do:** Check spatial precision before running fine-grained spatial joins. Treat where_prec 3 coordinates as ADM2-scale observations rather than exact local points.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

### Multi-day event spans collapsed onto start dates (`ucdp-ged-date-span`)
- **What happens:** When GED 26.1 cannot reduce an event to a single day, it records a wider time span through date_start, date_end, and date_prec. Assigning a multi-day span to date_start alone can create an artificial daily spike.
- **What to do:** Keep the full interval for multi-day observations when analyzing timing. If you build a daily series, define and report an explicit allocation rule first.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

### Zero-filling years before 1989 manufactures peace (`ucdp-ged-coverage-261`)
- **What happens:** GED 26.1 covers 1989-01-01 through 2025-12-31 worldwide. Filling a longer annual panel, such as a 1946-onward frame, with zeros outside that window manufactures four decades of zero GED events.
- **What to do:** Keep any requested period outside the release's declared 1989-2025 coverage missing when completing a panel. Never fill years outside observational coverage with zero.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

### Filtering on positive best estimates drops events (`ucdp-ged-zero-best`)
- **What happens:** GED 26.1 can include a coded event whose best fatality estimate is zero when another fatality estimate is positive. Filtering rows on best > 0 can silently omit coded events.
- **What to do:** Count event rows directly when calculating event totals. Apply a positive-best filter only when that restriction is explicitly part of the analysis.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

### Inverted high, best, and low estimates (`ucdp-ged-summary-estimates`)
- **What happens:** Subtracting fatalities of separately identified incidents from clarity-2 events can leave the high estimate below the best or low estimate. Sorting those three values to force ascending order can change published totals by scenario.
- **What to do:** Retain the reported estimates as published and flag out-of-order rows for inspection. Use an explicit, documented policy for any method that requires ordered bounds.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

### Stacking GED editions double-counts shared incidents (`ucdp-ged-persistent-event-id`)
- **What happens:** UCDP documents that a shared id identifies the same incident across GED versions 1.9 through 26.1. Stacking multiple releases without reconciling shared IDs can count the same incident twice.
- **What to do:** Match GED editions on id instead of stacking files. Check IDs present in only one release and compare reported values for shared IDs.
- **Source:** https://ucdp.uu.se/downloads/ged/ged261.pdf (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Check where_prec before any small-area spatial join, and treat where_prec 3 coordinates as ADM2-scale observations rather than exact localities.
- Inspect date_start, date_end, and date_prec for multi-day spans instead of assigning every event to date_start alone.
- Keep periods outside GED 26.1 coverage (1989-01-01 through 2025-12-31) as missing when filling a panel rather than imputing zeros.
- Count event rows directly without filtering on best > 0, and retain reported low, best, and high estimates without sorting inverted clarity-2 rows.
- Match GED editions on persistent id across versions 1.9 through 26.1 rather than stacking releases, and split multi-source fields on semicolons rather than commas.

## FAQs

**Q: Can I use UCDP GED coordinates to count conflict events inside a specific town or neighborhood?**
A: Not without checking where_prec first. In GED 26.1, events located by source reporting only at the ADM2 level are placed at the ADM2 centroid or a representative town, so a small-area spatial join can assign district-level observations to an arbitrary locality.

**Q: Why do some UCDP GED events have a zero best estimate or a high estimate below best?**
A: GED 26.1 can include coded events whose best estimate is zero when another fatality estimate is positive, so filtering on best > 0 omits coded events. Separately, subtracting fatalities of separately identified incidents from clarity-2 events can leave the high estimate below the best or low estimate; retain the reported values and flag those rows rather than sorting them.

**Q: Can I treat UCDP GED's low, best, and high estimates as statistical confidence intervals?**
A: No. As documented in ucdpR's ucdp_scenarios() helper, the three reported estimates should be preserved as separate named analytical scenarios for sensitivity comparisons; calling them confidence intervals gives readers a false coverage guarantee.
