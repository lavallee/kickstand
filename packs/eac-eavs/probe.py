#!/usr/bin/env python3
"""Measure 2024 EAVS traps on the version 1 and version 2 CSVs. Usage: probe.py RAW_DIR"""
import csv, io, json, sys, zipfile
from collections import defaultdict
from pathlib import Path

raw = Path(sys.argv[1])
def rd(name):
    with zipfile.ZipFile(raw / name) as z:
        n = next(x for x in z.namelist() if x.endswith(".csv"))
        return list(csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", newline="")))
v2, v1 = rd("2024_EAVS_for_Public_Release_nolabel_V2_csv.zip"), rd("2024_EAVS_for_Public_Release_nolabel_V1_csv.zip")
num = lambda s: float(s) if s.strip() else None
def asis(rows, col): return int(sum(num(r[col]) or 0 for r in rows))
def total(rows, col): return int(sum(x for r in rows if (x := num(r[col])) is not None and x >= 0))
def by_state(rows, col):
    d = defaultdict(float)
    for r in rows:
        x = num(r[col])
        if x is not None and x >= 0: d[r["State_Abbr"]] += x
    return d
def pct(a, b, casewise):
    A, B = by_state(v2, a), by_state(v2, b)
    if casewise:
        k = A.keys() & B.keys(); return round(100 * sum(A[s] for s in k) / sum(B[s] for s in k), 1)
    return round(100 * sum(A.values()) / sum(B.values()), 1)
o = {"rows": len(v2), "columns": len(v2[0]), "states_and_territories": len({r["State_Abbr"] for r in v2})}
o["code_minus_77"], o["code_minus_88"], o["code_minus_99"] = (sum(v.strip() == k for r in v2 for v in r.values()) for k in ("-77", "-88", "-99"))
o["ballots_counted"], o["ballots_counted_codes_summed"] = total(v2, "F1a"), asis(v2, "F1a")
o["poll_workers"], o["poll_workers_codes_summed"] = total(v2, "D7a"), asis(v2, "D7a")
allst = {r["State_Abbr"] for r in v2}
o["poll_workers_jurisdictions_with_number"] = sum((num(r["D7a"]) if r["D7a"].strip() else -1) >= 0 for r in v2)
miss = sorted(allst - by_state(v2, "D7a").keys())
o["poll_workers_states_with_no_number"], o["poll_workers_states_with_no_number_list"] = len(miss), " ".join(miss)
o["mail_counted_f1d_only"], o["mail_counted_all_mail_f1g"] = total(v2, "F1d"), total(v2, "F1g")
o["mail_counted_f1d_plus_f1g"] = o["mail_counted_f1d_only"] + o["mail_counted_all_mail_f1g"]
ok = lambda r, k: bool(r[k].strip()) and num(r[k]) >= 0
o["ca_rows"], o["ca_f1d_rows_with_number"] = sum(r["State_Abbr"] == "CA" for r in v2), sum(r["State_Abbr"] == "CA" and ok(r, "F1d") for r in v2)
o["ca_mail_f1g"] = int(by_state(v2, "F1g")["CA"])
o["states_with_no_mail_in_f1d_or_f1g"] = " ".join(sorted(allst - by_state(v2, "F1d").keys() - by_state(v2, "F1g").keys()))
c8 = by_state(v2, "C8a")
o["mail_counted_section_c_c8a"], o["ia_mail_c8a"], o["mt_mail_c8a"] = total(v2, "C8a"), int(c8["IA"]), int(c8["MT"])
o["confirmation_notices_v2"], o["confirmation_notices_v1"] = total(v2, "A10a"), total(v1, "A10a")
o["unreturned_notices_v2"] = total(v2, "A10f")
o["unreturned_pct_plain_division"], o["unreturned_pct_matched_states"] = pct("A10f", "A10a", False), pct("A10f", "A10a", True)
o["unreturned_states_reporting"] = len(by_state(v2, "A10f"))
o["md_notices_v1"], o["md_notices_v2"] = int(by_state(v1, "A10a")["MD"]), int(by_state(v2, "A10a")["MD"])
o["columns_changed_v1_to_v2"] = " ".join(c for c in v2[0] if any(a[c] != b[c] for a, b in zip(v1, v2)))
o["states_changed_v1_to_v2"] = " ".join(sorted({b["State_Abbr"] for a, b in zip(v1, v2) if a != b}))
o["registration_transactions"], o["new_valid_registrations"] = total(v2, "A3a"), total(v2, "A3b")
o["updates_to_existing_records"] = total(v2, "A3e")
o["registered_total"], o["registered_active"] = total(v2, "A1a"), total(v2, "A1b")
o["removed_from_rolls"] = total(v2, "A12a")
o["uocava_registered"] = total(v2, "B1a")
o["uocava_jurisdictions_without_number"] = sum(not (r["B1a"].strip() and num(r["B1a"]) >= 0) for r in v2)
o["uocava_states_with_no_number"] = " ".join(sorted(allst - by_state(v2, "B1a").keys()))
o["maine_rows"], o["wisconsin_rows"] = (sum(r["State_Abbr"] == s for r in v2) for s in ("ME", "WI"))
wi = [r for r in v2 if r["State_Abbr"] == "WI"]
o["wisconsin_five_digit_codes"] = sum(len(r["FIPSCode"]) == 5 for r in wi)
o["nine_digit_codes"] = sum(len(r["FIPSCode"]) == 9 for r in v2)
other = {r["FIPSCode"].zfill(10)[:5] for r in v2 if r["State_Abbr"] not in ("WI",)}
o["wisconsin_codes_equal_to_other_states_county"] = sum(r["FIPSCode"] in other for r in wi)
powder = [r for r in v2 if r["FIPSCode"][:5] == "30075"]
o["powder_river_mt_first5_join"] = total(powder, "F1a")
o["powder_river_mt"] = total([r for r in powder if r["State_Abbr"] == "MT"], "F1a")
print(json.dumps(o, indent=1))
