"""Probe the 2025 SAIPE county and school district files. Usage: probe.py RAW_DIR"""
import json, sys, warnings
from pathlib import Path
import pandas as pd

warnings.filterwarnings("ignore")
R = Path(sys.argv[1])
# start, end positions (1-based, from the published layout) of the fields used here
F = {"st": (1, 2), "co": (4, 6), "poor": (8, 15), "rate": (35, 38), "rate_lo": (40, 43), "rate_hi": (45, 48),
     "poor517": (92, 99), "rate517": (119, 122), "income": (134, 139), "name": (194, 238), "ab": (240, 241)}
D = {"st": (1, 2), "id": (4, 8), "name": (10, 81), "pop": (83, 90), "kids": (92, 99), "poor": (101, 108)}


def fixed(name, spec):
    d = pd.read_fwf(R / name, colspecs=[(a - 1, b) for a, b in spec.values()], names=list(spec), header=None,
                    dtype={k: str for k in ("st", "co", "id", "name", "ab") if k in spec}, encoding="latin1", na_values=["."])
    if "co" in d:
        d["fips"] = d.st + d.co.str.zfill(3)
    return d


o = {}
e25, e24, e21 = (fixed(f"est{y}all.txt", F) for y in (25, 24, 21))
lvl = lambda d: d[d.fips.str[2:] != "000"].set_index("fips")
c25, c24, c21 = lvl(e25), lvl(e24), lvl(e21)
us = e25[e25.fips == "00000"].iloc[0]
o["rows"] = len(e25)
o["county_rows"], o["counties_with_estimates"] = len(c25), int(c25.poor.notna().sum())
o["us_poor"], o["us_rate"], o["us_income"] = int(us.poor), float(us.rate), int(us.income)
o["poor_sum_all_rows"] = int(e25.poor.sum())
o["poor_sum_counties"] = int(c25.poor.sum())
o["highest_county_income"], o["highest_income_county"] = int(c25.income.max()), str(c25.name[c25.income.idxmax()])
o["highest_county_rate"], o["highest_rate_county"] = float(c25.rate.max()), str(c25.name[c25.rate.idxmax()])

# Change 2024 to 2025 against the published intervals
j = c25[["rate", "rate_lo", "rate_hi"]].join(c24[["rate", "rate_lo", "rate_hi"]], lsuffix="_5", rsuffix="_4", how="inner").dropna()
diff = j.rate_5 - j.rate_4
moe = (((j.rate_hi_5 - j.rate_lo_5) / 2) ** 2 + ((j.rate_hi_4 - j.rate_lo_4) / 2) ** 2) ** 0.5
o["counties_compared"] = len(j)
o["counties_rate_up"] = int((diff > 0).sum())
o["counties_rate_up_beyond_moe"] = int(((diff > 0) & (diff > moe)).sum())

# Connecticut codes
o["poor_2025_after_join_to_2021_counties"] = int(c25[c25.index.isin(c21.index)].poor.sum())
o["ct_poor_2025"] = int(c25[c25.st == "09"].poor.sum())
o["ct_codes_in_both_2021_and_2025"] = int(c25[c25.st == "09"].index.isin(c21.index).sum())

# Counties absent from the ACS 1-year release
acs = pd.read_csv(R / "acsdt1y2025-b17001.dat", sep="|", usecols=["GEO_ID", "B17001_E002"]).set_index("GEO_ID").B17001_E002
o["acs_us_poor"] = int(acs["0100000US"])
inacs = ("0500000US" + c25.index.to_series()).isin(acs.index)
o["counties_in_acs_1year"], o["poor_in_counties_not_in_acs_1year"] = int(inacs.sum()), int(c25[~inacs].poor.sum())

# School districts
d25, d24 = fixed("ussd25.txt", D), fixed("ussd24.txt", D)
o["district_rows"] = len(d25)
o["district_pop_sum"], o["district_kids_sum"], o["district_poor_sum"] = (int(d25[c].sum()) for c in ("pop", "kids", "poor"))
pep = pd.read_csv(R / "co-est2025-alldata.csv", encoding="latin1", usecols=["SUMLEV", "STNAME", "POPESTIMATE2025"])
pep = pep[pep.SUMLEV == 40].set_index("STNAME").POPESTIMATE2025
o["us_pop_2025"] = int(pep.sum())
o["montana_district_pop_sum"], o["montana_pop_2025"] = int(d25[d25.st == "30"]["pop"].sum()), int(pep["Montana"])
x = pd.read_excel(R / "ussd25.xls", header=2, dtype={1: str, 2: str})
x.columns = ["ab", "st", "id", "name", "pop", "kids", "poor"]
o["xls_district_rows"], o["xls_district_poor_sum"] = len(x), int(x.poor.sum())
o["xls_poor_puerto_rico"] = int(x[x.ab == "PR"].poor.sum())
o["us_poor517"], o["us_rate517"] = int(us.poor517), float(us.rate517)
o["us_district_ratio_pct"] = round(100 * o["district_poor_sum"] / o["district_kids_sum"], 1)
m = d25.merge(d24, on=["st", "id"], suffixes=("_5", "_4"))
o["districts_only_in_2025"], o["districts_only_in_2024"] = len(d25) - len(m), len(d24) - len(m)
s = m[(m.pop_5 <= 2500) & (m.poor_4 > 0)]
o["small_districts_compared"] = len(s)
o["small_district_median_abs_change_pct"] = round(100 * float(((s.poor_5 - s.poor_4) / s.poor_4).abs().median()), 1)
print(json.dumps(o, indent=1))
