#!/usr/bin/env python3
"""Measure Consumer Complaint Database traps on the full export. Usage: probe.py RAW_DIR
One streaming pass over the 6 GB CSV inside the zip, reading only eight columns."""
import csv, json, sys, zipfile
from collections import Counter
from pathlib import Path
import pyarrow as pa, pyarrow.compute as pc, pyarrow.csv as pv

raw = Path(sys.argv[1])
c = Counter()
F = ["Date received", "Product", "Sub-product", "Company", "State", "ZIP code", "Company response to consumer", "Timely response?"]

def batches(f, cols):
    """Stream only the needed columns, as text, from an open CSV."""
    return pv.open_csv(f, read_options=pv.ReadOptions(block_size=1 << 24), parse_options=pv.ParseOptions(newlines_in_values=True),
                       convert_options=pv.ConvertOptions(include_columns=cols, column_types={k: pa.string() for k in cols}, strings_can_be_null=False))

def tally(tag, *cols):
    """Add this batch's row counts for each combination of cols."""
    t = pa.table(list(cols), names=[str(i) for i in range(len(cols))])
    g = t.group_by(t.column_names).aggregate([([], "count_all")])
    n = g.column("count_all").to_pylist()
    for k, m in zip(zip(*(g.column(x).to_pylist() for x in t.column_names)), n): c[(tag, *k)] += m

last = ""
with zipfile.ZipFile(raw / "complaints.csv.zip") as z:
    with z.open("complaints.csv") as f: head = next(csv.reader([f.readline().decode("utf-8")]))
    with z.open("complaints.csv") as f:
        for b in batches(f, F):
            d, p, sub, co, st, zp, resp, tm = b.columns
            yr = pc.utf8_slice_codeunits(d, 0, 4)
            zk = pc.case_when(pc.make_struct(pc.match_substring_regex(zp, "^[0-9]{5}$"), pc.equal(zp, "XXXXX"), pc.match_substring_regex(zp, "^...XX$"), pc.equal(zp, "")),
                              "full", "xxxxx", "three", "blank", "other")
            last = max(last, pc.max(d).as_py())
            tally("y", yr, p, resp); tally("co", co); tally("z", zk); tally("t", resp, tm); tally("sub", p, sub)
            m = pc.equal(yr, "2024"); tally("st24", st.filter(m), zk.filter(m))
            m = pc.greater_equal(d, "2026-10-05"); tally("day", d.filter(m))
days = lambda a, b: sum(n for k, n in c.items() if k[0] == "day" and a <= k[1] <= b)

def y(year=None, prod=None, resp=None):
    return sum(n for k, n in c.items() if k[0] == "y" and (year is None or k[1] == year)
               and (prod is None or prod(k[2])) and (resp is None or resp(k[3])))
cr = lambda p: p.startswith("Credit reporting")
not_cr = lambda p: not cr(p)
latest = lambda p: p == "Credit reporting or other personal consumer reports"
money = lambda x: x == "Closed with monetary relief"
o = {"rows": y(), "columns": len(head), "newest_date_received": last,
     "narrative_columns": sum("narrative" in h.lower() for h in head)}
o["credit_reporting_all_labels"] = y(prod=cr)
o["credit_reporting_share_pct"] = round(100 * y(prod=cr) / y(), 1)
for yr in ("2021", "2023", "2024", "2025", "2026"):
    o["complaints_" + yr], o["credit_reporting_" + yr] = y(yr), y(yr, cr)
o["credit_reporting_2023_current_label_only"] = y("2023", latest)
o["not_credit_reporting_2021"], o["not_credit_reporting_2025"] = y("2021", not_cr), y("2025", not_cr)
o["growth_2021_2025_all_x"] = round(y("2025") / y("2021"), 1)
o["growth_2021_2025_without_credit_reporting_x"] = round(y("2025", not_cr) / y("2021", not_cr), 1)
o["monetary_relief_pct_2025_all"] = round(100 * y("2025", None, money) / y("2025"), 2)
o["monetary_relief_pct_2025_without_credit_reporting"] = round(100 * y("2025", not_cr, money) / y("2025", not_cr), 2)
o["closed_with_explanation_or_relief_2025"] = y("2025", None, lambda x: x in ("Closed with explanation", "Closed with monetary relief", "Closed with non-monetary relief"))
o["untimely_2025"] = y("2025", None, lambda x: x == "Untimely response")
o["three_bureaus"] = sum(c["co", n] for n in ("EQUIFAX, INC.", "Experian Information Solutions Inc.", "TRANSUNION INTERMEDIATE HOLDINGS, INC."))
o["three_bureaus_share_pct"] = round(100 * o["three_bureaus"] / o["rows"], 1)
o["truist_name_only"] = c["co", "TRUIST FINANCIAL CORPORATION"]
o["suntrust_name"], o["bbt_name"] = c["co", "SUNTRUST BANKS, INC."], c["co", "BB&T CORPORATION"]
o["truist_with_predecessors"] = o["truist_name_only"] + o["suntrust_name"] + o["bbt_name"]
o["nationstar_name"], o["mr_cooper_name"] = c["co", "NATIONSTAR MORTGAGE LLC"], c["co", "Mr. Cooper Group Inc."]
for k in ("full", "three", "xxxxx", "blank", "other"): o["zip_" + k] = c["z", k]
for s in ("ME", "WV"):
    o[f"{s.lower()}_2024_all"] = sum(n for k, n in c.items() if k[:2] == ("st24", s))
    o[f"{s.lower()}_2024_full_zip"] = c["st24", s, "full"]
o["in_progress"] = c["t", "In progress", "Yes"] + c["t", "In progress", "No"]
o["in_progress_marked_timely"] = c["t", "In progress", "Yes"]
nm = lambda x: x == "Closed with non-monetary relief"
o["non_monetary_relief_pct_2026_all_rows"] = round(100 * y("2026", None, nm) / y("2026"), 1)
o["non_monetary_relief_pct_2026_finished_only"] = round(100 * y("2026", None, nm) / y("2026", None, lambda x: x != "In progress"), 1)
o["week_of_oct_5_2026"], o["week_of_dec_14_2026"] = days("2026-10-05", "2026-10-11"), days("2026-12-14", "2026-12-20")
o["credit_repair_under_2017_2023_label"] = c["sub", "Credit reporting, credit repair services, or other personal consumer reports", "Credit repair services"]
# The CFPB's separate archive of older records, one part: complaints received November and December 2024.
N, o["archive_nov_dec_2024_rows"], o["archive_nov_dec_2024_with_narrative"] = "Consumer complaint narrative", 0, 0
with zipfile.ZipFile(raw / "CCDB_Export_8_November_2024_through_December_2024.zip") as z, z.open("CCDB_Export_8_November_2024_through_December_2024.csv") as f:
    for b in batches(f, [N]):
        o["archive_nov_dec_2024_rows"] += len(b)
        o["archive_nov_dec_2024_with_narrative"] += pc.sum(pc.not_equal(pc.utf8_trim_whitespace(b.column(0)), "")).as_py()
o["narratives_in_current_file"] = 0 if not o["narrative_columns"] else "column present: recount"
print(json.dumps(o, indent=1))
