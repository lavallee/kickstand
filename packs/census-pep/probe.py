"""Probe the Census Population Estimates Program files. Usage: probe.py RAW_DIR"""
import json, sys
from pathlib import Path
import pandas as pd

R = Path(sys.argv[1])
CODES = {c: str for c in ("SUMLEV", "STATE", "COUNTY", "PLACE", "COUSUB", "CONCIT")}


def rd(name, years, extra=()):
    want = set(CODES) | {"NAME", "STNAME", "CTYNAME", "PRIMGEO_FLAG", "ESTIMATESBASE2020", "CENSUS2020POP"} | {f"POPESTIMATE{y}" for y in years} | set(extra)
    return pd.read_csv(R / name, encoding="latin1", dtype=CODES, usecols=lambda c: c in want)


o = {}
c25 = rd("co-est2025-alldata.csv", range(2020, 2026), ("BIRTHS2020", "BIRTHS2021", "BIRTHS2025"))
c24 = rd("co-est2024-alldata.csv", range(2020, 2025))
c21 = rd("co-est2021-alldata.csv", (2021,))
c20 = rd("co-est2020-alldata.csv", (2019,))
s25 = rd("sub-est2025.csv", range(2020, 2026))
s24 = rd("sub-est2024.csv", (2024,))
ic = rd("sub-est2020int.csv", (2019,))
n26 = pd.read_csv(R / "NST-EST2026-ALLDATA.csv", usecols=["SUMLEV", "NAME", "POPESTIMATE2025", "POPESTIMATE2026"])

st25, co25 = c25[c25.SUMLEV == "040"].set_index("STNAME"), c25[c25.SUMLEV == "050"]
st24, co24 = c24[c24.SUMLEV == "040"].set_index("STNAME"), c24[c24.SUMLEV == "050"]
P = "POPESTIMATE2025"

o["rows"] = len(c25)
o["county_rows"], o["state_rows"] = len(co25), len(st25)
o["subcounty_rows"] = len(s25)
o["us_2025"] = int(co25[P].sum())
o["us_2025_all_rows_of_county_file"] = int(c25[P].sum())

# Mixing vintages: change 2024 to 2025
ny24, ny25 = int(st24.loc["New York", "POPESTIMATE2024"]), st25.loc["New York"]
o["ny_change_2024_25_spliced"] = int(ny25[P]) - ny24
o["ny_change_2024_25_one_vintage"] = int(ny25[P] - ny25["POPESTIMATE2024"])
k = ["STATE", "COUNTY"]
m = co24[k + ["POPESTIMATE2024"]].merge(co25[k + ["POPESTIMATE2024", P]], on=k, suffixes=("_v24", ""))
o["counties_direction_flips_when_spliced"] = int(((m[P] - m.POPESTIMATE2024_v24) * (m[P] - m.POPESTIMATE2024) < 0).sum())

# State file is a vintage ahead of the county file
fl = n26[(n26.SUMLEV == 40) & (n26.NAME == "Florida")].iloc[0]
o["fl_change_2025_26_spliced"] = int(fl.POPESTIMATE2026) - int(st25.loc["Florida", P])
o["fl_change_2025_26_one_vintage"] = int(fl.POPESTIMATE2026 - fl.POPESTIMATE2025)

# Joining to the previous decade
ny19_v20 = int(c20[(c20.SUMLEV == "040") & (c20.STNAME == "New York")].POPESTIMATE2019.iloc[0])
ny19_ic = int(ic[(ic.SUMLEV == "040") & (ic.STNAME == "New York")].POPESTIMATE2019.iloc[0])
o["ny_2019_vintage2020"], o["ny_2019_intercensal"] = ny19_v20, ny19_ic
o["ny_change_2019_21_from_vintage2020"] = int(ny25["POPESTIMATE2021"]) - ny19_v20
o["ny_change_2019_21_from_intercensal"] = int(ny25["POPESTIMATE2021"]) - ny19_ic

# Summary levels in the city file
o["subcounty_sum_all_rows"] = int(s25[P].sum())
o["subcounty_sum_state_rows"] = int(s25[s25.SUMLEV == "040"][P].sum())
o["subcounty_sum_primitive_rows"] = int(s25[s25.PRIMGEO_FLAG == 1][P].sum())
o["subcounty_sum_places"] = int(s25[s25.SUMLEV == "162"][P].sum())
pl = s25[s25.SUMLEV == "162"]
o["place_rows"] = len(pl)
o["cdp_rows_among_places"] = int(pl.NAME.str.endswith(" CDP").sum())
md = s25[s25.STNAME == "Maryland"]
o["md_places_sum"] = int(md[md.SUMLEV == "162"][P].sum())
o["md_state"] = int(md[md.SUMLEV == "040"][P].sum())

# April base against July 2020
nyc = pl[(pl.STATE == "36") & (pl.PLACE == "51000")].iloc[0]
o["nyc_2025"], o["nyc_base_2020"], o["nyc_july_2020"] = int(nyc[P]), int(nyc.ESTIMATESBASE2020), int(nyc.POPESTIMATE2020)
o["nyc_change_from_july_2020"] = int(nyc[P] - nyc.POPESTIMATE2020)
o["nyc_change_from_april_2020"] = int(nyc[P] - nyc.ESTIMATESBASE2020)
o["births_column_2020"], o["births_column_2021"] = int(st25.BIRTHS2020.sum()), int(st25.BIRTHS2021.sum())

# Consolidated city
lou = s25[(s25.STATE == "21") & s25.NAME.str.startswith("Louisville/Jefferson")]
o["louisville_balance"] = int(lou[lou.SUMLEV == "162"][P].iloc[0])
o["louisville_consolidated"] = int(lou[lou.SUMLEV == "170"][P].iloc[0])

# Connecticut
a = c21[c21.SUMLEV == "050"]
j = co25.merge(a[k], on=k, how="inner")
o["us_2025_after_join_to_vintage2021_counties"] = int(j[P].sum())
o["ct_counties_vintage2021"] = int((a.STATE == "09").sum())
o["ct_regions_vintage2025"] = int((co25.STATE == "09").sum())
o["ct_codes_in_both"] = int((j.STATE == "09").sum())
print(json.dumps(o, indent=1))
