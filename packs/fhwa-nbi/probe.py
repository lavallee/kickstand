"""Measure National Bridge Inventory traps on the 2025 NTAD CSV. argv[1] = raw/packs/fhwa-nbi"""
import json, sys
from pathlib import Path
import duckdb

c = duckdb.connect()
c.execute("set memory_limit='2GB'; set threads=2; set preserve_insertion_order=false")
c.execute("create table n as select * from read_csv(?, all_varchar=true, header=true)", [str(Path(sys.argv[1]) / "nbi_ntad_2025.csv")])
one = lambda s: c.execute("select " + s).fetchone()[0]
count = lambda w: one(f"count(*) from n where {w}")
low = "least(" + ",".join(f"try_cast({x} as int)" for x in ("DECK_COND_058", "SUPERSTRUCTURE_COND_059", "SUBSTRUCTURE_COND_060")) + ")"  # ignores N
culv = "try_cast(CULVERT_COND_062 as int)"
poor = f"least({low},{culv})<=4"
nhs = "HIGHWAY_SYSTEM_104='1'"
o = {"rows": count("true")}
o["states"] = one("count(distinct STATE_CODE_001) from n")
o["under_route_records"] = count("RECORD_TYPE_005A<>'1'")
o["not_nbis_length"] = count("BRIDGE_LEN_IND_112<>'Y'")
o["culverts"] = count("CULVERT_COND_062<>'N'")
o["poor_file_column"] = count("BRIDGE_CONDITION='P'")
o["poor_without_culvert_item"] = count(f"{low}<=4")
o["poor_with_culvert_item"] = count(poor)
o["poor_pre_2018_rule"] = count(f"{poor} or try_cast(STRUCTURAL_EVAL_067 as int)<=2 or try_cast(WATERWAY_EVAL_071 as int)<=2")
o["poor_closed"] = count("BRIDGE_CONDITION='P' and OPEN_CLOSED_POSTED_041='K'")
o["poor_open_no_restriction"] = count("BRIDGE_CONDITION='P' and OPEN_CLOSED_POSTED_041='A'")
o["closed_all"] = count("OPEN_CLOSED_POSTED_041='K'")
for k, w in (("all", "true"), ("nhs", nhs)):
    o[f"bridges_{k}"] = count(w)
    o[f"poor_{k}"] = count(f"{w} and BRIDGE_CONDITION='P'")
    o[f"poor_pct_by_count_{k}"] = round(100 * o[f"poor_{k}"] / o[f"bridges_{k}"], 2)
    o[f"poor_pct_by_deck_area_{k}"] = round(one(f"100*sum(DECK_AREA::decimal(18,4)) filter(where BRIDGE_CONDITION='P')/sum(DECK_AREA::decimal(18,4)) from n where {w}"), 2)
o["distinct_structure_number"] = one("count(distinct STRUCTURE_NUMBER_008) from n")
o["distinct_state_and_structure_number"] = one("count(distinct STATE_CODE_001||'|'||STRUCTURE_NUMBER_008) from n")
o["iowa_poor_all_owners"] = count("STATE_CODE_001='19' and BRIDGE_CONDITION='P'")
o["iowa_poor_state_highway_agency_owned"] = count("STATE_CODE_001='19' and BRIDGE_CONDITION='P' and OWNER_022='01'")
o["iowa_poor_county_owned"] = count("STATE_CODE_001='19' and BRIDGE_CONDITION='P' and OWNER_022='02'")
o["inspected_in_2025"] = count("right(DATE_OF_INSPECT_090,2)='25'")
o["inspected_in_2024"] = count("right(DATE_OF_INSPECT_090,2)='24'")
o["inspected_2023_or_earlier"] = count("try_cast(right(DATE_OF_INSPECT_090,2) as int) between 0 and 23 or right(DATE_OF_INSPECT_090,2) between '90' and '99'")
o["inspection_date_after_2025"] = count("right(DATE_OF_INSPECT_090,2) in ('26','27')")
o["no_usable_coordinates"] = count("coalesce(LATDD::double,0)=0")
# packed degrees-minutes-seconds read as if it were decimal degrees, distance to the file's own decimal coordinates
km = lambda la, lo: f"111.195*sqrt((LATDD::double-({la}))**2+((LONGDD::double+({lo}))*cos(radians(LATDD::double)))**2)"
ok = "from n where LATDD::double<>0 and length(LAT_016)=8 and length(LONG_017)=9"
bad = km("LAT_016::double/1e6", "LONG_017::double/1e6")
good = km("left(LAT_016,2)::double+substr(LAT_016,3,2)::double/60+substr(LAT_016,5)::double/360000",
          "left(LONG_017,3)::double+substr(LONG_017,4,2)::double/60+substr(LONG_017,6)::double/360000")
o["median_km_off_packed_as_decimal"] = round(one(f"median({bad}) {ok}"), 1)
o["median_km_off_packed_unpacked"] = round(one(f"median({good}) {ok}"), 1)
o["over_1km_off_when_unpacked"] = one(f"count(*) filter(where {good}>1) {ok}")
print(json.dumps(o, indent=1))
