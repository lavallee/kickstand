# Our World in Data CO₂ & Greenhouse Gas Emissions: Six Data Traps That Distort Climate Totals

- **Dataset:** Our World in Data CO₂ & Greenhouse Gas Emissions (`our-world-in-data-co2`)
- **Publisher:** Our World in Data (https://github.com/owid/co2-data)
- **Domain:** Climate & Emissions
- **Cited notes:** 9 (2 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/our-world-in-data-co2/

## Direct answer

Summing all rows in the Our World in Data CO₂ & Greenhouse Gas Emissions dataset inflates worldwide totals to several times the published figure because the legacy extraction includes aggregate emissions alongside entities for individual nations. To report a global total accurately, select the published World series directly rather than summing rows. When building a custom group total, explicitly define a set of mutually exclusive entities before summing so overlapping aggregate rows cannot inflate the result.

## Worked scenario

- **Question:** What were total global CO₂ emissions in 2023 according to the Our World in Data CO₂ dataset?
- **Naive agent mistake:** The agent filters the legacy CSV to year 2023 and sums the co2 column across every row, triggering trap our-world-in-data-co2/aggregate-entities: because aggregate rows sit alongside individual nations, the summed figure comes out several times higher than the published World total.
- **Editor's Receipt check:** Confirm that the Editor's Receipt reads the published World series directly (or documents an explicit, mutually exclusive entity list) and shows row count = 1 for the global total rather than an unfiltered sum across all entities.

## Top caveats

### Aggregate entities sit alongside individual nations (`our-world-in-data-co2/aggregate-entities`)
- **What happens:** The legacy extraction stores aggregate emissions rows in the same table as individual nations, so summing rows without filtering counts overlapping geographies and can produce several times the published world total.
- **What to do:** Select the published World series for a worldwide total, or explicitly define a mutually exclusive list of entities before summing.
- **Source:** https://github.com/owid/co2-data (code, retrieved 2026-12-05)

### 103 territorial rows lack consumption-based CO₂ in 2023 (`our-world-in-data-co2/consumption-coverage-2023`)
- **What happens:** In 2023, 103 legacy CSV rows with territorial co2 have no consumption_co2 value; filling blank consumption entries with zero manufactures false gaps between territorial and consumption accounting.
- **What to do:** Compare territorial and consumption series only on explicit matched coverage and report which entities were dropped.
- **Source:** https://github.com/owid/co2-data (probe, retrieved 2026-12-05)

### Energy columns break comparability between legacy and catalog editions (`our-world-in-data-co2/energy-measurement-break`)
- **What happens:** The current catalog download measures energy as total energy supply, which Our World in Data notes is not directly comparable with the legacy substitution-method files; splicing the two can manufacture trends and distort derived ratios.
- **What to do:** Keep the legacy and current energy measures separate, or rebuild the entire comparison from a single consistent edition.
- **Source:** https://github.com/owid/co2-data (code, retrieved 2026-12-05)

### Legacy GitHub CSV files are frozen after the Global Carbon Budget 2026 release (`our-world-in-data-co2/legacy-download-frozen`)
- **What happens:** Our World in Data states that the legacy GitHub files stopped updating at the Global Carbon Budget 2026 release, meaning a still-working GitHub download URL can silently freeze an automated workflow on stale data.
- **What to do:** Switch ongoing pipelines to the Our World in Data catalog files and reserve the frozen GitHub snapshot for historical reproductions.
- **Source:** https://github.com/owid/co2-data (code, retrieved 2026-12-05)

### 32 reporting rows in 2023 have blank ISO codes (`our-world-in-data-co2/iso-code-coverage`)
- **What happens:** In the 2023 legacy CSV slice, 32 rows with nonblank co2 values have a blank iso_code, so an inner join or filter on iso_code silently drops those qualifying rows.
- **What to do:** Audit unmatched entities whenever joining on iso_code and retain country and year columns for reconciliation.
- **Source:** https://github.com/owid/co2-data (probe, retrieved 2026-12-05)

### Per-capita figures from 2024 onward rely on UN population projections (`our-world-in-data-co2/population-projections`)
- **What happens:** The active catalog uses UN population projections starting in 2024, so analysts can mischaracterize recent per-capita emissions as using observed population counts.
- **What to do:** Explicitly identify the population denominator as a UN projection whenever interpreting or publishing per-capita estimates from 2024 onward.
- **Source:** https://catalog.ourworldindata.org/emissions/owid_co2/readme.md (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Select the published World series for global totals, or explicitly define mutually exclusive entities before summing.
- Fetch current releases from the Our World in Data catalog instead of the legacy GitHub files frozen at the Global Carbon Budget 2026 release.
- Match entity coverage explicitly before comparing territorial co2 with consumption_co2, and never replace blank consumption values with zero.
- Keep legacy substitution-method energy columns separate from the current catalog's total energy supply series instead of splicing them.
- Audit entities with blank iso_code before joining on ISO codes, and label per-capita denominators from 2024 onward as UN population projections.

## FAQs

**Q: Why does summing the co2 column in Our World in Data's CO₂ dataset exceed the published World total?**
A: The legacy extraction contains aggregate emissions rows alongside individual nations. Summing all rows counts overlapping geographies and can produce several times the published world total. Select the World series directly for global totals, or explicitly define mutually exclusive entities before summing.

**Q: Are the legacy GitHub files in owid/co2-data still receiving updates?**
A: No. Our World in Data states that the legacy GitHub files stopped updating at the Global Carbon Budget 2026 release. Automated workflows should pull from the Our World in Data catalog for current releases, and should not splice legacy substitution-method energy columns with the catalog's total energy supply columns.

**Q: Why are many consumption_co2 values blank in 2023, and should blanks be filled with zero?**
A: In the 2023 legacy CSV, 103 rows with territorial co2 values have no consumption_co2 value. Replacing those blanks with zero creates false differences between territorial and consumption accounting; instead, compare the two series on explicit matched coverage and report which entities were dropped.
