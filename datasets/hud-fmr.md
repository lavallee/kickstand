# HUD Fair Market Rents: 40th-percentile gross rent, split HMFAs, SAFMR caps, and API quirks

- **Dataset:** HUD Fair Market Rents (FMR & Small Area FMR) (`hud-fmr`)
- **Publisher:** U.S. Department of Housing and Urban Development (https://www.huduser.gov/portal/datasets/fmr.html)
- **Domain:** Housing & Real Estate
- **Verified public items:** 14
- **Canonical URL:** https://kickstand.fyi/datasets/hud-fmr/

## Direct answer

HUD Fair Market Rents (FMRs) and Small Area FMRs (SAFMRs) estimate the 40th percentile of gross rent (shelter plus tenant-paid utilities) paid by recent movers—not median market asking rent—and local housing authorities can set voucher payment standards between 90% and 110% of FMR. On top of that, HUD splits large CBSAs into custom HUD Metro FMR Areas (HMFAs), uses town-level geographies in New England, caps SAFMRs at 150% of the parent FMR, and returns a polymorphic JSON `basicdata` field (with an `'MSA level'` summary row mixed into ZIP arrays) from its API. Join on full HUD area IDs, add utility allowances when comparing listings, filter out `'MSA level'`, and check effective-date reevaluation lists.

## Worked scenario

- **Question:** A housing advocate asks: 'What share of two-bedroom apartments advertised in our metro ZIP codes are affordable under HUD's Small Area Fair Market Rent?'
- **Naive agent mistake:** An unguided agent pulls the HUD FMR API without a `year` parameter, includes the `'MSA level'` summary row in the ZIP average, compares advertised shelter rents directly to gross SAFMRs without utility allowances, and ignores that the local housing authority sets payment standards at 110% of SAFMR.
- **Editor's Receipt check:** The show-your-work check flags hud-fmr-02, hud-fmr-09, hud-fmr-10, and hud-fmr-11: pin `year`, exclude `zip_code = 'MSA level'`, add utility allowances to asking rents, verify whether the metro uses SAFMRs, and apply the local PHA payment standard.

## Top verified traps

### FMRs are 40th-percentile recent-mover gross rents, not median asking rent (`hud-fmr-01`)
- **What happens:** FMRs estimate the 40th percentile of gross rent paid by households that moved within 15 months in standard-quality units—a different statistic from median market rent or advertised listings.
- **What to do:** Label FMRs explicitly as 40th-percentile recent-mover gross-rent estimates and do not equate them with median market rent.
- **Source:** https://www.huduser.gov/portal/ongoing/Fair-Market-Rents.html (publisher, retrieved 2026-12-17)

### FMRs include utilities and PHAs can set standards at 90%–110% of FMR (`hud-fmr-02`)
- **What happens:** Comparing advertised apartment rents (which exclude utilities) directly to published FMRs overstates how many listings voucher holders can afford.
- **What to do:** Add local utility allowances to shelter rents and look up the housing authority's actual payment standard (90%–110% of FMR) before counting affordable listings.
- **Source:** https://www.huduser.gov/portal/datasets/fmr/fmr2027/FY27-Public-FMR-Methodology.pdf (publisher, retrieved 2026-12-17)

### HUD splits large CBSAs into custom HUD Metro FMR Areas (HMFAs) (`hud-fmr-03`)
- **What happens:** Joining FMR tables on bare 5-digit Census CBSA codes drops split HMFAs or assigns the wrong rent schedule to outlying counties (and New England uses sub-county towns).
- **What to do:** Import HUD's full 16-character `CBSAsub` or 10-character API entity ID as text and handle New England at the town level.
- **Source:** https://www.huduser.gov/portal/datasets/fmr/fmr2027/FY27-Public-FMR-Methodology.pdf (publisher, retrieved 2026-12-17)

### The FMR API switches `basicdata` from object to array and mixes in `'MSA level'` (`hud-fmr-09`)
- **What happens:** For county/metro queries, `basicdata` is a JSON object; for SAFMR metros, it becomes an array of ZIP objects that includes a summary row with `zip_code = 'MSA level'`.
- **What to do:** Branch on `smallarea_status`, filter out `zip_code = 'MSA level'` before averaging ZIPs, and always pass an explicit `year` parameter.
- **Source:** https://www.huduser.gov/portal/dataset/fmr-api.html (publisher, retrieved 2026-12-17)

### SAFMRs are administratively capped at 150% and floored at 90% YoY (`hud-fmr-12`)
- **What happens:** HUD caps SAFMRs at 150% of the parent metro FMR, limits annual drops to 10%, and falls back to neighboring ZCTAs or county ratios when local ACS samples are small.
- **What to do:** Flag ZIP codes sitting at the 150% cap, state floor, or 10% annual decline—and check fallback flags—before treating SAFMRs as uncensored market rents.
- **Source:** https://www.huduser.gov/portal/datasets/fmr/fmr2027/FY27-Public-SAFMR-Methodology.pdf (publisher, retrieved 2026-12-17)

### Reevaluations and mid-year revisions override October 1 effective dates (`hud-fmr-08`)
- **What happens:** Some areas remain on prior-year FMRs during reevaluation, HUD issues mid-year revised files, and the FMR page also hosts hypothetical and unadjusted look-alike tables.
- **What to do:** Check HUD's effective-date and reevaluation tables for your study date, keep one version per area-year, and exclude hypothetical or unadjusted-rent files.
- **Source:** https://www.huduser.gov/portal/datasets/fmr.html (publisher, retrieved 2026-12-17)

## Agent & analyst checklist

- Describe FMRs as 40th-percentile recent-mover gross rents (shelter + utilities), not median market asking rents.
- Add local utility allowances to advertised rents and check the local PHA's payment standard (90%–110% of FMR) before counting affordable listings.
- Import HUD area codes (`CBSAsub` / 10-char API entity IDs) as text, preserve HMFA splits, handle New England towns separately, and flag Connecticut's FY 2026 county-to-planning-region break.
- In API responses, always pass an explicit `year`, branch on `smallarea_status` (object vs. array), and exclude `zip_code = 'MSA level'` before aggregating ZIPs.
- Check HUD reevaluation/effective-date lists and confirm you downloaded the official 40th-percentile FMR/SAFMR schedule (not hypothetical, unadjusted, or 50th-percentile files).

## FAQs

**Q: Are HUD Fair Market Rents the same as median market rent?**
A: No. Standard FMRs estimate the 40th percentile of gross rent (including tenant-paid utilities) paid by recent movers in standard-quality units, not median asking rent.

**Q: Do Small Area FMRs (ZIP-level FMRs) apply nationwide?**
A: No. HUD publishes SAFMR tables broadly, but mandatory SAFMR use applies only in HUD-designated metro areas (other housing authorities may opt in). Check whether an area uses SAFMRs before applying ZIP-level ceilings.

**Q: Why do consecutive FMR fiscal years lag rapid local rent spikes?**
A: FMRs start from 5-year ACS 2-bedroom gross-rent estimates ending three years before the fiscal year (e.g., FY 2027 uses 2020–2024 ACS) trended forward, so consecutive years share four overlapping ACS base years.
