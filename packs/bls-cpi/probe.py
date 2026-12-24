"""CPI probe. argv[1] = raw/packs/bls-cpi. Reads saved BLS public API v1 responses."""
import json, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

raw = Path(sys.argv[1])
doc = json.loads((raw / "api-cpi-2017-2026.json").read_text())
series = {s["seriesID"]: s["data"] for s in doc["Results"]["series"]}


def table(sid):
    return {(int(o["year"]), int(o["period"][1:])): Decimal(o["value"]) for o in series[sid] if o["value"] != "-"}


def r(x, places=1):
    return float(Decimal(x).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP))


def pct(new, old, places=1):
    return r((new / old - 1) * 100, places)


u, sa, w = table("CUUR0000SA0"), table("CUSR0000SA0"), table("CWUR0000SA0")
chained = table("SUUR0000SA0")
out = {"rows": sum(len(d) for d in series.values()), "series": len(series)}
out["dash_rows"] = sum(o["value"] == "-" for d in series.values() for o in d)
out["dash_rows_oct_2025"] = sum(o["value"] == "-" and (o["year"], o["period"]) == ("2025", "M10") for d in series.values() for o in d)
out["u_nov_2026"], out["u_feb_2026"] = float(u[2026, 11]), float(u[2026, 2])

# Twelve rows back after dropping the missing month, against twelve months back
months = sorted(u)
out["yoy_sep_2026_shift12"] = pct(u[2026, 9], u[months[months.index((2026, 9)) - 12]])
out["yoy_sep_2026"] = pct(u[2026, 9], u[2025, 9])
out["yoy_nov_2026"] = pct(u[2026, 11], u[2025, 11])
out["yoy_oct_2026_available"] = int((2025, 10) in u)

# Index points against percent
out["points_sep_2026"] = r(u[2026, 9] - u[2025, 9])

# One-month change, unadjusted against seasonally adjusted
out["mom_nov_2026_nsa"] = pct(u[2026, 11], u[2026, 10])
out["mom_nov_2026_sa"] = pct(sa[2026, 11], sa[2026, 10])

# Social Security COLA: third-quarter averages, CPI-W against CPI-U
q3 = lambda t, y: Decimal(str(r(sum(t[y, m] for m in (7, 8, 9)) / 3, 3)))
out["w_q3_2026"], out["w_q3_2025"] = float(q3(w, 2026)), float(q3(w, 2025))
out["cola_cpi_w"] = pct(q3(w, 2026), q3(w, 2025))
out["cola_cpi_u"] = pct(q3(u, 2026), q3(u, 2025))

# 2025 average rests on eleven months
y25 = [v for (y, m), v in u.items() if y == 2025]
y24 = [v for (y, m), v in u.items() if y == 2024]
out["months_2025"] = len(y25)
out["avg_2025"] = r(sum(y25) / len(y25), 3)
out["avg_change_2025"] = pct(sum(y25) / len(y25), sum(y24) / len(y24))
out["dec_dec_2025"] = pct(u[2025, 12], u[2024, 12])

# Asking the keyless API for 2000-2026
cut = json.loads((raw / "api-cpi-asked-2000-2026.json").read_text())["Results"]["series"][0]["data"]
newest = max(cut, key=lambda o: (o["year"], o["period"]))
out["asked_2000_2026_newest"] = newest["year"] + "-" + newest["period"]
out["asked_2000_2026_newest_value"] = float(newest["value"])

# Metro coverage and levels
metros = [s for s in series if s.startswith("CUURS")]
out["metros_loaded"] = len(metros)
out["metros_with_nov_2026"] = sum((2026, 11) in table(s) for s in metros)
sd, ny = table("CUURS49ESA0"), table("CUURS12ASA0")
out["san_diego_nov_2026"], out["new_york_nov_2026"] = float(sd[2026, 11]), float(ny[2026, 11])
out["chained_yoy_nov_2026"] = pct(chained[2026, 11], chained[2025, 11])
print(json.dumps(out, indent=1))
