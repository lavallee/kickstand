"""Offline evidence audit. Only PDF evidence needs Poppler."""

import csv
import html
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from math import hypot, isclose

anchors = {
    "0": ["do not compare overlapping"],
    "21": ["standard error = margin of error / 1.645", "z > 1.645"],
    "9": ["table-based", "estimates and moe", "given detailed table"],
    "api": ["request an api key"],
    "35": [
        '"n" in the disclosure code',
        "only establishment counts",
        "2017-2021",
        "naics 2022",
    ],
    "60": ["2024 release", "connecticut planning regions"],
    "ctmeta": ["county data 2024 release"],
    "78": ["less than twenty", "exceeds 160%", "2024 final deaths"],
    "fig": ["code 3—credit history", "1111. exempt", "reason for denial"],
    "100": ["up to four denial reasons"],
    "85": ["property address", "loan amount"],
    "105": [
        "election cycle-to-date",
        "calendar year-to-date",
        "over $200",
        "not incorporated",
        "earmarked",
    ],
    "135": ["common months from common agencies", "participation for 2021"],
    "chi2": ["each victim", "unique to the incident"],
    "153": ["unique identifier of a service request", "unique_key"],
    "187": ["2024-25 version 1a", "2025-26 preliminary directory"],
    "195": ["missing = -9999", "tenths of mm", "version 3.35"],
    "tide": ["mean lower low water", "nautical charting", "mean sea level"],
    "tri": ["chemical identification", "released on site", "form r"],
    "202": ["zip code, and size of adjusted gross income"],
    "zip": ["not all valid zip codes"],
    "sea": ["public records request center", "submit requests"],
    "guide": ["estimated fees", "lower it"],
}


def verify(cases, root):
    files = {}
    for c in cases:
        for p in c["pins"]:
            path = root / p["raw_path"]
            b = path.read_bytes()
            if hashlib.sha256(b).hexdigest() != p["sha256"]:
                raise ValueError(f"hash mismatch {path}")
            k = path.name
            files[k] = path
            if k in anchors:
                t = (
                    subprocess.check_output(["pdftotext", path, "-"]).decode()
                    if b.startswith(b"%PDF")
                    else html.unescape(re.sub("<[^>]*>", " ", b.decode()))
                )
                t = " ".join(t.lower().split())
                for term in anchors[k]:
                    if term not in t:
                        raise ValueError((k, term))

    def rows(k, sep=","):
        return list(
            csv.DictReader(
                files[k].read_text(encoding="utf-8-sig").splitlines(), delimiter=sep
            )
        )

    ohio = json.loads(files["ccd"].read_text())
    districts = ohio["results"]
    if ohio["next"] or len({r["leaid"] for r in districts}) != len(districts):
        raise ValueError("CCD incomplete or duplicate")
    victims = rows("chi1")
    (day,) = [r for r in rows("chi3") if r["day"].startswith("2025-09-28")]
    reported = [r for r in [[1, 3], [3], [2], [1111]] if 1111 not in r]
    rain = [x for x in [20, -9999, 30] if x != -9999]
    expected = {
        "rent-window": [len(set(range(2019, 2024)) & set(range(2020, 2025)))],
        "income-rank": [(61000 - 60000) / hypot(2000 / 1.645, 2000 / 1.645)],
        "tract-split": [
            len(
                {
                    r["GEOID_TRACT_20"]
                    for r in rows("tract", "|")
                    if r["GEOID_TRACT_10"] == "13051010700"
                    and int(r["AREALAND_PART"]) > 0
                }
            )
        ],
        "offline-table": [1],
        "hidden-jobs": ["unknown", 5],
        "industry-break": [2017, 2022],
        "health-regions": [
            2024,
            len({r["locationid"] for r in json.loads(files["ct"].read_text())}),
        ],
        "rate-flag": [100 * (20 - 3) / 10],
        "denial-share": [sum(3 in r for r in reported), len(reported)],
        "borrower-map": [0],
        "giving-window": [200],
        "conduit-total": [sum(x for x, memo in [(300, ""), (300, "X")] if memo != "X")],
        "agency-panel": [12 + 3],
        "homicide-grain": [len(victims), len({r["case_number"] for r in victims})],
        "map-hole": [int(day["n"]) - int(day["geocoded"])],
        "request-key": ["unique_key", len(set("AAB"))],
        "directory-year": ["1a"],
        "local-districts": [
            sum(r["agency_type"] == 1 for r in districts),
            len(districts),
        ],
        "rain-gap": [sum(rain) / 10, len(rain)],
        "chart-zero": ["MLLW", 2 + 0.6],
        "plant-count": [len(set("AAB")), sum([2, 3, 4])],
        "return-map": [40 + 60],
        "missing-log": ["Seattle", "January 2025"],
        "fee-limit": [25, "March 2025"],
    }
    for c in cases:
        d = c["defensible"]
        for x, y in zip(expected[c["id"]], d["reference"], strict=True):
            if x != y and (
                isinstance(x, str)
                or not isclose(x, y, abs_tol=d["tolerance"], rel_tol=0)
            ):
                raise ValueError((c["id"], x, y))
    print(len(cases), "keys verified from", len(files), "snapshots")


if __name__ == "__main__":
    verify(
        [
            json.loads(f.read_text())
            for f in Path(__file__).with_name("cases").glob("*.json")
        ],
        Path(sys.argv[1]),
    )
