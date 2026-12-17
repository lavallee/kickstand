# EPA TRI: mixed grams and pounds, zero-filled Form A blanks, and unweighted chemical totals

- **Dataset:** EPA Toxics Release Inventory (TRI) (`epa-tri`)
- **Publisher:** U.S. Environmental Protection Agency (https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-data-files-calendar-years-1987-present)
- **Domain:** Environment & Health
- **Verified public items:** 14
- **Canonical URL:** https://kickstand.fyi/datasets/epa-tri/

## Direct answer

In the U.S. EPA Toxics Release Inventory (TRI) Basic Data Files, summing raw release columns produces multiple silent errors: dioxin and dioxin-like compounds are reported in grams while other chemicals are reported in pounds; blank or 'NA' fields and abbreviated Form A Certification Statements are zero-filled rather than measured zeros; TOTAL RELEASES already combines on-site and off-site totals; and chemical mass cannot be summed across chemicals as a measure of health hazard. Filter to Form R, check UNIT OF MEASURE, keep on-site and off-site totals separate, and apply EPA RSEI toxicity weights (or analyze chemicals individually) for risk comparisons.

## Worked scenario

- **Question:** A local reporter asks: 'Which industrial plant in our county released the most toxic pollution into the air and water near residents last year?'
- **Naive agent mistake:** An unguided agent sums TOTAL RELEASES across all chemicals in the county, mixing dioxin grams with pounds, counting off-site transfers shipped out of county as local emissions, and ranking facilities by raw mass rather than toxicity.
- **Editor's Receipt check:** The show-your-work check flags epa-tri-01, epa-tri-02, and epa-tri-07: filter to Form R and on-site air/water columns, separate or convert dioxin grams using UNIT OF MEASURE, and report chemical-specific mass or RSEI hazard weights instead of an unweighted all-chemical sum.

## Top verified traps

### Raw pounds measure chemical mass, not health risk (`epa-tri-01`)
- **What happens:** Chemical toxicity varies by orders of magnitude, so summing raw pounds across chemicals treats high-mass, lower-toxicity releases as worse than small releases of potent carcinogens.
- **What to do:** Analyze individual chemicals separately or apply EPA Risk-Screening Environmental Indicators (RSEI) toxicity weights (or TEQ for dioxins) instead of ranking facilities by unweighted total pounds.
- **Source:** https://www.epa.gov/toxics-release-inventory-tri-program/tri-and-estimating-potential-risk (publisher, retrieved 2026-12-17)

### Dioxins are reported in grams while other chemicals are in pounds (`epa-tri-02`)
- **What happens:** Most TRI chemicals are reported in pounds, but dioxin and dioxin-like compounds are reported in grams in the exact same numeric columns.
- **What to do:** Check UNIT OF MEASURE before summing; divide dioxin grams by 453.59237 to convert to pounds or keep dioxins separate.
- **Source:** https://www.epa.gov/system/files/documents/2025-09/basic_data_files_documentation_august_2024.pdf (publisher, retrieved 2026-12-17)

### Blank fields and Form A filings are zero-filled (`epa-tri-04`)
- **What happens:** TRI Basic Data Files insert zeroes wherever a quantity field was blank—including 'NA' entries and every release field on abbreviated Form A Certification Statements.
- **What to do:** Filter to FORM TYPE = 'R' for quantitative release totals and never treat Form A or blank-filled zeroes as verified zero emissions.
- **Source:** https://www.epa.gov/system/files/documents/2025-09/basic_data_files_documentation_august_2024.pdf (publisher, retrieved 2026-12-17)

### Summary columns and separate federal/tribal downloads double-count (`epa-tri-05`)
- **What happens:** TOTAL RELEASES already equals ON-SITE RELEASE TOTAL plus OFF-SITE RELEASE TOTAL, and standard annual files already include federal and tribal-land facilities that EPA also offers as separate downloads.
- **What to do:** Use TOTAL RELEASES alone from the standard file (or sum mutually exclusive medium columns) and never append separate federal/tribal files.
- **Source:** https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-data-files-calendar-years-1987-present (publisher, retrieved 2026-12-17)

### Off-site transfers between TRI plants get double-counted (`epa-tri-06`)
- **What happens:** When waste is shipped from one TRI-reporting plant to another, the sender reports an off-site transfer and the receiver reports on-site disposal or release of the same mass.
- **What to do:** Keep on-site releases and off-site transfers separate in county or state rollups, or use EPA's double-counting-adjusted National Analysis totals.
- **Source:** https://www.epa.gov/trinationalanalysis/tri-data-considerations (publisher, retrieved 2026-12-17)

### Rule expansions create artificial spikes in multi-year trends (`epa-tri-11`)
- **What happens:** EPA added seven sectors in 1997, switched SIC to NAICS in 2006, changed POTW metal accounting in 2014, added natural gas processing in 2021, and removed PFAS de minimis exemptions.
- **What to do:** Restrict multi-year trend comparisons to chemicals and sectors with consistent reporting rules across the full window and annotate break years.
- **Source:** https://www.epa.gov/toxics-release-inventory-tri-program/changes-tri-reporting-requirements-and-polyfluoroalkyl (publisher, retrieved 2026-12-17)

## Agent & analyst checklist

- Filter FORM TYPE = 'R' before computing quantitative release totals or averages so Form A certifications are not counted as measured zeros.
- Check UNIT OF MEASURE (Pounds vs. Grams) and keep dioxins separate or convert grams to pounds explicitly before summing.
- Use ON-SITE RELEASE TOTAL (or on-site air/water columns) for local proximity analyses; do not attribute off-site transfers to the sender's neighborhood.
- Never append separate federal/tribal downloads to the standard annual file or sum TOTAL RELEASES alongside component columns.
- Record the EPA processing cutoff date, normalize HORIZONTAL DATUM before spatial buffers, and check rule-change break years before plotting multi-year trends.

## FAQs

**Q: Can I rank the most dangerous local factories by summing total TRI pounds?**
A: No. Raw TRI pounds measure chemical mass, not toxicity or exposure. EPA advises analyzing individual chemicals separately or using its Risk-Screening Environmental Indicators (RSEI) toxicity weights (and TEQ for dioxins) for hazard comparisons.

**Q: If a ZIP code has no TRI records, does that mean there is no industrial pollution?**
A: No. TRI only covers specific industrial sectors, facilities with 10 or more full-time employees, and listed chemicals above annual activity thresholds. Smaller plants, uncovered industries, and unlisted pollutants are absent.

**Q: Why do EPA TRI Basic Data Files disagree with last year's TRI National Analysis?**
A: EPA continuously updates historical Basic Data Files when facilities file late reports, voluntary revisions, or withdrawals. Record the EPA processing cutoff date and pull all comparison years from the same vintage.
