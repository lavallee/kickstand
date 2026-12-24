# Why HUD Fair Market Rents aren't median asking rent—and why CBSA joins and API pulls silently break

HUD Fair Market Rents (FMRs) and Small Area FMRs (SAFMRs) estimate the 40th percentile of gross rent (shelter plus tenant-paid utilities) paid by recent movers—not median market asking rent—and local housing authorities can set voucher payment standards between 90% and 110% of FMR. On top of that, HUD splits large CBSAs into custom HUD Metro FMR Areas (HMFAs), uses town-level geographies in New England, caps SAFMRs at 150% of the parent FMR, and returns a polymorphic JSON `basicdata` field (with an `'MSA level'` summary row mixed into ZIP arrays) from its API. Join on full HUD area IDs, add utility allowances when comparing listings, filter out `'MSA level'`, and check effective-date reevaluation lists.

## Checklist

- Describe FMRs as 40th-percentile recent-mover gross rents (shelter + utilities), not median market asking rents.
- Add local utility allowances to advertised rents and check the local PHA's payment standard (90%–110% of FMR) before counting affordable listings.
- Import HUD area codes (`CBSAsub` / 10-char API entity IDs) as text, preserve HMFA splits, handle New England towns separately, and flag Connecticut's FY 2026 county-to-planning-region break.
- In API responses, always pass an explicit `year`, branch on `smallarea_status` (object vs. array), and exclude `zip_code = 'MSA level'` before aggregating ZIPs.
- Check HUD reevaluation/effective-date lists and confirm you downloaded the official 40th-percentile FMR/SAFMR schedule (not hypothetical, unadjusted, or 50th-percentile files).

Full dataset guide: https://kickstand.fyi/datasets/hud-fmr/
