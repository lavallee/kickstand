"""OpenFEMA Disaster Declarations Summaries v2: one row per declaration and designated area."""
import json, sys
from pathlib import Path
import duckdb

R = Path(sys.argv[1])
c = duckdb.connect()
c.execute("set memory_limit='1GB'; set threads=2")
c.execute(f"""create table d as select disasterNumber n, declarationType t, substr(declarationDate,1,4)::int y, substr(declarationDate,1,10)::date dt,
  fyDeclared::int fy, state, fipsCountyCode cc, designatedArea area, incidentType it, declarationTitle title, incidentId iid,
  ihProgramDeclared ih, iaProgramDeclared ia from read_csv('{R}/DisasterDeclarationsSummaries.csv', all_varchar=true)""")
one = lambda where, what="count(distinct n)": c.execute(f"select {what} from d where {where}").fetchone()[0]
out = {"rows": one("true", "count(*)"), "declarations": one("true")}
page = json.loads((R / "default.json").read_text())["DisasterDeclarationsSummaries"]
out["rows_from_plain_api_call"] = len(page)
out["api_total_with_count_true"] = json.loads((R / "count.json").read_text())["metadata"]["count"]
out["count_reported_without_count_true"] = json.loads((R / "default.json").read_text())["metadata"]["count"]
out["major_disaster_rows_2024"] = one("t='DR' and y=2024", "count(*)")
out["major_disasters_2024"] = one("t='DR' and y=2024")
out["major_disasters_fy2024"] = one("t='DR' and fy=2024")
for t in ("EM", "FM"):
    out[f"{t}_declarations_2024"] = one(f"t='{t}' and y=2024")
out["all_declarations_2024"] = one("y=2024")
stafford = "y=2020 and t in ('DR','EM')"
out["dr_em_2020"] = one(stafford)
out["dr_em_2020_without_covid"] = one(stafford + " and it<>'Biological'")
out["covid_major_disasters"] = one("t='DR' and it='Biological'")
out["covid_major_disasters_to_2021_03_25"] = one("t='DR' and it='Biological' and dt<='2021-03-25'")
out["covid_emergencies"] = one("t='EM' and it='Biological'")
out["major_disasters_per_year_fy2015_2024"] = one("t='DR' and fy between 2015 and 2024") / 10
ca = "t='DR' and state='CA' and y>=2000"
out["ca_major_disasters_since_2000"] = one(ca)
out["ca_major_disasters_since_2000_county_rows_only"] = one(ca + " and cc<>'000'")
out["rows_code_000"] = one("cc='000'", "count(*)")
out["rows_code_000_statewide"] = one("cc='000' and area='Statewide'", "count(*)")
out["rows_code_000_not_statewide"] = one("cc='000' and area<>'Statewide'", "count(*)")
out["individual_help_fy2015_2024_ia_flag_only"] = one("t='DR' and fy between 2015 and 2024 and ia='1'")
out["individual_help_fy2015_2024_either_flag"] = one("t='DR' and fy between 2015 and 2024 and (ia='1' or ih='1')")
out["individual_help_fy2015_2024_either_flag_covid"] = one("t='DR' and fy between 2015 and 2024 and (ia='1' or ih='1') and it='Biological'")
out["individual_help_all_years_ih_flag_only"] = one("t='DR' and ih='1'")
out["individual_help_all_years_either_flag"] = one("t='DR' and (ia='1' or ih='1')")
out["last_major_disaster_with_ia_flag"] = str(one("t='DR' and ia='1'", "max(dt)"))
out["first_major_disaster_with_ih_flag"] = str(one("t='DR' and ih='1'", "min(dt)"))
out["helene_title_hurricane_helene"] = one("y=2024 and title ilike '%hurricane helene%'")
helene = c.execute("select distinct iid from d where y=2024 and title ilike '%helene%'").fetchall()
out["helene_incident_ids"] = len(helene)
out["helene_declarations_by_incident_id"] = one("iid in ('" + "','".join(x[0] for x in helene) + "')")
print(json.dumps(out, indent=1))
