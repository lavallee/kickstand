"""Storm Events: reads the newest details file for every year, plus all three 2023 copies."""
import glob, json, re, sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import pandas as pd

R = Path(sys.argv[1])
COLS = ["YEAR", "EVENT_TYPE", "CZ_TYPE", "CZ_FIPS", "STATE", "STATE_FIPS", "EPISODE_ID", "EVENT_ID", "DEATHS_DIRECT",
        "DEATHS_INDIRECT", "DAMAGE_PROPERTY", "BEGIN_DATE_TIME", "WFO", "BEGIN_YEARMONTH", "CZ_NAME"]
read = lambda f, cols=COLS: pd.read_csv(f, usecols=cols, dtype=str, keep_default_na=False, encoding="utf-8")
by_year = defaultdict(list)
for f in sorted(glob.glob(str(R / "StormEvents_details-ftp_v1.0_d*.csv.gz"))):
    by_year[re.search(r"_d(\d{4})_c", f).group(1)].append(f)
out = {"rows": 0, "years": len(by_year), "first_year": min(by_year), "last_year": max(by_year)}
future = future_by_year = 0
counties = set()   # state+code pairs seen as real counties, 1996 onward
names = defaultdict(set)   # their county names
keep = {}
for y, files in sorted(by_year.items()):
    d = read(files[-1])                       # file names sort by creation date
    out["rows"] += len(d)
    # Python and pandas read a two-digit year of 00-68 as 2000-2068.
    if y < "1969":
        future += sum(datetime.strptime(s, "%d-%b-%y %H:%M:%S").year > 2026 for s in d.BEGIN_DATE_TIME)
    future_by_year += int((d.YEAR.astype(int) > 2026).sum())
    if y >= "1996":
        cc = d[d.CZ_TYPE == "C"]
        counties |= set(cc.STATE_FIPS + "-" + cc.CZ_FIPS)
        for k, n in set(zip(cc.STATE_FIPS + "-" + cc.CZ_FIPS, cc.CZ_NAME)):
            names[k].add(n.replace(" CO.", "").strip())
    if y in ("1995", "1996", "2023", "2024"):
        keep[y] = d
out["rows_dated_in_future_by_two_digit_year"] = future
out["rows_dated_in_future_when_YEAR_used"] = future_by_year

d = keep["2023"]
out["files_2023"] = len(by_year["2023"])
out["rows_2023_all_copies"] = sum(len(read(f, ["EVENT_ID"])) for f in by_year["2023"])
out["rows_2023"] = len(d)
out["distinct_events_2023"] = int(d.EVENT_ID.nunique())
dd, di = d.DEATHS_DIRECT.astype(int), d.DEATHS_INDIRECT.astype(int)
out["deaths_direct_2023"] = int(dd.sum())
out["deaths_direct_plus_indirect_2023"] = int((dd + di).sum())
out["tornado_deaths_direct_2023"] = int(dd[d.EVENT_TYPE == "Tornado"].sum())
out["tornado_rows_2023"] = int((d.EVENT_TYPE == "Tornado").sum())

def dollars(s, units):
    m = re.fullmatch(r"([0-9.]+)([A-Z])", s)
    return float(m.group(1)) * units[m.group(2)] if m and m.group(2) in units else 0.0
full, km = {"K": 1e3, "M": 1e6, "B": 1e9}, {"K": 1e3, "M": 1e6}
out["damage_suffixes_2023"] = ",".join(sorted({re.sub("[0-9.]", "", s) or "(blank)" for s in d.DAMAGE_PROPERTY}))
out["property_damage_2023_musd"] = round(sum(dollars(s, full) for s in d.DAMAGE_PROPERTY) / 1e6, 2)
out["property_damage_2023_musd_B_ignored"] = round(sum(dollars(s, km) for s in d.DAMAGE_PROPERTY) / 1e6, 2)
out["rows_2023_in_billions"] = int(d.DAMAGE_PROPERTY.str.endswith("B").sum())
out["damage_blank_2023"] = int((d.DAMAGE_PROPERTY == "").sum())
out["damage_recorded_zero_2023"] = int((d.DAMAGE_PROPERTY == "0.00K").sum())
out["damage_blank_or_zero_2023"] = out["damage_blank_2023"] + out["damage_recorded_zero_2023"]

code = d.STATE_FIPS + "-" + d.CZ_FIPS
out["zone_rows_2023"] = int((d.CZ_TYPE == "Z").sum())
out["county_rows_2023"] = int((d.CZ_TYPE == "C").sum())
out["rows_2023_matching_a_county_code"] = int(((d.CZ_TYPE == "C") | code.isin(counties)).sum())
out["zone_rows_2023_falsely_matching"] = out["rows_2023_matching_a_county_code"] - out["county_rows_2023"]
# of those, rows where the zone name contains (or sits inside) the name of the county with the same number
out["zone_rows_2023_same_number_and_name"] = sum(any(a in n or n in a for a in names[k])
    for k, n, t in zip(code, d.CZ_NAME, d.CZ_TYPE) if t == "Z" and k in counties)
out["denver_08031_rows_any_type_2023"] = int((code == "8-31").sum())
out["denver_08031_county_rows_2023"] = int(((code == "8-31") & (d.CZ_TYPE == "C")).sum())
out["direct_deaths_in_zone_rows_2023"] = int(dd[d.CZ_TYPE == "Z"].sum())
w = d[d.EVENT_TYPE == "Winter Storm"]
out["winter_storm_rows_2023"] = len(w)
out["winter_storm_episodes_2023"] = int(w.EPISODE_ID.nunique())

a, b = keep["1995"], keep["1996"]
old = set(a.EVENT_TYPE)
out["event_types_1995"], out["event_types_1996"] = len(old), int(b.EVENT_TYPE.nunique())
out["events_1995"], out["events_1996"] = len(a), len(b)
out["events_1996_same_three_types"] = int(b.EVENT_TYPE.isin(old).sum())
out["increase_1995_96_all_types_pct"] = round(100 * (len(b) / len(a) - 1), 1)
out["increase_1995_96_same_types_pct"] = round(100 * (out["events_1996_same_three_types"] / len(a) - 1), 1)

def phoenix_heat(d, after_june):
    late = d.BEGIN_YEARMONTH.str[4:] > "06"
    x = d[(d.WFO == "PSR") & d.EVENT_TYPE.isin(["Heat", "Excessive Heat"]) & (late if after_june else ~late)]
    return len(x), int(x.DEATHS_DIRECT.astype(int).sum())
for y in ("2023", "2024"):
    out[f"phoenix_office_heat_rows_jan_jun_{y}"], out[f"phoenix_office_heat_deaths_jan_jun_{y}"] = phoenix_heat(keep[y], False)
    out[f"phoenix_office_heat_rows_jul_dec_{y}"], out[f"phoenix_office_heat_deaths_jul_dec_{y}"] = phoenix_heat(keep[y], True)
d = keep["2024"]
dd = d.DEATHS_DIRECT.astype(int)
heat = d.EVENT_TYPE.isin(["Heat", "Excessive Heat"])
out["deaths_direct_2024"] = int(dd.sum())
out["heat_deaths_direct_2024"] = int(dd[heat].sum())
out["arizona_heat_deaths_direct_2024"] = int(dd[heat & (d.STATE == "ARIZONA")].sum())
out["arizona_deaths_direct_2024"] = int(dd[d.STATE == "ARIZONA"].sum())
print(json.dumps(out, indent=1))
