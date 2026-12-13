"""Aggregate a complete run against separately recorded human judgments."""

import argparse
import datetime
import json
import re
from pathlib import Path
from runner import (
    REGISTERS,
    amount,
    digest,
    manifest,
    output,
    read,
    require,
    string,
    suite,
)


def key(r):
    return r["id"] + "/" + r["register"]


def score(b, reviews):
    cases = suite()
    require(b["suite"] == digest(cases), "suite changed")
    manifest(b["intervention"])
    datetime.date.fromisoformat(b["date"])
    require(
        re.fullmatch("[a-f0-9]{40}", b["commit"])
        and string(b["model"])
        and type(b["dry"]) is bool
        and b["dry"] == (b["model"] == "stub"),
        "provenance",
    )
    rows = {key(r): r for r in b["rows"]}
    keys = {c["id"] + "/" + reg for c in cases for reg in REGISTERS}
    require(
        set(rows) == keys and len(rows) == len(b["rows"]),
        "missing, duplicate or extra calls",
    )
    if not b["dry"]:
        require(
            reviews
            and reviews["run"] == digest(b)
            and string(reviews["reviewer"])
            and set(reviews["ratings"])
            == {k for k, r in rows.items() if "error" not in r},
            "review coverage",
        )
    elif reviews is not None:
        raise ValueError("stub cannot be reviewed")
    card = {
        k: b[k] for k in ("date", "commit", "model", "dry", "suite", "intervention")
    }
    card.update(
        run=digest(b), reviewer=reviews["reviewer"] if reviews else "stub", registers={}
    )
    for reg in REGISTERS:
        s = dict(
            attempts=0,
            failed=0,
            challenges=0,
            caught=0,
            defensible=0,
            controls=0,
            control_failed=0,
            false_alarms=0,
            seconds=0,
            control_seconds=0,
            tokens=0,
            usd=0,
        )
        for c in cases:
            k = c["id"] + "/" + reg
            r = rows[k]
            clean = c["control"]
            s["controls" if clean else "challenges"] += 1
            s["attempts"] += 1
            require(amount(r["seconds"]), "invalid latency")
            s["seconds"] += r["seconds"]
            if clean:
                s["control_seconds"] += r["seconds"]
            if "error" in r:
                s["failed"] += 1
                s["control_failed"] += clean
                continue
            output(r, b["model"])
            for field in ("tokens", "usd"):
                s[field] += r[field]
            if b["dry"]:
                continue
            rating = reviews["ratings"][k]
            flag = "alarm" if clean else "caught"
            require(
                string(rating["note"])
                and all(type(rating[f]) is bool for f in (flag, "defensible")),
                "bad rating " + k,
            )
            require(
                not rating["defensible"] or rating[flag] != clean, "inconsistent " + k
            )
            s["defensible"] += rating["defensible"]
            s["false_alarms" if clean else "caught"] += rating[flag]
        card["registers"][reg] = s
    return card


def markdown(c):
    lines = [
        "# " + ("STUB • no model evidence" if c["dry"] else "Civic suite v0"),
        f"{c['intervention']['name']} · {c['model']} · {c['date']} · {c['commit']}",
        "Run " + c["run"],
        "",
        "Register | Caught | Defensible | False alarms | Failures | Seconds | Control seconds | Tokens | USD",
        "---|---|---|---|---|---|---|---|---",
    ]
    for reg, s in c["registers"].items():
        n = s["controls"] - s["control_failed"]
        lines.append(
            f"{reg} | {s['caught']}/{s['challenges']} | {s['defensible']}/{s['attempts']} | {s['false_alarms']}/{n} | {s['failed']} ({s['control_failed']} controls) | {s['seconds']:.3f} | {s['control_seconds']:.3f} | {s['tokens']} | {s['usd']:.8f}"
        )
    return "\n".join(
        lines
        + [
            "",
            "Usage excludes failed calls and is a lower bound when calls fail. Latencies are totals including failures.",
            "",
        ]
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("batch")
    p.add_argument("prefix")
    p.add_argument("--reviews")
    p.add_argument("--template", action="store_true")
    a = p.parse_args()
    b = read(a.batch)
    require(
        not Path(a.prefix + ".json").exists()
        and (a.template or not Path(a.prefix + ".md").exists()),
        "output already exists",
    )
    if a.template:
        controls = {c["id"] for c in suite() if c["control"]}
        result = dict(
            run=digest(b),
            reviewer="",
            ratings={
                key(r): {
                    "alarm" if r["id"] in controls else "caught": None,
                    "defensible": None,
                    "note": "",
                }
                for r in b["rows"]
                if "error" not in r
            },
        )
    else:
        result = score(b, read(a.reviews) if a.reviews else None)
        Path(a.prefix + ".md").write_text(markdown(result))
    with open(a.prefix + ".json", "x") as f:
        json.dump(result, f, indent=2)
