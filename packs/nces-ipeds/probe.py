#!/usr/bin/env python3
"""Measure traps in IPEDS complete data files. Usage: probe.py <raw dir>"""
import json, sys, zipfile
from pathlib import Path
import pandas as pd

raw = Path(sys.argv[1])


def rd(z, member, cols):
    with zipfile.ZipFile(raw / z) as f, f.open(member) as h:
        return pd.read_csv(h, dtype=str, keep_default_na=False, encoding="utf-8-sig", usecols=cols)


num = lambda s: pd.to_numeric(s, errors="coerce")
out = {}
hd = rd("HD2023.zip", "hd2023.csv", ["UNITID", "INSTNM", "FIPS", "PSET4FLG", "DEGGRANT", "CONTROL"])
us = num(hd.FIPS) <= 56
t4 = hd.PSET4FLG.isin(["1", "3"])
digest = hd[us & t4 & (hd.DEGGRANT == "1")]
out["institutions_all_rows"] = len(hd)
out["institutions_title_iv"] = int(t4.sum())
out["institutions_degree_granting_us"] = len(digest)

ef = {}
for k, m in (("prov", "ef2023a.csv"), ("final", "ef2023a_rv.csv")):
    d = rd("EF2023A.zip", m, ["UNITID", "EFALEVEL", "XEFTOTLT", "EFTOTLT", "EFTOTLM", "EFTOTLW"])
    d[["t", "m", "w"]] = d[["EFTOTLT", "EFTOTLM", "EFTOTLW"]].apply(num)
    if k == "final":
        out["rows"] = len(d)
        out["fall_all_rows_final"] = int(d.t.sum())
    d = ef[k] = d[d.EFALEVEL == "1"]
    x = d[d.UNITID.isin(digest.UNITID)]
    out[f"fall_total_all_institutions_{k}"] = int(d.t.sum())
    out[f"fall_total_digest_universe_{k}"] = int(x.t.sum())
    out[f"fall_women_digest_universe_{k}"] = int(x.w.sum())
a, b = ef["prov"].set_index("UNITID").t, ef["final"].set_index("UNITID").t
d = b.sub(a, fill_value=0)
out["fall_institutions_revised"] = int((d != 0).sum())
out["cu_boulder_fall_prov"] = int(a["126614"])
out["cu_boulder_fall_final"] = int(b["126614"])
f = ef["final"]
out["fall_imputed_institutions"] = int((~f.XEFTOTLT.isin(["R"])).sum())
out["fall_imputed_students"] = int(f[~f.XEFTOTLT.isin(["R"])].t.sum())

fy = rd("EFFY2023.zip", "effy2023_RV.csv", ["UNITID", "EFFYALEV", "EFYTOTLT"])
out["year12_total_final"] = int(num(fy[fy.EFFYALEV == "1"].EFYTOTLT).sum())

c = rd("C2023_A.zip", "c2023_a_RV.csv", ["CIPCODE", "MAJORNUM", "AWLEVEL", "CTOTALT"])
c = c[c.AWLEVEL == "5"].assign(n=lambda x: num(x.CTOTALT))
out["bachelors_all_rows"] = int(c.n.sum())
out["bachelors_cip99_both_majors"] = int(c[c.CIPCODE == "99"].n.sum())
out["bachelors_cip99_first_major"] = int(c[(c.CIPCODE == "99") & (c.MAJORNUM == "1")].n.sum())

fl = rd("FLAGS2023.zip", "flags2023.csv", ["UNITID", "PRCH_F", "IDX_F"])
fin = rd("F2223_F1A.zip", "f2223_f1a_rv.csv", ["UNITID", "F1C191"]).set_index("UNITID")
fasb = rd("F2223_F2.zip", "f2223_f2_rv.csv", ["UNITID", "F2E131", "F2E091"]).set_index("UNITID")
public = set(hd[hd.CONTROL == "1"].UNITID)
f1 = num(fin.F1C191)[fin.index.isin(public)]
f2 = num(fasb.F2E131)[fasb.index.isin(public)]
out["public_institutions_in_f2"] = len(f2)
out["public_expenses_f1a_only"] = int(f1.sum())
out["public_expenses_f1a_plus_f2"] = int(f1.sum() + f2.sum())
exp = int(fasb.loc["214777", "F2E131"])
# Fiscal year July 2022 to June 2023, so divide by fall 2022 enrollment
f22 = rd("EF2022A.zip", "ef2022a_rv.csv", ["UNITID", "EFALEVEL", "EFTOTLT"])
f22 = num(f22[f22.EFALEVEL.str.strip() == "1"].set_index("UNITID").EFTOTLT)
own = int(f22["214777"])
system = int(f22.reindex(fl[fl.IDX_F == "214777"].UNITID).sum())
out["penn_state_main_expenses"] = exp
out["penn_state_hospital_expenses"] = int(fasb.loc["214777", "F2E091"])
out["penn_state_main_enrollment"] = own
out["penn_state_family_enrollment"] = system
out["penn_state_family_rows"] = int((fl.IDX_F == "214777").sum())
out["penn_state_expense_per_student_own"] = round(exp / own)
out["penn_state_expense_per_student_family"] = round(exp / system)
fins = set(fin.index) | set(fasb.index) | set(rd("F2223_F3.zip", "f2223_f3_rv.csv", ["UNITID"]).UNITID)
kids = fl[fl.PRCH_F == "2"]
out["finance_child_institutions"] = len(kids)
out["finance_child_institutions_with_a_finance_row"] = int(kids.UNITID.isin(fins).sum())
print(json.dumps(out, indent=1))
