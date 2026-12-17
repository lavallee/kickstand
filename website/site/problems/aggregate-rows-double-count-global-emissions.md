# Why summing Our World in Data CO₂ rows inflates global emissions totals

Summing all rows in the Our World in Data CO₂ & Greenhouse Gas Emissions dataset inflates worldwide totals to several times the published figure because the legacy extraction includes aggregate emissions alongside entities for individual nations. To report a global total accurately, select the published World series directly rather than summing rows. When building a custom group total, explicitly define a set of mutually exclusive entities before summing so overlapping aggregate rows cannot inflate the result.

## Checklist

- Select the published World series for global totals, or explicitly define mutually exclusive entities before summing.
- Fetch current releases from the Our World in Data catalog instead of the legacy GitHub files frozen at the Global Carbon Budget 2026 release.
- Match entity coverage explicitly before comparing territorial co2 with consumption_co2, and never replace blank consumption values with zero.
- Keep legacy substitution-method energy columns separate from the current catalog's total energy supply series instead of splicing them.
- Audit entities with blank iso_code before joining on ISO codes, and label per-capita denominators from 2024 onward as UN population projections.

Full dataset guide: https://kickstand.fyi/datasets/our-world-in-data-co2/
