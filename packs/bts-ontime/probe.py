"""Measure airline on-time traps on the October 2026 files. argv[1] = raw/packs/bts-ontime"""
import json, sys, zipfile
from pathlib import Path
import pandas as pd

raw, o = Path(sys.argv[1]), {}
base = ["Origin", "Dest", "ArrDelay", "ArrDelayMinutes", "ArrDel15", "Cancelled", "Diverted", "DivReachedDest", "DivArrDelay",
        "CarrierDelay", "WeatherDelay", "NASDelay", "SecurityDelay", "LateAircraftDelay"]
regional = {}
for t, extra in (("reporting", ["Reporting_Airline"]), ("marketing", ["Marketing_Airline_Network", "Operating_Airline", "Duplicate"])):
    z = zipfile.ZipFile(raw / f"{t}_2026_10.zip")
    name = next(n for n in z.namelist() if n.endswith(".csv"))
    want = set(base + extra)
    d = pd.read_csv(z.open(name), usecols=lambda c: c.strip() in want, low_memory=False)
    o[f"{t}_names_with_stray_spaces"] = ",".join(repr(c) for c in d.columns if c != c.strip())
    d.columns = d.columns.str.strip()  # the marketing file's Operating_Airline header ends in a space
    n = len(d)
    o[f"{t}_flights"] = n
    o[f"{t}_cancelled"] = int(d.Cancelled.sum())
    o[f"{t}_diverted"] = int(d.Diverted.sum())
    o[f"{t}_on_time"] = int((d.ArrDel15 == 0).sum())
    o[f"{t}_late_15"] = int((d.ArrDel15 == 1).sum())
    o[f"{t}_no_arrival_delay"] = int(d.ArrDelay.isna().sum())
    o[f"{t}_on_time_pct_all_scheduled"] = round(100 * o[f"{t}_on_time"] / n, 2)
    o[f"{t}_on_time_pct_blanks_dropped"] = round(100 * float((d.ArrDel15.dropna() == 0).mean()), 2)
    o[f"{t}_on_time_pct_blanks_as_not_late"] = round(100 * float((d.ArrDel15 != 1).mean()), 2)
    o[f"{t}_mean_arr_delay_signed"] = round(float(d.ArrDelay.mean()), 2)
    o[f"{t}_mean_arr_delay_floored"] = round(float(d.ArrDelayMinutes.mean()), 2)
    o[f"{t}_mean_delay_of_late_flights"] = round(float(d.ArrDelay[d.ArrDel15 == 1].mean()), 2)
    o[f"{t}_early_flights"] = int((d.ArrDelay < 0).sum())
    o[f"{t}_diverted_reached_dest"] = int((d.DivReachedDest == 1).sum())
    o[f"{t}_diverted_mean_delay"] = round(float(d.DivArrDelay.mean()), 1)
    o[f"{t}_three_hours_late_arrdelay_only"] = int((d.ArrDelay >= 180).sum())
    o[f"{t}_three_hours_late_with_diversions"] = int((d.ArrDelay.fillna(d.DivArrDelay) >= 180).sum())
    k = d[extra[0]].value_counts()
    o[f"{t}_airlines"] = len(k)
    o[f"{t}_AA"] = int(k["AA"])
    o[f"{t}_WN"] = int(k["WN"])
    o[f"{t}_DL"], o[f"{t}_UA"] = int(k["DL"]), int(k["UA"])
    regional[t] = set(d[extra[-2] if t == "marketing" else extra[0]])
    causes = d[["CarrierDelay", "WeatherDelay", "NASDelay", "SecurityDelay", "LateAircraftDelay"]]
    o[f"{t}_rows_with_causes"] = int(causes.notna().any(axis=1).sum())
    if t == "marketing":
        o["marketing_duplicate_flag_y"] = int((d.Duplicate == "Y").sum())
        o["marketing_operated_by_airlines_absent_from_reporting"] = int(d.Operating_Airline.isin(regional["marketing"] - regional["reporting"]).sum())
        o["operating_airlines_absent_from_reporting"] = ",".join(sorted(regional["marketing"] - regional["reporting"]))
o["rows"] = o["reporting_flights"]
print(json.dumps(o, indent=1))
