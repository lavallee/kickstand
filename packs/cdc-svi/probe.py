"""Measure CDC/ATSDR SVI 2022 (and 2020) CSV files. Usage: probe.py raw/packs/cdc-svi"""
import json, sys
from pathlib import Path
import duckdb

d = Path(sys.argv[1])
c = duckdb.connect()
c.execute("set memory_limit='2GB'; set threads=2")
files = {"us22": "SVI_2022_US.csv", "cty22": "SVI_2022_US_county.csv", "tx22": "Texas.csv",
         "pr22": "PuertoRico.csv", "cty20": "SVI_2020_US_county.csv"}
for name, f in files.items():
    path = str(d / f).replace("'", "''")
    c.execute(f"create view {name} as select * from read_csv('{path}', header=true, "
              "types={'ST':'VARCHAR','STCNTY':'VARCHAR','FIPS':'VARCHAR'})")
one = lambda q: c.execute(q).fetchone()
o = {}
o["rows"], o["population_us"], o["unranked_tracts"], o["zero_pop_us"] = one(
    "select count(*), sum(E_TOTPOP), count(*) filter (RPL_THEMES=-999), count(*) filter (E_TOTPOP=0) from us22")
o["county_rows"], o["county_population"] = one("select count(*), sum(E_TOTPOP) from cty22")
o["puerto_rico_rows"], o["puerto_rico_population"], zpr = one(
    "select count(*), sum(E_TOTPOP), count(*) filter (E_TOTPOP=0) from pr22")
o["zero_pop_us_and_pr"] = o["zero_pop_us"] + zpr
o["population_us_and_pr"] = o["population_us"] + o["puerto_rico_population"]
# sentinel
o["low_quarter_with_sentinel"], o["low_quarter_clean"] = one(
    "select count(*) filter (RPL_THEMES<=0.25), count(*) filter (RPL_THEMES between 0 and 0.25) from us22")
o["michigan_mean_with_sentinel"], o["michigan_mean_clean"] = one(
    "select round(avg(RPL_THEMES),4), round(avg(RPL_THEMES) filter (RPL_THEMES>=0),4) from us22 where ST='26'")
o["population_in_unranked_tracts"] = one("select sum(E_TOTPOP) from us22 where RPL_THEMES=-999")[0]
# national rank against state rank
o["texas_top_quarter_us_file"], o["texas_top_quarter_state_file"], o["texas_tracts"] = one(
    "select count(*) filter (a.RPL_THEMES>=0.75), count(*) filter (b.RPL_THEMES>=0.75), count(*) from us22 a join tx22 b using (FIPS)")
# editions
j = "from cty22 a join cty20 b using (FIPS)"
o["counties_poverty_rank_rose"], o["counties_poverty_share_rose"], o["counties_matched_2020_2022"], o["population_matched_2020_2022"] = one(
    f"select count(*) filter (a.EPL_POV150>b.EPL_POV150), count(*) filter (a.EP_POV150>b.EP_POV150), count(*), sum(a.E_TOTPOP) {j}")
o["counties_rank_rose_share_did_not"] = one(f"select count(*) {j} where a.EPL_POV150>b.EPL_POV150 and a.EP_POV150<=b.EP_POV150")[0]
o["mean_county_rank_2020"] = one("select round(avg(RPL_THEMES),4) from cty20")[0]
o["mean_county_rank_2022"] = one("select round(avg(RPL_THEMES),4) from cty22")[0]
o["connecticut_counties_2020"] = one("select count(*) from cty20 where ST='09'")[0]
o["connecticut_regions_2022"], o["connecticut_population"] = one("select count(*), sum(E_TOTPOP) from cty22 where ST='09'")
# tract ranks averaged to county against the county file
o["counties_top_quarter_from_tract_mean"], o["counties_top_quarter_county_file"] = one(
    "with t as (select STCNTY f, avg(RPL_THEMES) m from us22 where RPL_THEMES>=0 group by 1) "
    "select count(*) filter (m>=0.75), count(*) filter (RPL_THEMES>=0.75) from cty22 left join t on f=FIPS")
o["harris_county_tract_mean"] = one("select round(avg(RPL_THEMES),4) from us22 where STCNTY='48201' and RPL_THEMES>=0")[0]
o["harris_county_county_file"] = one("select RPL_THEMES from cty22 where FIPS='48201'")[0]
# area rank against people
o["people_in_top_quarter_tracts"], o["poor_in_top_quarter_tracts"], o["poor_us"] = one(
    "select sum(E_TOTPOP) filter (RPL_THEMES>=0.75), sum(E_POV150) filter (RPL_THEMES>=0.75), sum(E_POV150) from us22")
# flags
o["tracts_any_flag"], o["tracts_top_tenth_overall"] = one(
    "select count(*) filter (F_TOTAL>0), count(*) filter (RPL_THEMES>=0.9) from us22")
# which denominator the published MP_CROWD uses (mean absolute gap, percentage points)
m = "avg(abs(MP_CROWD-100*sqrt(greatest(M_CROWD^2-(E_CROWD/{0})^2*M_{1}^2,0))/{0}))"
o["mp_crowd_gap_occupied"], o["mp_crowd_gap_all_units"] = one(
    f"select round({m.format('E_HH','HH')},3), round({m.format('E_HU','HU')},3) from cty22")
print(json.dumps(o, indent=1))
