#!/usr/bin/env python3
"""Measure traps in College Scorecard files. Usage: probe.py <raw dir>"""
import json, sys, zipfile
from pathlib import Path
import pandas as pd

raw = Path(sys.argv[1])


def rd(z, member, cols):
    with zipfile.ZipFile(raw / z) as f, f.open(member) as h:
        return pd.read_csv(h, dtype=str, keep_default_na=False, usecols=cols)


num = lambda s: pd.to_numeric(s, errors="coerce")
out = {}
i = rd("Most-Recent-Cohorts-Institution_11022026.zip", "Most-Recent-Cohorts-Institution.csv",
       ["UNITID", "OPEID6", "HIGHDEG", "UGDS", "PCTPELL", "MD_EARN_WNE_P10", "COUNT_WNE_P10", "MD_EARN_WNE_4YR", "MD_EARN_WNE_5YR"])
e = i.MD_EARN_WNE_P10
out["rows"] = len(i)
out["distinct_opeid6"] = int(i[i.OPEID6 != "NA"].OPEID6.nunique())
out["earn10_numeric"] = int(num(e).notna().sum())
out["earn10_ps"] = int((e == "PS").sum())
out["earn10_na"] = int((e == "NA").sum())
out["earn10_privacysuppressed_text"] = int((e == "PrivacySuppressed").sum())
out["earn10_students_sum_rows"] = int(num(i.COUNT_WNE_P10).sum())
out["earn10_students_sum_opeid6"] = int(num(i.drop_duplicates("OPEID6").COUNT_WNE_P10).sum())
p, u = num(i.PCTPELL), num(i.UGDS)
ok = p.notna() & u.notna()
out["pell_share_simple_mean_pct"] = round(float(p[ok].mean() * 100), 1)
out["pell_share_simple_mean_under_500_pct"] = round(float(p[ok & (u <= 500)].mean() * 100), 1)
out["pell_share_weighted_pct"] = round(float((p * u)[ok].sum() / u[ok].sum() * 100), 1)

g = i[i.OPEID6 != "NA"].assign(a=num(i.MD_EARN_WNE_4YR), b=num(i.MD_EARN_WNE_5YR), h=num(i.HIGHDEG)).dropna(subset=["a", "b"])
g = g.groupby("OPEID6").agg(a=("a", "first"), b=("b", "first"), h=("h", "max"))
out["both_4yr_5yr_institutions"] = len(g)
out["median_change_4yr_to_5yr"] = float((g.b - g.a).median())
out["median_change_4yr_to_5yr_grad_offering"] = float((g.b - g.a)[g.h == 4].median())

y = rd("College_Scorecard_Raw_Data_11022026.zip", "MERGED2025_26_PP.csv", ["UNITID", "UGDS", "MD_EARN_WNE_P10"])
out["merged2025_rows"] = len(y)
out["merged2025_earn10_numeric"] = int(num(y.MD_EARN_WNE_P10).notna().sum())
out["merged2025_ugds_numeric"] = int(num(y.UGDS).notna().sum())
y = rd("College_Scorecard_Raw_Data_11022026.zip", "MERGED2022_23_PP.csv", ["UNITID", "MD_EARN_WNE_P10"])
out["merged2022_earn10_numeric"] = int(num(y.MD_EARN_WNE_P10).notna().sum())

f = rd("Most-Recent-Cohorts-Field-of-Study_10152026.zip", "Most-Recent-Cohorts-Field-of-Study.csv",
       ["UNITID", "OPEID6", "CIPCODE", "CREDLEV", "IPEDSCOUNT2", "EARN_COUNT_WNE_4YR", "EARN_COUNT_WNE_4YR_NAT", "EARN_MDN_5YR"])
key = ["OPEID6", "CIPCODE", "CREDLEV"]
out["fos_rows"] = len(f)
out["fos_repeated_rows"] = int(f.duplicated(key).sum())
n = f[(f.CIPCODE == "5138") & (f.CREDLEV == "3")]
out["bsn_grads_sum_rows"] = int(num(n.EARN_COUNT_WNE_4YR).sum())
out["bsn_grads_sum_opeid6"] = int(num(n.drop_duplicates(key).EARN_COUNT_WNE_4YR).sum())
out["bsn_grads_national_column"] = int(num(n.EARN_COUNT_WNE_4YR_NAT).max())
ba = f[f.CREDLEV == "3"]
miss = num(ba.EARN_MDN_5YR).isna()
aw = num(ba.IPEDSCOUNT2)
out["ba_programs"] = len(ba)
out["ba_programs_no_5yr_earnings"] = int(miss.sum())
out["ba_programs_no_5yr_earnings_pct"] = round(float(miss.mean() * 100), 1)
out["ba_awards_no_5yr_earnings_pct"] = round(float(aw[miss].sum() / aw.sum() * 100), 1)
out["ba_median_awards_without_earnings"] = float(aw[miss].median())
out["ba_median_awards_with_earnings"] = float(aw[~miss].median())
print(json.dumps(out, indent=1))
