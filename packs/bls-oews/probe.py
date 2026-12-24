"""OEWS probe. argv[1] = raw/packs/bls-oews."""
import csv, json, sys
from pathlib import Path
import duckdb

raw = Path(sys.argv[1])
con = duckdb.connect()
con.sql("set memory_limit='2GB'; set threads=2")
con.execute(f"""create table o as select trim("Area Name") a, Year::int y, "Standard Occupational Classification" soc,
 lower(trim("Wage Type")) w, "Number of Employed"::double n, "Mean Wage"::double mean,
 "50th Percentile (Median) Wage"::double med, "90th Percentile Wage"::double p90
 from read_csv('{raw}/ca-oews.csv', all_varchar=true)""")
one = lambda q: con.sql(q).fetchall()[0][0]
api = {s["seriesID"]: s["data"] for s in json.loads((raw / "api-oews.json").read_text())["Results"]["series"]}
bls = lambda sid: float(api[sid][0]["value"])
hourly = "w='hourly wage'"
LA, OC = "Los Angeles-Long Beach-Glendale MD", "Anaheim-Santa Ana-Irvine MD"
emp = lambda a, soc: int(one(f"select n from o where a='{a}' and y=2026 and {hourly} and soc='{soc}'"))

out = {"rows": one("select count(*) from o"), "years": one("select count(distinct y) from o")}
# Totals, groups and two wage units in one column
out["ca_2026_sum_every_row"] = int(one("select sum(n) from o where a='California' and y=2026"))
out["ca_2026_total_row"] = emp("California", "000000")
out["bls_ca_total_2025"] = int(bls("OEUS060000000000000000001"))

# State file aged to 2026 Q1 against BLS May 2025
us = bls("OEUN000000000000029114103")
out["rn_us_mean_hourly"] = us
out["rn_ca_bls_mean_hourly"] = bls("OEUS060000000000029114103")
out["rn_ca_edd_2026_mean_hourly"] = one(f"select mean from o where a='California' and y=2026 and {hourly} and soc='291141'")
out["rn_ca_edd_2026_jobs"] = emp("California", "291141")
out["rn_ca_bls_jobs"] = int(bls("OEUS060000000000029114101"))
out["rn_ca_premium_mixed_pct"] = round((out["rn_ca_edd_2026_mean_hourly"] / us - 1) * 100, 1)
out["rn_ca_premium_bls_pct"] = round((out["rn_ca_bls_mean_hourly"] / us - 1) * 100, 1)

# Zeros standing in for wages that were not published
base = f"from o where a='California' and y=2017 and {hourly}"
out["ca_2017_median_under_10_with_zeros"] = one(f"select count(*) {base} and med<10")
out["ca_2017_median_under_10"] = one(f"select count(*) {base} and med<10 and med>0")
out["ca_2017_max_p90"] = one(f"select max(p90) {base}")
out["zero_medians_2009_2017"] = one(f"select count(*) from o where {hourly} and med=0 and y<=2017")
out["zero_medians_2018_2026"] = one(f"select count(*) from o where {hourly} and med=0 and y>=2018")
out["blank_medians_2026"] = one(f"select count(*) from o where {hourly} and med is null and y=2026")

# Software developers across the 2022 occupation split
n = lambda y, soc: one(f"select n from o where a='California' and y={y} and {hourly} and soc='{soc}'")
d21, d22, q22 = n(2021, "151256"), n(2022, "151252"), n(2022, "151253")
out["dev_2021_combined"], out["dev_2022_only"], out["dev_2022_with_qa"] = int(d21), int(d22), int(d22 + q22)
out["dev_change_naive_pct"] = round((d22 / d21 - 1) * 100, 1)
out["dev_change_like_for_like_pct"] = round(((d22 + q22) / d21 - 1) * 100, 1)

# Los Angeles metro (BLS) against the county-sized division (state)
out["rn_la_metro_bls"] = int(bls("OEUM003108000000029114101"))
out["rn_la_division"] = emp(LA, "291141")
out["rn_oc_division"] = emp(OC, "291141")
out["all_la_metro_bls"] = int(bls("OEUM003108000000000000001"))
out["all_la_plus_oc_divisions"] = emp(LA, "000000") + emp(OC, "000000")

# New York: what "experienced wage" averages
rows = list(csv.DictReader(open(raw / "ny-oews.csv")))
full = [r for r in rows if r["mean"] and r["entry_wage"] and r["experienced_wage"]]
ok = sum(abs(float(r["entry_wage"]) / 3 + float(r["experienced_wage"]) * 2 / 3 - float(r["mean"])) <= 1 for r in full)
out["ny_rows"], out["ny_rows_with_all_three"], out["ny_rows_two_thirds_identity"] = len(rows), len(full), ok
out["ny_blank_employment"] = sum(not r["employment"] for r in rows)
print(json.dumps(out, indent=1))
