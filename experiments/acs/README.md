# Can I compare this tract across ACS releases?

This offline prototype makes a plan for comparing median household income in
ACS 5-year detailed tables. Its JSON names the decision, the scope, the
evidence, and the remaining work. Run it from the repository root with Python
3.11 or newer. Add `--format markdown` to get an editor-readable explanation
from the same decision.

```sh
# Overlapping periods. The plan names an alternative.
python3 experiments/acs/compare.py 2023 2024
# Non-overlapping periods, but the same GEOID lost land to another tract.
python3 experiments/acs/compare.py 2019 2024 --tract 34001001200
# The geography check finds a full-area match. Prepare a query with uncertainty.
python3 experiments/acs/compare.py 2019 2024 --tract 34001000100
```

The two examples contain every row mentioning their GEOID in either vintage
in the [Census Bureau's New Jersey relationship file](https://www2.census.gov/geo/docs/maps-data/data/rel2020/tract/tab20_tract20_tract10_st34.txt).
The script also accepts the original downloaded file with
`--nj-relationships <path>`, after checking its digest. For another tract
without a reviewed file, it reports that geography is unchecked. The geometry
evidence is scoped to the decennial relationship and leaves edition-specific
checks open.

Census documents the five-year period comparison, the inflation factor for the
2019 to 2024 pair, and the estimate, margin of error, and annotations for
B19013. A query plan preserves those fields and splits the tract GEOID into
state, county, and tract strings. The code performs no network requests and
retrieves no income rows. There is no finding about how income changed.

- [Census comparison guidance](https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data.html)
- [2024 comparison and inflation guidance](https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data/2024.html)
- [2019 variables](https://api.census.gov/data/2019/acs/acs5/groups/B19013.html) · [2024 variables](https://api.census.gov/data/2024/acs/acs5/groups/B19013.html)
