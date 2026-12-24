#!/usr/bin/env python3
"""Measure Building Permits Survey traps on the 2025 final files. Usage: probe.py RAW_DIR"""
import csv, json, sys
from pathlib import Path

raw = Path(sys.argv[1])
def rd(name):
    with open(raw / name, encoding="latin-1", newline="") as f:
        return [[c.strip() for c in r] for r in csv.reader(f) if len(r) > 20 and r[0][:2] == "20"]
def s(r, first, off): return sum(int(r[first + 3 * i + off] or 0) for i in range(4))
CO, ST, PL = 6, 5, 17          # first estimate column; reported-only starts 12 later
def units(rows, b): return sum(s(r, b, 1) for r in rows)

co, st = rd("co2025a.txt"), rd("st2025a.txt")
pl = [r for x in ("mw", "ne", "so", "we") for r in rd(x + "2025a.txt")]
o = {"rows": len(co), "place_rows": len(pl), "state_file_rows": len(st)}
o["us_units"] = units(co, CO)
o["us_buildings"] = sum(s(r, CO, 0) for r in co)
o["us_units_reported_only"] = units(co, CO + 12)
o["state_file_units_all_rows"] = units(st, ST)
o["state_file_units_us_row"] = next(s(r, ST, 1) for r in st if r[1] == "US")
o["state_file_non_state_rows"] = sum(not r[1].isdigit() or int(r[1]) > 56 for r in st)
o["us_value_state_file_as_written"] = next(s(r, ST, 2) for r in st if r[1] == "US")
o["us_value_county_file"] = sum(s(r, CO, 2) for r in co)
o["us_value_billion"] = round(o["us_value_county_file"] / 1e9, 2)
o["sum_12_monthly_county_files"] = sum(units(rd(f"co25{m:02d}c.txt"), CO) for m in range(1, 13))
o["december_year_to_date"] = units(rd("co2512y.txt"), CO)
hud = next(r for r in co if r[1:3] == ["34", "017"])
o["hudson_nj_units"], o["hudson_nj_units_reported_only"] = s(hud, CO, 1), s(hud, CO + 12, 1)
zero = [r for r in pl if r[15] == "0"]
o["places_zero_months_reported"], o["units_places_zero_months"] = len(zero), units(zero, PL)
o["ct_units"] = units([r for r in co if r[1] == "09"], CO)
old = {(r[1], r[2]) for r in rd("co2021a.txt")}
o["ct_units_matching_2021_county_codes"] = units([r for r in co if r[1] == "09" and (r[1], r[2]) in old], CO)
har = [r for r in pl if r[1] == "48" and r[3] == "201"]
o["harris_unincorporated_units"] = units([r for r in har if "Unincorporated" in r[16]], PL)
o["harris_houston_units"] = units([r for r in har if r[16] == "Houston"], PL)
o["harris_county_units"] = next(s(r, CO, 1) for r in co if r[1:3] == ["48", "201"])
nyc = [r for r in pl if r[1] == "36" and r[5] == "51000"]
o["nyc_rows"], o["nyc_first_row_units"], o["nyc_units"] = len(nyc), s(nyc[0], PL, 1), units(nyc, PL)
o["nye_nv_place_units"] = units([r for r in pl if r[1] == "32" and r[3] == "023"], PL)
o["nye_nv_county_file_rows"] = sum(r[1:3] == ["32", "023"] for r in co)
o["place_file_units"] = units(pl, PL)
print(json.dumps(o, indent=1))
