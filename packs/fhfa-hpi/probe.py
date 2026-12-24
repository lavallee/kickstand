#!/usr/bin/env python3
"""Measure FHFA HPI traps on the real master file. Usage: probe.py RAW_DIR"""
import csv, html, json, re, sys
from pathlib import Path
import openpyxl

raw = Path(sys.argv[1])
v, meta, rows, header, notes_thin, rse, sa_blank_at, seen, upt = {}, {}, 0, None, 0, 0, 0, set(), set()
with open(raw / "hpi_master.csv", encoding="utf-8", newline="") as f:
    rd = csv.DictReader(f)
    header = rd.fieldnames
    for r in rd:
        rows += 1
        seen.add((r["hpi_type"], r["hpi_flavor"], r["frequency"], r["level"], r["place_id"], r["yr"], r["period"]))
        upt.add((r["place_id"], r["yr"], r["period"]))
        notes_thin += "Fewer than 1,000" in (r["note"] or "")
        rse += bool((r["rstderr"] or "").strip())
        if r["hpi_type"] != "traditional":
            continue
        sa_blank_at += r["hpi_flavor"] == "all-transactions" and not r["index_sa"]
        k = (r["hpi_flavor"], r["frequency"], r["place_id"], int(r["yr"]), int(r["period"]))
        v[k] = (r["index_nsa"], r["index_sa"])
        meta[r["place_id"]] = (r["level"], r["place_name"])

PO, AT, ED, Q, M = "purchase-only", "all-transactions", "expanded-data", "quarterly", "monthly"
def g(fl, fr, p, y, q, sa): return float(v[fl, fr, p, y, q][sa])
def yoy(fl, fr, p, q, sa): return (g(fl, fr, p, 2026, q, sa) / g(fl, fr, p, 2025, q, sa) - 1) * 100

o = {"rows": rows, "rows_full_key": len(seen), "rows_place_year_period_only": len(upt)}
o["col_11_name"] = header[10]
o["rstderr_filled_rows"] = rse
o["thin_sample_note_rows"] = notes_thin
o["all_transactions_rows_without_sa"] = sa_blank_at
o["us_po_sa_q3_yoy"] = round(yoy(PO, Q, "USA", 3, 1), 2)
o["us_po_sa_monthly_period3_yoy"] = round(yoy(PO, M, "USA", 3, 1), 2)
o["us_at_q3_yoy"] = round(yoy(AT, Q, "USA", 3, 0), 2)
o["us_ed_sa_q3_yoy"] = round(yoy(ED, Q, "USA", 3, 1), 2)
o["us_po_q2_qoq_nsa"] = round((g(PO, Q, "USA", 2026, 2, 0) / g(PO, Q, "USA", 2026, 1, 0) - 1) * 100, 2)
o["us_po_q2_qoq_sa"] = round((g(PO, Q, "USA", 2026, 2, 1) / g(PO, Q, "USA", 2026, 1, 1) - 1) * 100, 2)
o["us_po_level_q3_nsa"] = g(PO, Q, "USA", 2026, 3, 0)
o["us_at_level_q3"] = g(AT, Q, "USA", 2026, 3, 0)
o["us_at_level_1991q1"] = g(AT, Q, "USA", 1991, 1, 0)
o["us_at_level_q3_rebased_1991q1"] = round(o["us_at_level_q3"] / o["us_at_level_1991q1"] * 100, 2)
o["us_po_q2_yoy_now"] = round(yoy(PO, Q, "USA", 2, 1), 2)
states = [p for p, m in meta.items() if m[0] == "State"]
o["states_up_yoy"] = sum(yoy(PO, Q, p, 3, 1) > 0 for p in states)
for fl, sa, name in ((PO, 1, "po"), (AT, 0, "at")):
    rank = sorted(states, key=lambda p: -g(fl, Q, p, 2026, 3, sa))
    o[f"california_level_{name}"] = g(fl, Q, "CA", 2026, 3, sa)
    o[f"montana_level_{name}"] = g(fl, Q, "MT", 2026, 3, sa)
    o[f"california_level_rank_{name}"] = rank.index("CA") + 1
    o[f"montana_level_rank_{name}"] = rank.index("MT") + 1
metros = [p for p, m in meta.items() if m[0] == "MSA" and (PO, Q, p, 2026, 3) in v]
o["po_metros"] = len(metros)
o["po_metros_up_yoy"] = sum(yoy(PO, Q, p, 3, 1) > 0 for p in metros)
o["po_metros_sign_differs_from_at"] = sum(yoy(PO, Q, p, 3, 1) * yoy(AT, Q, p, 3, 0) < 0 for p in metros)
o["metro_divisions"] = sum("(MSAD)" in m[1] for m in meta.values())
o["dc_division_47764_po_yoy"] = round(yoy(PO, Q, "47764", 3, 1), 2)
o["dc_division_47764_at_yoy"] = round(yoy(AT, Q, "47764", 3, 0), 2)
ws = openpyxl.load_workbook(raw / "hpi_po_multid_metro.xlsx", read_only=True).worksheets[0]
md = {(r[0], r[2], r[3]): r[5] for r in ws.iter_rows(min_row=5, values_only=True) if isinstance(r[0], int)}
o["msas_only_in_side_file"] = len({k[0] for k in md} - {int(p) for p, m in meta.items() if m[0] == "MSA"})
o["dc_msa_47900_po_yoy"] = round((md[47900, 2026, 3] / md[47900, 2025, 3] - 1) * 100, 2)
t = html.unescape(re.sub(r"<[^>]+>", " ", (raw / "release-2026q2.html").read_text(encoding="utf-8")))
o["us_po_q2_yoy_first_published"] = float(re.search(r"house prices rose ([\d.]+) percent between the second quarter of 2025", t).group(1))
print(json.dumps(o, indent=1))
