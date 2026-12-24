"""SDWIS via ECHO. Expects SDWA_latest_downloads.zip and the four CSVs named in USED unzipped in csv/."""
import csv, json, sys, zipfile
from pathlib import Path
import duckdb

R = Path(sys.argv[1])
D = R / "csv"
USED = ("SDWA_PUB_WATER_SYSTEMS.csv", "SDWA_VIOLATIONS_ENFORCEMENT.csv", "SDWA_GEOGRAPHIC_AREAS.csv", "SDWA_FACILITIES.csv")
for i in map(zipfile.ZipFile(R / "SDWA_latest_downloads.zip").getinfo, USED):
    assert (D / i.filename).stat().st_size == i.file_size, i.filename
c = duckdb.connect()
c.execute(f"set memory_limit='2GB'; set threads=2; set preserve_insertion_order=false; set temp_directory='{R.parents[1]}/tmp/duck-sdwis'")
read = lambda f: f"read_csv('{D}/{f}.csv', all_varchar=true, header=true, quote='\"', escape='\"')"
day = lambda x: f"try_strptime({x},'%m/%d/%Y')::date"
c.execute(f"""create table p as select PWSID, SUBMISSIONYEARQUARTER q, PWS_ACTIVITY_CODE act, PWS_TYPE_CODE typ, POPULATION_SERVED_COUNT::bigint pop,
  PRIMACY_AGENCY_CODE pa, STATE_CODE st, {day('PWS_DEACTIVATION_DATE')} deact, {day('FIRST_REPORTED_DATE')} first from {read('SDWA_PUB_WATER_SYSTEMS')}""")
c.execute(f"""create table u as select PWSID, VIOLATION_ID vid, min({day('NON_COMPL_PER_BEGIN_DATE')}) b, max({day('NON_COMPL_PER_END_DATE')}) e,
  max(IS_HEALTH_BASED_IND) hb, max(VIOLATION_STATUS) status, min({day('VIOL_FIRST_REPORTED_DATE')}) fr, count(*) n
  from {read('SDWA_VIOLATIONS_ENFORCEMENT')} group by 1,2""")
one = lambda sql: c.execute(sql).fetchone()[0]
out = {"edition": one("select max(q) from p"), "rows": one("select count(*) from p")}
out["active_systems"] = one("select count(*) from p where act='A'")
out["active_community"] = one("select count(*) from p where act='A' and typ='CWS'")
out["pop_all_listed"] = one("select sum(pop)::bigint from p")
out["pop_active_all_types"] = one("select sum(pop)::bigint from p where act='A'")
out["pop_active_community"] = one("select sum(pop)::bigint from p where act='A' and typ='CWS'")
out["largest_inactive_or_nonpublic_pop"] = one("select max(pop) from p where act<>'A'")

out["violation_file_rows"] = one("select sum(n)::bigint from u")
out["rows_with_no_violation"] = one("select sum(n)::bigint from u where vid is null")
c.execute("delete from u where vid is null")
out["violations_by_violation_id_alone"] = one("select count(distinct vid) from u")
out["violations_by_pwsid_and_violation_id"] = one("select count(*) from u")
out["violations_health_based"] = one("select count(*) from u where hb='Y'")
out["most_rows_for_one_violation"] = one("select max(n) from u")

# Active at some point in 2023; out of compliance on at least one day of 2023.
act = "(p.act='A' or p.deact>='2023-01-01')"
out["systems_active_in_2023"] = one(f"select count(*) from p where {act} and first<'2024-01-01'")
c.execute(f"create table v as select u.* from u join p using(PWSID) where u.b<='2023-12-31' and (u.e is null or u.e>='2023-01-01') and {act}")
out["violation_rows_2023"] = one("select sum(n)::bigint from v")
out["violations_2023"] = one("select count(*) from v")
out["systems_any_violation_2023"] = one("select count(distinct PWSID) from v")
out["systems_health_violation_2023"] = one("select count(distinct PWSID) from v where hb='Y'")

out["systems_any_violation_2023_not_archived"] = one("select count(distinct PWSID) from v where status<>'Archived'")
out["systems_health_violation_2023_not_archived"] = one("select count(distinct PWSID) from v where hb='Y' and status<>'Archived'")
# How much of the gap to EPA's 2023 report could be records that reached EPA later (report data date not stated by EPA).
out["systems_any_violation_2023_reported_by_2024_03"] = one("select count(distinct PWSID) from v where fr<='2024-03-31'")
out["systems_health_violation_2023_reported_by_2024_03"] = one("select count(distinct PWSID) from v where hb='Y' and fr<='2024-03-31'")
out["ma_community_pop"] = one("select sum(pop)::bigint from p where act='A' and typ='CWS' and pa='MA'")
out["ma_community_pop_without_sellers"] = one(f"""select sum(pop)::bigint from p where act='A' and typ='CWS' and pa='MA' and PWSID not in
  (select SELLER_PWSID from {read('SDWA_FACILITIES')} where SELLER_PWSID is not null and FACILITY_ACTIVITY_CODE='A')""")
out["ma_mwra_pop"] = one("select pop from p where PWSID='MA6000000'")
out["ma_boston_pop"] = one("select pop from p where PWSID='MA3035000'")
with open(R / "NST-EST2025-ALLDATA.csv", encoding="latin-1") as f:
    out["ma_residents_2025"] = next(int(r["POPESTIMATE2025"]) for r in csv.DictReader(f) if r["NAME"] == "Massachusetts")

c.execute(f"create table g as select distinct PWSID, COUNTY_SERVED county from {read('SDWA_GEOGRAPHIC_AREAS')} where AREA_TYPE_CODE='CN' and COUNTY_SERVED is not null")
c.execute(f"create table f as select distinct PWSID from {read('SDWA_FACILITIES')} where SELLER_PWSID='MA6000000' and FACILITY_ACTIVITY_CODE='A'")
out["mwra_counties_listed"] = one("select count(distinct county) from g where PWSID='MA6000000'")
out["mwra_customer_systems"] = one("select count(*) from f join p using(PWSID) where act='A'")
out["mwra_customer_counties"] = one("select count(distinct county) from f join p using(PWSID) join g using(PWSID) where act='A'")
out["active_community_with_county"] = one("select count(distinct PWSID) from g join p using(PWSID) where act='A' and typ='CWS'")
out["active_community_with_2plus_counties"] = one("select count(*) from (select PWSID from g join p using(PWSID) where act='A' and typ='CWS' group by 1 having count(*)>1)")
out["active_mailing_address_ca"] = one("select count(*) from p where act='A' and st='CA'")
out["active_regulated_by_ca"] = one("select count(*) from p where act='A' and pa='CA'")
out["active_id_starts_ca"] = one("select count(*) from p where act='A' and left(PWSID,2)='CA'")
out["active_mailing_ca_region9_tribal"] = one("select count(*) from p where act='A' and st='CA' and pa='09'")
print(json.dumps(out, indent=1))
