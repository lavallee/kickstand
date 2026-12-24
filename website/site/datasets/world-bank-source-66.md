# World Bank Logistics Performance Index (Source 66): Avoid Silent Source Mismatches and Coverage Shifts

- **Dataset:** World Bank Logistics Performance Index (LPI) (`world-bank-source-66`)
- **Publisher:** World Bank (https://lpi.worldbank.org/)
- **Domain:** Global Trade
- **Cited notes:** 12 (2 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/world-bank-source-66/

## Direct answer

When fetching the World Bank Logistics Performance Index (LPI) from the World Bank API, an unqualified indicator request can silently return the World Development Indicators version with a different row count. The World Bank documents that a source ID query parameter is required to pull an indicator from a specific database, and WBGAPI defaults to database 2. To retrieve the survey LPI series reliably, pass source=66 (or db=66 in WBGAPI) explicitly and verify the returned sourceid metadata.

## Worked scenario

- **Question:** Did global average Logistics Performance Index scores improve between 2018 and 2023?
- **Naive agent mistake:** An agent averages all non-null overall LPI scores in each edition without aligning economy codes (world-bank-source-66/overall-score-coverage-changes), comparing 160 economies in 2018 against 139 economies in 2023 and reporting the change in sample coverage as a change in average country performance.
- **Editor's Receipt check:** The Editor's Receipt records sourceid=66, verifies that collected rows match the API total across all pages, reports each edition's non-null count (160 in 2018 vs. 139 in 2023), and confirms the comparison average is restricted to common economy codes.

## Top caveats

### Unqualified API pulls silently return the wrong World Bank database (`world-bank-source-66/explicit-source`)
- **What happens:** The World Bank API requires a source ID query parameter to target a specific source, and WBGAPI defaults to database 2. An unqualified LPI request can silently return the World Development Indicators version with a different row count.
- **What to do:** Send source=66 (or db=66 in WBGAPI) explicitly on every survey LPI request and verify the returned sourceid in the response metadata, even when fetching a single series.
- **Source:** https://datahelpdesk.worldbank.org/knowledgebase/articles/898599-indicator-api-queries (publisher, retrieved 2026-12-05)

### API pagination defaults to 50 rows and truncates country panels (`world-bank-source-66/follow-api-pages`)
- **What happens:** The World Bank API defaults to 50 results per page. Treating the first page as a complete download silently drops most economies from the country panel.
- **What to do:** Follow the response page count or set a validated page size, and reconcile the total collected rows against the API response's reported total.
- **Source:** https://datahelpdesk.worldbank.org/knowledgebase/articles/898581 (publisher, retrieved 2026-12-05)

### Economy coverage dropped from 160 in 2018 to 139 in 2023 (`world-bank-source-66/overall-score-coverage-changes`)
- **What happens:** In the captured source 66 overall-score series, 2018 contains 160 non-null rows while 2023 contains 139. Comparing raw edition averages can mistake a sample-coverage shift for a change in average country performance.
- **What to do:** Filter to common economy codes when computing like-for-like averages across editions, and publish each edition's non-null coverage count.
- **Source:** https://lpi.worldbank.org/ (probe, retrieved 2026-12-05)

### Survey LPI scores exist in only seven non-annual editions (`world-bank-source-66/sparse-editions`)
- **What happens:** The captured 2007–2023 source 66 overall score series has non-null values only in 2007, 2010, 2012, 2014, 2016, 2018, and 2023. Annual charts or carried-forward values (such as wbstats gapfill) can imply survey observations in gap years.
- **What to do:** Carry only the observed survey years through trends and joins, leave gapfill off for survey-only trends, and label any interpolation or carry-forward as derived.
- **Source:** https://lpi.worldbank.org/ (probe, retrieved 2026-12-05)

### Small score gaps ignore 2023 approximate 80% confidence intervals (`world-bank-source-66/confidence-intervals`)
- **What happens:** The 2023 survey methodology uses approximate 80 percent confidence intervals for LPI scores. Comparing point scores alone can present small differences as statistically significant without accounting for sampling error.
- **What to do:** Consult the reported confidence intervals and carry uncertainty into every comparison between economies or editions.
- **Source:** https://documents1.worldbank.org/curated/en/099042123145531599/pdf/P17146804a6a570ac0a4f80895e320dda1e.pdf (publisher, retrieved 2026-12-05)

### LPI 2.0 has no single overall country ranking (`world-bank-source-66/lpi-two-no-overall-rank`)
- **What happens:** Unlike the 2007–2023 operator survey editions, LPI 2.0 supports ranking countries only on its individual indicators and has no single overall country ranking. Mislabeled LPI 2.0 ranks can falsely appear as successors to the overall LPI rank.
- **What to do:** End the survey overall-rank series at the survey editions, keep survey scores separate from LPI 2.0 tracking measures, and name the specific LPI 2.0 indicator in any new ranking.
- **Source:** https://lpi.worldbank.org/en/about (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Pass source=66 (or db=66 in WBGAPI) explicitly and verify sourceid=66 in the returned response metadata.
- Paginate past the World Bank API's 50-row default and reconcile collected rows against the reported total.
- Align on common economy codes for cross-edition averages and publish each edition's non-null coverage (160 in 2018, 139 in 2023).
- Plot only the seven observed survey editions (2007, 2010, 2012, 2014, 2016, 2018, 2023), keep wbstats gapfill off, and label any carry-forward as derived.
- Include the 2023 approximate 80 percent confidence intervals in score comparisons and keep LPI 2.0 indicator rankings separate from the historical overall LPI rank.

## FAQs

**Q: Why do World Bank LPI API queries sometimes return different row counts?**
A: The World Bank Indicator API requires a source ID query parameter to fetch an indicator from a specific database, and clients such as WBGAPI default to database 2 (World Development Indicators). Pass source=66 (or db=66 in WBGAPI) explicitly and verify sourceid in the returned metadata to ensure you pull the survey LPI series.

**Q: Can you compare 2018 and 2023 Logistics Performance Index averages directly?**
A: Not without aligning economy coverage first. In the captured source 66 overall-score series, 2018 has 160 non-null rows and 2023 has 139, so comparing raw averages can mistake a sample-coverage change for a performance shift. Compare common economy codes for like-for-like averages and publish each edition's coverage.

**Q: Does LPI 2.0 replace the overall country ranking from the 2007–2023 LPI surveys?**
A: No. The 2007–2023 LPI editions are based on responses from international logistics operators on a 1-to-5 scale where higher scores mean better performance, whereas LPI 2.0 uses tracking measures and supports ranking countries only on individual indicators with no single overall ranking. End the survey overall-rank series at the survey editions and name the LPI 2.0 indicator in any new ranking.
