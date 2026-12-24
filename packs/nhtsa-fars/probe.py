"""Measure FARS traps on the 2023 final file and the 2024 annual report file. argv[1] = raw/packs/nhtsa-fars"""
import json, sys, zipfile
from pathlib import Path
import pandas as pd

raw, out = Path(sys.argv[1]), {}
acc = {}
A = [f"A{i}" for i in range(1, 11)]
for y in (2023, 2024):
    z = zipfile.ZipFile(raw / f"FARS{y}NationalCSV.zip")
    read = lambda n, cols=None: pd.read_csv(z.open(f"FARS{y}NationalCSV/{n}"), encoding="latin-1", usecols=cols, low_memory=False)
    a = read("accident.csv", ["ST_CASE", "STATE", "FATALS", "PEDS", "LATITUDE", "LONGITUD", "HOUR"])
    p = read("person.csv", ["ST_CASE", "VEH_NO", "PER_NO", "PER_TYP", "INJ_SEV", "AGE", "ALC_RES", "HISPANIC", "LAG_HRS"])
    v = read("vehicle.csv", ["ST_CASE", "VEH_NO", "SPEEDREL", "DEATHS"])
    m = read("MIDRVACC.CSV")
    acc[y] = a
    fat = a.set_index("ST_CASE").FATALS
    dead = p[p.INJ_SEV == 4]
    out[f"crashes_{y}"] = len(a)
    out[f"deaths_{y}"] = int(a.FATALS.sum())
    out[f"dead_person_rows_{y}"] = len(dead)
    out[f"persons_{y}"] = len(p)
    out[f"vehicles_{y}"] = len(v)
    out[f"states_{y}"] = int(a.STATE.nunique())
    # FATALS is a crash total; joining to vehicles repeats it
    out[f"fatals_summed_after_vehicle_join_{y}"] = int(v.merge(a, on="ST_CASE").FATALS.sum())
    # deaths in crashes with a driver at .08+, using the ten imputed values (whole hundredths)
    mm = m.merge(a[["ST_CASE", "FATALS"]], on="ST_CASE")
    out[f"alcohol_deaths_imputed_{y}"] = round(float((mm[A].ge(8).mean(axis=1) * mm.FATALS).sum()), 1)
    out[f"alcohol_deaths_imputed_cut_at_0_08_{y}"] = round(float((mm[A].ge(0.08).mean(axis=1) * mm.FATALS).sum()), 1)
    out[f"imputed_bac_max_{y}"] = int(mm[A].max().max())
    drv = p[p.PER_TYP == 1]
    out[f"alcohol_deaths_measured_only_{y}"] = int(fat[drv[drv.ALC_RES.between(80, 940)].ST_CASE.unique()].sum())
    out[f"alcohol_deaths_res_ge_80_{y}"] = int(fat[drv[drv.ALC_RES >= 80].ST_CASE.unique()].sum())
    out[f"alc_res_not_reported_{y}"] = int((p.ALC_RES == 995).sum())
    sp = v[v.SPEEDREL.isin([2, 3, 4, 5])]
    out[f"speeding_deaths_{y}"] = int(fat[sp.ST_CASE.unique()].sum())
    out[f"speeding_deaths_in_speeding_vehicle_{y}"] = int(sp.DEATHS.sum())
    out[f"pedestrian_deaths_{y}"] = int((dead.PER_TYP == 5).sum())
    out[f"peds_column_sum_{y}"] = int(a.PEDS.sum())
    out[f"nonoccupant_deaths_{y}"] = int((~dead.PER_TYP.isin([1, 2, 9])).sum())
    out[f"mean_age_killed_raw_{y}"] = round(float(dead.AGE.mean()), 2)
    out[f"mean_age_killed_known_{y}"] = round(float(dead.AGE[dead.AGE < 998].mean()), 2)
    out[f"age_unknown_killed_{y}"] = int((dead.AGE >= 998).sum())
    out[f"hispanic_deaths_{y}"] = int(dead.HISPANIC.between(1, 6).sum())
    out[f"hispanic_unknown_{y}"] = int((dead.HISPANIC == 99).sum())
    out[f"bad_coordinates_{y}"] = int((a.LATITUDE > 72).sum())
    out[f"hour_unknown_{y}"] = int((a.HOUR == 99).sum())
    out[f"died_24h_or_later_{y}"] = int(dead.LAG_HRS.between(24, 998).sum())
    out[f"max_hours_to_death_{y}"] = int(dead.LAG_HRS[dead.LAG_HRS < 999].max())
    dead = dead.assign(YEAR=y)
    acc[f"d{y}"] = dead[["ST_CASE", "YEAR"]]
out["rows"] = out["crashes_2023"]
pct = lambda k: round(100 * (out[k + "_2024"] / out[k + "_2023"] - 1), 1)
out["change_pct_alcohol_measured_only"] = pct("alcohol_deaths_measured_only")
out["change_pct_alcohol_imputed"] = pct("alcohol_deaths_imputed")
out["change_pct_hispanic_deaths"] = pct("hispanic_deaths")
out["st_case_in_both_years"] = len(set(acc[2023].ST_CASE) & set(acc[2024].ST_CASE))
two = pd.concat([acc[y].assign(YEAR=y)[["ST_CASE", "YEAR"]] for y in (2023, 2024)])
dead = pd.concat([acc["d2023"], acc["d2024"]])
out["two_year_deaths_join_st_case_only"] = len(dead.merge(two, on="ST_CASE"))
out["two_year_deaths_join_st_case_and_year"] = len(dead.merge(two, on=["ST_CASE", "YEAR"]))
print(json.dumps(out, indent=1))
