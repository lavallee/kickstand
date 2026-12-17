# Why summing raw EPA TRI pounds mixes grams with pounds, counts Form A blanks as zeros, and misranks health hazard

In the U.S. EPA Toxics Release Inventory (TRI) Basic Data Files, summing raw release columns produces multiple silent errors: dioxin and dioxin-like compounds are reported in grams while other chemicals are reported in pounds; blank or 'NA' fields and abbreviated Form A Certification Statements are zero-filled rather than measured zeros; TOTAL RELEASES already combines on-site and off-site totals; and chemical mass cannot be summed across chemicals as a measure of health hazard. Filter to Form R, check UNIT OF MEASURE, keep on-site and off-site totals separate, and apply EPA RSEI toxicity weights (or analyze chemicals individually) for risk comparisons.

## Checklist

- Filter FORM TYPE = 'R' before computing quantitative release totals or averages so Form A certifications are not counted as measured zeros.
- Check UNIT OF MEASURE (Pounds vs. Grams) and keep dioxins separate or convert grams to pounds explicitly before summing.
- Use ON-SITE RELEASE TOTAL (or on-site air/water columns) for local proximity analyses; do not attribute off-site transfers to the sender's neighborhood.
- Never append separate federal/tribal downloads to the standard annual file or sum TOTAL RELEASES alongside component columns.
- Record the EPA processing cutoff date, normalize HORIZONTAL DATUM before spatial buffers, and check rule-change break years before plotting multi-year trends.

Full dataset guide: https://kickstand.fyi/datasets/epa-tri/
