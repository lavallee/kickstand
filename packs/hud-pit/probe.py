#!/usr/bin/env python3
"""Measure HUD PIT traps on the 2007-2024 CoC and state workbooks. Usage: probe.py RAW_DIR"""
import json, re, sys, warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")
raw = Path(sys.argv[1])
CODE = re.compile(r"[A-Z]{2}-\d{3}a?")
O, S, U = "Overall Homeless", "Sheltered Total Homeless", "Unsheltered Homeless"

def load(name, years):
    w = openpyxl.load_workbook(raw / name, read_only=True, data_only=True)
    out = {}
    for y in years:
        it = w[str(y)].iter_rows(values_only=True)
        h = next(it)
        out[y] = [dict(zip(h, r)) for r in it if any(x is not None for x in r)]
    return out

coc = load("coc24.xlsx", range(2007, 2025))
key = "CoC Number"
C = {y: {r[key]: r for r in rs if r[key] and CODE.fullmatch(str(r[key]))} for y, rs in coc.items()}
T = {y: next(r for r in rs if r["CoC Name"] == "Total") for y, rs in coc.items()}
st = load("state24.xlsx", [2024])[2024]
def tot(y, c, keep=lambda r: True): return sum(r[c] or 0 for r in C[y].values() if keep(r))
def pct(a, b): return round((b / a - 1) * 100, 1)

o = {"rows": len(C[2024]), "coc_year_rows_all_sheets": sum(map(len, C.values()))}
o["years_where_total_row_differs_from_sum"] = sum(T[y][O] != tot(y, O) for y in C)
o["us_2024"] = tot(2024, O)
o["us_2024_sum_with_total_row"] = tot(2024, O) + T[2024][O]
order = [r["State"] for r in st if r["State"] and len(r["State"]) <= 5]
o["state_file_total_row_sits_after"] = order[order.index("Total") - 1]
o["us_2020"], o["us_2021"] = tot(2020, O), tot(2021, O)
o["us_2021_unsheltered"], o["us_2021_sheltered"] = tot(2021, U), tot(2021, S)
o["cocs_2021_full_unsheltered_count"] = sum(r["Count Types"] == "Sheltered and Unsheltered Count" for r in C[2021].values())
o["cocs_2021_sheltered_only"] = sum(r["Count Types"] == "Sheltered-Only Count" for r in C[2021].values())
o["change_2020_2021_overall_pct"] = pct(tot(2020, O), tot(2021, O))
o["change_2020_2021_sheltered_pct"] = pct(tot(2020, S), tot(2021, S))
only = lambda r: r["Count Types"] == "Sheltered-Only Count"
o["cocs_2024_sheltered_only"] = sum(map(only, C[2024].values()))
o["us_2024_unsheltered"] = tot(2024, U)
o["us_2024_unsheltered_carried_forward"] = tot(2024, U, only)
o["us_2024_unsheltered_actually_counted"] = tot(2024, U) - tot(2024, U, only)
o["sheltered_only_2024_cocs_same_unsheltered_as_2023"] = sum(only(r) and r[U] == C[2023][k][U] for k, r in C[2024].items())
la = [C[2024][k][O] for k in ("CA-600", "CA-606", "CA-607", "CA-612")]
o["la_coc_600_2024"], o["la_county_four_cocs_2024"] = la[0], sum(la)
o["mo_2024_by_coc_prefix"] = sum(r[O] for k, r in C[2024].items() if k[:2] == "MO")
o["mo_2024_state_file"] = next(r[O] for r in st if r["State"] == "MO")
o["ks_2024_by_coc_prefix"] = sum(r[O] for k, r in C[2024].items() if k[:2] == "KS")
o["ks_2024_state_file"] = next(r[O] for r in st if r["State"] == "KS")
old = ("NY-504", "NY-516", "NY-607")
o["ny525_2018"] = C[2018].get("NY-525", {}).get(O, 0)
o["ny525_2019"] = C[2019]["NY-525"][O]
o["ny525_predecessors_2018"] = sum(C[2018][k][O] for k in old)
o["ny525_predecessor_rows_2019"] = sum(k in C[2019] for k in old)
o["ny525_change_2018_2019_code_match"] = o["ny525_2019"] - o["ny525_2018"]
o["ny525_change_2018_2019_with_predecessors"] = o["ny525_2019"] - o["ny525_predecessors_2018"]
B = O + " - Black, African American, or African"
old7 = [O + " - " + x for x in ("American Indian, Alaska Native, or Indigenous", "Asian or Asian American", "Black, African American, or African",
        "Middle Eastern or North African", "Native Hawaiian or Other Pacific Islander", "White", "Multi-Racial")]
o["race_columns_sum_2024"] = sum(tot(2024, c) for c in old7)
o["hispanic_only_2024"] = tot(2024, O + " - Hispanic/Latina/e/o Only")
o["race_gap_2024"] = o["us_2024"] - o["race_columns_sum_2024"]
o["black_2024"] = tot(2024, B)
o["black_share_of_race_columns_2024_pct"] = round(100 * o["black_2024"] / o["race_columns_sum_2024"], 1)
o["black_share_of_people_with_race_data_2024_pct"] = round(100 * o["black_2024"] / (o["us_2024"] - o["us_2024_unsheltered_carried_forward"]), 1)
o["es_2024"], o["th_2024"], o["sh_2024"] = (tot(2024, f"Sheltered {x} Homeless") for x in ("ES", "TH", "SH"))
o["th_plus_sh_2024"] = o["th_2024"] + o["sh_2024"]
print(json.dumps(o, indent=1))
