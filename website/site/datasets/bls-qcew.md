# BLS QCEW: suppressed zeros, place-of-work job counts, and shifting NAICS vintages

- **Dataset:** BLS Quarterly Census of Employment and Wages (QCEW) (`bls-qcew`)
- **Publisher:** U.S. Bureau of Labor Statistics (https://www.bls.gov/cew/)
- **Domain:** Jobs & Wages
- **Verified public items:** 37
- **Canonical URL:** https://kickstand.fyi/datasets/bls-qcew/

## Direct answer

In the U.S. Bureau of Labor Statistics Quarterly Census of Employment and Wages (QCEW), a zero-filled or blank cell often signals data suppression rather than zero employment. An N in the disclosure field denotes suppression, and BLS can also zero-fill a location quotient or change when a component is unavailable. Because published totals still include suppressed constituents, adding visible industries understates the published total. Check disclosure codes before analyzing numbers, mask N-flagged cells as missing, and use published totals or disclose partial coverage.

## Worked scenario

- **Question:** A local reporter in Ashtabula County, Ohio asks: 'How many manufacturing jobs are in our county across each subsector, and why did two local manufacturing industries show zero jobs this quarter?'
- **Naive agent mistake:** An unguided agent sums the county's visible manufacturing subsector rows and reports two subsectors as having zero jobs—falling into bls-qcew-06 by treating N-flagged suppressed cells as real zeros and bls-qcew-05 by summing visible rows instead of reading the published manufacturing total.
- **Editor's Receipt check:** Editor's Receipt flags bls-qcew-06 and bls-qcew-05: rows with disclosure code N are suppressed rather than zero, and the published manufacturing sector total already includes those suppressed subsectors—use the published sector total and label the N-flagged subsectors as suppressed.

## Top verified traps

### Disclosure code N marks suppressed cells, not zeros (`bls-qcew-06`)
- **What happens:** An N in the disclosure field denotes a suppressed cell, yet the numeric field can appear zero-filled or blank. Treating those entries as real zeros distorts local employment counts and growth rates.
- **What to do:** Check the disclosure code column before analyzing any QCEW numbers, and convert N-flagged cells to missing values instead of zeros.
- **Source:** https://blsmon1.bls.gov/cew/questions-and-answers.htm (publisher, retrieved 2026-12-05)

### Summing visible industries understates published totals (`bls-qcew-05`)
- **What happens:** Published QCEW totals still include employment from suppressed constituent industries. Adding only the visible industry rows produces a lower count than the official published total.
- **What to do:** Use the published aggregate total whenever it matches your scope, or explicitly disclose that a manual sum reflects only partial, unsuppressed coverage.
- **Source:** https://blsmon1.bls.gov/cew/questions-and-answers.htm (publisher, retrieved 2026-12-05)

### Counts cover UI-insured jobs, excluding self-employment (`bls-qcew-01`)
- **What happens:** QCEW counts unemployment-insurance-covered employment with documented exclusions. Self-employment and other excluded groups are absent from the covered totals.
- **What to do:** Name the UI-covered population explicitly when publishing counts rather than presenting QCEW figures as all workers in an area.
- **Source:** https://blsmon1.bls.gov/cew/questions-and-answers.htm (publisher, retrieved 2026-12-05)

### Counts filled workplace jobs, not employed residents (`bls-qcew-02`)
- **What happens:** QCEW counts filled jobs at the place of work rather than individual residents. A worker holding two covered jobs can contribute twice to the total.
- **What to do:** Label QCEW figures as filled jobs at workplaces, and use person-based data sources when you need counts of employed residents.
- **Source:** https://blsmon1.bls.gov/cew/questions-and-answers.htm (publisher, retrieved 2026-12-05)

### Quarterly numbers revise until next year's Q1 release (`bls-qcew-15`)
- **What happens:** BLS finalizes a year's QCEW figures with the next year's first-quarter publication. A later pull for the same quarter can return revised values.
- **What to do:** Record the snapshot retrieval date for every download and keep the original bytes on hand for replication.
- **Source:** https://blsmon1.bls.gov/cew/questions-and-answers.htm (publisher, retrieved 2026-12-05)

### Unharmonized NAICS vintages mimic real industry job shifts (`bls-qcew-impl-08`)
- **What happens:** Comparing industry series across the 2022 Q1 NAICS vintage boundary without translation mixes different industry definitions. Changes in classification can then look like real changes in jobs.
- **What to do:** Label the source NAICS vintage and harmonize earlier periods to a single NAICS basis before measuring multi-year industry growth.
- **Source:** https://www.bls.gov/cew/ (code, retrieved 2026-12-05)

## Agent & analyst checklist

- Check disclosure_code (and derived-field disclosure flags) on every row, converting N-flagged cells and unavailable zero-filled derived values to missing before aggregating.
- Use published QCEW totals instead of summing visible industry rows, or explicitly disclose that your sum excludes suppressed constituents.
- Force area FIPS and industry codes to character columns on load so numeric inference does not strip leading zeroes or break statewide lookups.
- Label employment counts as UI-covered filled jobs at place of work for the pay period including the 12th of the month—not employed residents or self-employed workers.
- Record the retrieval date and NAICS vintage, check BLS errata notices before comparing copies, and harmonize NAICS vintages before measuring growth across 2022 Q1.

## FAQs

**Q: Why do some BLS QCEW cells show zero or blank values for active industries?**
A: In QCEW, an N in the disclosure field denotes suppression, and suppressed cells can appear zero-filled or blank rather than representing zero employment. BLS can also zero-fill a location quotient or over-the-year change when a component is unavailable, so always check disclosure flags before analyzing the numbers.

**Q: Does BLS QCEW count self-employed workers or employed residents?**
A: No. QCEW counts filled jobs at the place of work covered by unemployment insurance, with documented exclusions including self-employment. Because a worker holding two covered jobs can be counted twice, use a person-based source for counts of employed residents.

**Q: Can BLS QCEW numbers change after they are first published?**
A: Yes. The U.S. Bureau of Labor Statistics finalizes a year's QCEW figures with the next year's first-quarter publication and also publishes errata notices when data files are corrected. Record the retrieval date and retain the original downloaded bytes to ensure replication.
