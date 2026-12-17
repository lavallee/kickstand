# Why zeros in BLS QCEW often mean suppressed data—and why industry rows don't add up

In the U.S. Bureau of Labor Statistics Quarterly Census of Employment and Wages (QCEW), a zero-filled or blank cell often signals data suppression rather than zero employment. An N in the disclosure field denotes suppression, and BLS can also zero-fill a location quotient or change when a component is unavailable. Because published totals still include suppressed constituents, adding visible industries understates the published total. Check disclosure codes before analyzing numbers, mask N-flagged cells as missing, and use published totals or disclose partial coverage.

## Checklist

- Check disclosure_code (and derived-field disclosure flags) on every row, converting N-flagged cells and unavailable zero-filled derived values to missing before aggregating.
- Use published QCEW totals instead of summing visible industry rows, or explicitly disclose that your sum excludes suppressed constituents.
- Force area FIPS and industry codes to character columns on load so numeric inference does not strip leading zeroes or break statewide lookups.
- Label employment counts as UI-covered filled jobs at place of work for the pay period including the 12th of the month—not employed residents or self-employed workers.
- Record the retrieval date and NAICS vintage, check BLS errata notices before comparing copies, and harmonize NAICS vintages before measuring growth across 2022 Q1.

Full dataset guide: https://kickstand.fyi/datasets/bls-qcew/
