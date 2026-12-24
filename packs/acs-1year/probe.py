"""Probe the 2025 ACS 1-year table-based summary files. Usage: probe.py RAW_DIR"""
import json, sys
from pathlib import Path
import openpyxl
import pandas as pd

R = Path(sys.argv[1])
US = "0100000US"


def rd(release, table, cols):
    d = pd.read_csv(R / f"acsdt{release}-{table}.dat", sep="|", usecols=["GEO_ID", *cols], dtype={"GEO_ID": str})
    return d.set_index("GEO_ID")


def counties(d):
    """Counties in the 50 states and DC."""
    return d[d.index.str.startswith("0500000US") & ~d.index.str.startswith("0500000US72")]


o = {}
pop = rd("1y2025", "b01003", ["B01003_E001"]).B01003_E001
o["rows"] = len(pop)
o["rows_that_are_whole_areas"] = int((pop.index.str[5:7] == "00").sum())
o["us_population"] = int(pop[US])
pep = pd.read_csv(R / "co-est2025-alldata.csv", encoding="latin1", dtype={"STATE": str, "COUNTY": str},
                  usecols=["SUMLEV", "STATE", "COUNTY", "STNAME", "POPESTIMATE2025"])
pep = pep[pep.SUMLEV == 50]
pep.index = "0500000US" + pep.STATE + pep.COUNTY
cp = counties(pop)
o["us_counties"], o["counties_in_1year_file"] = len(pep), len(cp)
o["counties_with_pep_2025_pop_65000_or_more"] = int((pep.POPESTIMATE2025 >= 65000).sum())
under = pep[pep.index.isin(cp.index) & (pep.POPESTIMATE2025 < 65000)]
o["counties_published_below_65000"] = len(under)
o["smallest_published_county_population"] = int(cp.min())
o["vermont_counties"] = int((pep.STNAME == "Vermont").sum())
o["vermont_counties_in_1year_file"] = int(pep.index[pep.STNAME == "Vermont"].isin(cp.index).sum())

pov = rd("1y2025", "b17001", ["B17001_E001", "B17001_E002"])
o["us_people_in_poverty"] = int(pov.loc[US, "B17001_E002"])
o["us_poverty_rate"] = round(100 * float(pov.loc[US, "B17001_E002"] / pov.loc[US, "B17001_E001"]), 1)
o["people_in_poverty_summed_over_counties_in_file"] = int(counties(pov).B17001_E002.sum())
p5 = counties(rd("5y2024", "b17001", ["B17001_E001", "B17001_E002"]))
for name, g in (("in_1year_file", p5[p5.index.isin(cp.index)]), ("missing_from_1year_file", p5[~p5.index.isin(cp.index)])):
    o[f"poverty_rate_5year_counties_{name}"] = round(100 * float(g.B17001_E002.sum() / g.B17001_E001.sum()), 1)

# Geographic components hidden among the state rows
o["state_rows_by_summary_level"] = int(pop.index.str.startswith("040").sum())
o["state_sum_by_summary_level"] = int(pop[pop.index.str.startswith("040")].sum())
st = pop[pop.index.str.startswith("0400000US") & (pop.index != "0400000US72")]
o["state_sum_whole_states_only"] = int(st.sum())

# Income: releases, change, margins of error
inc = ["B19013_E001", "B19013_M001"]
i25, i24, i5 = rd("1y2025", "b19013", inc), rd("1y2024", "b19013", inc), rd("5y2024", "b19013", inc)
o["us_median_income_1y2025"] = int(i25.loc[US, "B19013_E001"])
o["us_median_income_1y2024"] = int(i24.loc[US, "B19013_E001"])
o["us_median_income_5y2024"] = int(i5.loc[US, "B19013_E001"])
o["income_change_1y2025_minus_5y2024"] = o["us_median_income_1y2025"] - o["us_median_income_5y2024"]
o["income_change_1y2025_minus_1y2024"] = o["us_median_income_1y2025"] - o["us_median_income_1y2024"]
o["us_median_income_moe_1y2025"] = int(i25.loc[US, "B19013_M001"])
o["us_median_income_moe_1y2024"] = int(i24.loc[US, "B19013_M001"])
q = counties(i25).merge(counties(i24), left_index=True, right_index=True, suffixes=("_25", "_24"))
q = q[(q > 0).all(axis=1)]
d = q.B19013_E001_25 - q.B19013_E001_24
moe = (q.B19013_M001_25**2 + q.B19013_M001_24**2) ** 0.5
o["counties_compared_2024_2025"] = len(q)
o["counties_income_lower_in_2025"] = int((d < 0).sum())
o["counties_income_lower_in_2025_beyond_moe"] = int(((d < 0) & (d.abs() > moe)).sum())
o["median_ratio_county_income_moe_2025_to_2024"] = round(float((q.B19013_M001_25 / q.B19013_M001_24).median()), 3)

# Education columns moved in 2025
e25 = rd("1y2025", "b15003", [f"B15003_E{i:03d}" for i in range(1, 24)]).loc[US]
e24 = rd("1y2024", "b15003", [f"B15003_E{i:03d}" for i in range(1, 26)]).loc[US]
o["b15003_e022_2024_bachelors"] = int(e24.B15003_E022)
o["b15003_e022_2025_professional"] = int(e25.B15003_E022)
o["b15003_e020_2025_bachelors"] = int(e25.B15003_E020)
o["pct_bachelors_or_higher_2025"] = round(100 * float(sum(e25[f"B15003_E{i:03d}"] for i in range(20, 24)) / e25.B15003_E001), 1)

# 2020 experimental release
ws = openpyxl.load_workbook(R / "XK201902.xlsx", read_only=True).active
row = next(r for r in ws.iter_rows(values_only=True) if str(r[0]).startswith("Median household income"))
o["us_median_income_2020_experimental"] = int(str(row[1]).strip().replace(",", ""))
for y in ("2019", "2021"):
    o[f"us_median_income_1y{y}"] = int(rd(f"1y{y}", "b19013", inc[:1]).loc[US, "B19013_E001"])
print(json.dumps(o, indent=1))
