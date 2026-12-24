"""Measure CMS Open Payments program year 2025 from the published zip. Usage: probe.py raw/packs/cms-open-payments
Streams the 9 GB general file without unpacking it; takes one to three minutes."""
import csv, json, sys, tempfile, zipfile
from pathlib import Path
import duckdb
import pyarrow as pa
import pyarrow.csv as pc

d = Path(sys.argv[1])
pa.set_cpu_count(2)
z = zipfile.ZipFile(d / "PGYR2025_P06302026_06032026.zip")
PROD = [f"Name_of_Drug_or_Biological_or_Device_or_Medical_Supply_{i}" for i in range(1, 6)]
MFR = "Applicable_Manufacturer_or_Applicable_GPO_Making_Payment_"
BASE = {"Record_ID": "rec", "Covered_Recipient_Type": "typ", "Covered_Recipient_Profile_ID": "pid", "Teaching_Hospital_CCN": "ccn",
        "Teaching_Hospital_Name": "hosp", MFR + "ID": "mid", MFR + "Name": "mname", "Total_Amount_of_Payment_USDollars": "amt"}
GEN = BASE | {"Recipient_Zip_Code": "zip", "Nature_of_Payment_or_Transfer_of_Value": "nature"} | {p: f"p{i}" for i, p in enumerate(PROD, 1)}
RES = BASE | {f"Principal_Investigator_{i}_Covered_Recipient_Type": f"pi{i}" for i in range(1, 6)}
OWN = {"Record_ID": "rec", "Physician_Profile_ID": "pid", MFR + "ID": "mid", "Value_of_Interest": "value", "Total_Amount_Invested_USDollars": "invested"}

with tempfile.TemporaryDirectory(dir=d) as tmp:
    c = duckdb.connect(str(Path(tmp) / "op.duckdb"))
    c.execute(f"set memory_limit='2GB'; set threads=2; set temp_directory='{tmp}'")
    for tag, table, cols in (("OWNRSHP", "own", OWN), ("RSRCH", "res", RES), ("GNRL", "gen", GEN)):
        with z.open(f"OP_DTL_{tag}_PGYR2025_P06302026_06032026.csv") as f:
            rd = pc.open_csv(f, read_options=pc.ReadOptions(block_size=16 << 20), parse_options=pc.ParseOptions(newlines_in_values=True),
                             convert_options=pc.ConvertOptions(include_columns=list(cols), column_types={k: pa.string() for k in cols}, strings_can_be_null=False))
            c.register("src", rd)
            sel = ", ".join(f'"{k}"::decimal(18,2) as {v}' if v in ("amt", "value", "invested") else f'"{k}" as {v}' for k, v in cols.items())
            c.execute(f"create table {table} as select {sel} from src")
            c.unregister("src")
    one = lambda q: [float(x) if not isinstance(x, (int, str)) else x for x in c.execute(q).fetchone()]
    PHYS, NPP = "'Covered Recipient Physician'", "'Covered Recipient Non-Physician Practitioner'"
    o = {}
    o["rows"], o["distinct_record_ids_general"], o["general_usd"] = one("select count(*), count(distinct rec), sum(amt) from gen")
    o["research_rows"], o["research_usd"] = one("select count(*), sum(amt) from res")
    o["ownership_rows"], o["ownership_value_usd"], o["ownership_invested_usd"] = one("select count(*), sum(value), sum(invested) from own")
    o["all_records"] = o["rows"] + o["research_rows"] + o["ownership_rows"]
    o["all_three_usd"], o["general_plus_research_usd"] = one(
        "select g+r+w, g+r from (select (select sum(amt) from gen) g, (select sum(amt) from res) r, (select sum(value) from own) w)")
    o["companies"] = one("select count(distinct mid) from (select mid from gen union all select mid from res union all select mid from own)")[0]
    o["physicians"] = one(f"select count(distinct pid) from (select pid from gen where typ={PHYS} union all select pid from res where typ={PHYS} union all select pid from own) where pid<>''")[0]
    o["non_physician_practitioners"] = one(f"select count(distinct pid) from (select pid from gen where typ={NPP} union all select pid from res where typ={NPP}) where pid<>''")[0]
    o["teaching_hospitals"] = one("select count(distinct ccn) from (select ccn from gen union all select ccn from res) where ccn<>''")[0]
    # who received general payments
    o["general_physician_usd"], o["general_npp_usd"], o["general_hospital_usd"] = one(
        f"select sum(amt) filter (typ={PHYS}), sum(amt) filter (typ={NPP}), sum(amt) filter (typ='Covered Recipient Teaching Hospital') from gen")
    o["penn_hospital_royalties_usd"] = one("select sum(amt) from gen where ccn='390111' and nature='Royalty or License'")[0]
    # research money that names a physician
    anypi = " or ".join(f"pi{i}={PHYS}" for i in range(1, 6))
    o["research_physician_recipient_usd"], o["research_physician_recipient_or_pi_usd"] = one(
        f"select sum(amt) filter (typ={PHYS}), sum(amt) filter (typ={PHYS} or {anypi}) from res")
    # of that, money whose recipient was not a physician: almost all institutions
    o["research_physician_pi_paid_to_others_usd"], o["research_physician_pi_paid_to_hospital_or_entity_usd"] = one(
        f"select sum(amt) filter (typ<>{PHYS}), sum(amt) filter (typ in ('Covered Recipient Teaching Hospital','Non-covered Recipient Entity')) from res where {anypi}")
    o["research_rows_two_or_more_physician_pis_usd"] = one(
        "select sum(amt) from res where " + " + ".join(f"(coalesce(pi{i},'')={PHYS})::int" for i in range(1, 6)) + " > 1")[0]
    # product slots
    slots = " or ".join(f"upper(p{i})='RYBELSUS'" for i in range(1, 6))
    o["rybelsus_slot1_usd"], o["rybelsus_any_slot_usd"], o["rybelsus_slot1_rows"], o["rybelsus_any_slot_rows"], o["rybelsus_uppercase_match_rows"] = one(
        f"select sum(amt) filter (upper(p1)='RYBELSUS'), sum(amt) filter ({slots}), count(*) filter (upper(p1)='RYBELSUS'), count(*) filter ({slots}), count(*) filter ({slots.replace('upper', '')}) from gen")
    named = " + ".join(f"(p{i}<>'')::int" for i in range(1, 6))
    o["product_usd_counted_per_product"], o["product_usd_counted_once"], o["rows_two_or_more_products"] = one(
        f"select sum(amt*n), sum(amt) filter (n>0), count(*) filter (n>1) from (select amt, {named} n from gen)")
    # names against identifiers
    o["dana_farber_one_spelling_usd"], o["dana_farber_ccn_usd"], o["dana_farber_spellings"] = one(
        "select sum(amt) filter (hosp='Dana-Farber Cancer Institute'), sum(amt), count(distinct hosp) from gen where ccn='220162'")
    o["good_samaritan_ccns"] = one("select count(distinct ccn) from gen where upper(hosp)='GOOD SAMARITAN HOSPITAL'")[0]
    o["novo_nordisk_inc_usd"], o["novo_nordisk_all_usd"], o["novo_nordisk_company_ids"] = one(
        "select sum(amt) filter (mname='Novo Nordisk Inc'), sum(amt), count(distinct mid) from gen where mname ilike 'novo nordisk%'")
    # ZIP
    o["zip_77030_exact_usd"], o["zip_77030_prefix_usd"], o["zip_plus4_rows"] = one(
        "select sum(amt) filter (zip='77030'), sum(amt) filter (zip[1:5]='77030'), count(*) filter (length(zip)=10) from gen")
    c.close()
print(json.dumps(o, indent=1))
