"""LAUS probe. argv[1] = raw/packs/bls-laus."""
import json, sys
from pathlib import Path
import duckdb, openpyxl

raw = Path(sys.argv[1])
con = duckdb.connect()
con.sql("set memory_limit='2GB'; set threads=2")
con.execute(f"""create table m as select trim("Area Name") a, "Area Type" kind, Year::int y, Month mo, Date_Numeric d,
 "Seasonally Adjusted(Y/N)" s, "Labor Force"::double lf, Unemployment::double u, "Unemployment Rate"::double r
 from read_csv('{raw}/ca-laus-monthly.csv', all_varchar=true)""")
con.execute(f"""create table an as select trim("Area Name") a, "Area Type" kind, Year::int y, "Unemployment Rate"::double r
 from read_csv('{raw}/ca-laus-annual.csv', all_varchar=true)""")
one = lambda q: con.sql(q).fetchall()[0][0]
out = {"rows": one("select count(*) from m")}
out["ca_places"] = one("select count(distinct a) from m where kind='Sub-County Place' and y=2026")
out["oct_2025_rows"] = one("select count(*) from m where d='10/2025'")


def la(s, d, col="r"):
    return one(f"select {col} from m where kind='County' and a='Los Angeles County' and s='{s}' and d='{d}'")


# One-month change, unadjusted against adjusted
for s, tag in (("N", "nsa"), ("Y", "sa")):
    out[f"la_rate_oct_2026_{tag}"], out[f"la_rate_nov_2026_{tag}"] = la(s, "10/2026"), la(s, "11/2026")
    out[f"la_unemployed_change_nov_2026_{tag}"] = int(la(s, "11/2026", "u") - la(s, "10/2026", "u"))
out["la_unemployed_nov_2026"] = int(la("N", "11/2026", "u"))

# Los Angeles County appears twice each month
out["county_sum_oct_2026_all_rows"] = int(one("select sum(u) from m where kind='County' and d='10/2026'"))
out["county_sum_oct_2026_nsa"] = int(one("select sum(u) from m where kind='County' and d='10/2026' and s='N'"))
out["state_oct_2026_nsa"] = int(one("select u from m where kind='State' and d='10/2026' and s='N'"))

# Average of county rates against the state rate
out["mean_county_rate_oct_2026"] = round(one("select avg(r) from m where kind='County' and d='10/2026' and s='N'"), 1)
out["state_rate_oct_2026"] = one("select r from m where kind='State' and d='10/2026' and s='N'")

# Twelve rows back against twelve months back, with October 2025 absent
rates = [x[0] for x in con.sql("""select r from m where kind='County' and a='Los Angeles County' and s='N'
 and strptime(d,'%m/%Y') <= '2026-09-01' order by strptime(d,'%m/%Y')""").fetchall()]
out["la_yoy_sep_2026_shift12"] = round(rates[-1] - rates[-13], 1)
out["la_yoy_sep_2026"] = round(la("N", "09/2026") - la("N", "09/2025"), 1)

# Older vintage (USDA ERS workbook, data as of 31 Jan 2025) against the current benchmark
ws = openpyxl.load_workbook(raw / "ers-unemployment.xlsx", read_only=True).worksheets[0]
it = ws.iter_rows(min_row=5, values_only=True)
col = {k: i for i, k in enumerate(next(it))}
old = {r[2].replace(", CA", "").replace("County/city", "County"): r[col["Unemployment_rate_2023"]] for r in it if r[1] == "CA" and r[2] != "California"}
new = dict(con.sql("select a, r from an where kind='County' and y=2023").fetchall())
n25 = dict(con.sql("select a, r from an where kind='County' and y=2025").fetchall())
diff = {a: round(new[a] - old[a], 1) for a in new}
out["counties_compared"] = len(diff)
out["counties_2023_rate_revised"] = sum(abs(d) > 0 for d in diff.values())
out["counties_2023_rate_revised_03"] = sum(abs(d) >= 0.3 for d in diff.values())
out["alameda_2023_old"], out["alameda_2023_new"], out["alameda_2025"] = round(old["Alameda County"], 1), new["Alameda County"], n25["Alameda County"]
out["alameda_change_mixed"] = round(n25["Alameda County"] - old["Alameda County"], 1)
out["alameda_change_same_vintage"] = round(n25["Alameda County"] - new["Alameda County"], 1)

# Tiny places
out["places_zero_rate_oct_2026"] = one("select count(*) from m where kind='Sub-County Place' and d='10/2026' and r=0")
out["places_zero_rate_max_labor_force"] = int(one("select max(lf) from m where kind='Sub-County Place' and d='10/2026' and r=0"))

# BLS public API
api = {s["seriesID"]: {(o["year"], o["period"]): o["value"] for o in s["data"]}
       for s in json.loads((raw / "api-laus-2017-2026.json").read_text())["Results"]["series"]}
out["api_series"] = len(api)
out["api_bronx_oct_2026"] = float(api["LAUCN360050000000003"]["2026", "M10"])
out["api_manhattan_oct_2026"] = float(api["LAUCN360610000000003"]["2026", "M10"])
out["api_la_unemployed_nov_2026"] = int(api["LAUCN060370000000004"]["2026", "M11"])
out["api_oct_2025_dashes"] = sum(v["2025", "M10"] == "-" for v in api.values())
short = {s["seriesID"]: s["data"] for s in json.loads((raw / "api-laus-short-id.json").read_text())["Results"]["series"]}
out["short_id_months"] = len(short["LAUCN06037000000003"])
out["full_id_months"] = sum(y == "2026" for y, p in api["LAUCN060370000000003"])
print(json.dumps(out, indent=1))
