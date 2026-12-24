#!/usr/bin/env python3
"""Measure USAspending award-archive traps on Small Business Administration, fiscal year 2025. Usage: probe.py RAW_DIR"""
import csv, io, json, sys, zipfile
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

raw = Path(sys.argv[1])
def rows(name):
    with zipfile.ZipFile(raw / name) as z:
        for n in sorted(z.namelist()):
            if n.endswith(".csv"):
                with z.open(n) as f: yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))
D = lambda s: Decimal(s) if s else Decimal(0)
R = lambda x: round(float(x), 2)
S7A, S504, COVID = {"59.012", "59.054"}, {"59.041"}, {"59.072", "59.075", "59.078"}
o, s, awards, seven = {}, defaultdict(Decimal), set(), {}
n = defaultdict(int); named = defaultdict(Decimal); cols = 0
for r in rows("FY2025_073_Assistance_Full_20261206.zip"):
    cols = len(r); c, a1 = r["cfda_number"], r["action_type_code"] == "A1"
    fv, ob = D(r["face_value_of_loan"]), D(r["federal_action_obligation"])
    n["rows"] += 1; awards.add(r["assistance_award_unique_key"])
    s["ob"] += ob; s["fv"] += fv; s["sub"] += D(r["original_loan_subsidy_cost"]); s["cum"] += D(r["total_face_value_of_loan"])
    s["covid" if c in COVID else "noncovid"] += ob
    if c in S7A:
        n["r7"] += 1; s["fv7"] += fv; s["ob7"] += ob
        if a1: n["a7"] += 1; s["a7"] += fv
        x = seven.setdefault(r["assistance_award_unique_key"], [False, Decimal(0)]); x[0] |= a1; x[1] += fv
    if c in S504:
        if a1: n["a5"] += 1; s["a5"] += fv
        s["fv5"] += fv
    if r["recipient_name"] == "REDACTED DUE TO PII": n["pii"] += 1; s["pii"] += fv
    if c == "59.072": n["eidl"] += 1; n["eidl_day"] += r["action_date"] == "2025-08-18"
    if c == "59.008" and a1 and r["recipient_name"] == "REDACTED DUE TO PII": n["pii8"] += 1
    if c == "59.008" and a1: named[r["recipient_name"]] += fv
o["rows"], o["columns"], o["distinct_awards"] = n["rows"], cols, len(awards)
o["obligations_total"], o["obligations_covid_programs"], o["obligations_other_programs"] = R(s["ob"]), R(s["covid"]), R(s["noncovid"])
o["loan_face_value_net"], o["loan_subsidy_cost"], o["cumulative_face_value_summed_over_rows"] = R(s["fv"]), R(s["sub"]), R(s["cum"])
o["sevena_rows"], o["sevena_loans_approved"], o["sevena_dollars_approved"] = n["r7"], n["a7"], R(s["a7"])
o["sevena_dollars_all_rows"], o["sevena_obligations"] = R(s["fv7"]), R(s["ob7"])
gone = [k for k, x in seven.items() if x[0] and x[1] <= 0]
o["sevena_approved_and_zeroed_same_year"] = len(gone)
o["sevena_net_on_loans_approved"] = R(sum(x[1] for x in seven.values() if x[0]))
o["f504_loans_approved"], o["f504_dollars_approved"], o["f504_dollars_all_rows"] = n["a5"], R(s["a5"]), R(s["fv5"])
o["redacted_rows"], o["redacted_face_value"] = n["pii"], R(s["pii"])
top = sorted(named.items(), key=lambda t: -t[1])
o["disaster_top_recipient_name"], o["disaster_top_recipient"] = top[0][0], R(top[0][1])
o["disaster_redacted_loans_approved"] = n["pii8"]
o["disaster_top_named_recipient_name"], o["disaster_top_named_recipient"] = top[1][0], R(top[1][1])
o["eidl_advance_rows"], o["eidl_advance_rows_aug_18"] = n["eidl"], n["eidl_day"]

k = list(rows("FY2025_073_Contracts_Full_20261206.zip"))
f = lambda r: D(r["federal_action_obligation"])
o["contract_rows"], o["contract_awards"] = len(k), len({r["contract_award_unique_key"] for r in k})
o["contract_obligations"] = R(sum(map(f, k)))
o["contract_obligations_positive_only"] = R(sum(f(r) for r in k if f(r) > 0))
o["contract_total_dollars_obligated_summed"] = R(sum(D(r["total_dollars_obligated"]) for r in k))
o["contract_potential_value_summed"] = R(sum(D(r["potential_total_value_of_award"]) for r in k))
o["contract_ga_by_recipient"] = R(sum(f(r) for r in k if r["recipient_state_code"] == "GA"))
o["contract_ga_by_place"] = R(sum(f(r) for r in k if r["primary_place_of_performance_state_code"] == "GA"))
o["subaward_columns"] = sum("subaward" in h.lower() or "sub_award" in h.lower() for h in k[0])
print(json.dumps(o, indent=1))
