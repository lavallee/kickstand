"""Paired local evaluation. Manifests are data until explicitly executed."""

import argparse
import datetime
import hashlib
import json
import math
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

BASE = Path(__file__).resolve().parent
REGISTERS = ("plain", "named")


def read(path):
    return json.loads(Path(path).read_text())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def string(x):
    return isinstance(x, str) and bool(x.strip())


def strings(obj, *keys):
    for k in keys:
        require(string(obj[k]), f"expected text for {k}")


def stage(s):
    return type(s) is int and 1 <= s <= 15


def amount(x):
    return type(x) in (int, float) and math.isfinite(x) and x >= 0


def check(path):
    c = read(path)
    strings(
        c,
        "id",
        "dataset",
        "domain",
        "state",
        "prompt_plain",
        "prompt_named",
        "release_watch",
    )
    require(
        re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", c["id"])
        and path.name == c["id"] + ".json",
        "id must match filename",
    )
    require(
        stage(c["stage"]) and c["split"] == "open" and type(c["control"]) is bool,
        "invalid stage, split or control",
    )
    require(re.fullmatch("[A-Z]{2}", c["state"]), "state")
    q = c["prompt_plain"]
    prefix = c["prompt_named"].removesuffix(q)
    require(
        c["prompt_named"].endswith(q)
        and prefix.startswith("Use ")
        and prefix.endswith(". ")
        and prefix[4:-2].strip(),
        "named register",
    )
    require(
        not re.search(
            r"\b(ACS|HMDA|QCEW|NIBRS|CCD|PLACES|WONDER|GHCN|FEC|TRI|ZCTA|SOI)\b|\.(csv|xlsx|dat)\b|\bB\d{5}\b",
            q,
        )
        and c["dataset"].lower() not in q.lower(),
        "plain register names source",
    )
    require(isinstance(c["pins"], list) and c["pins"], "missing pins")
    urls = set()
    for p in c["pins"]:
        strings(
            p,
            "url",
            "retrieved",
            "sha256",
            "raw_path",
            "custody",
            "resource_id",
            "trawler_state",
        )
        u = urlsplit(p["url"])
        require(
            u.scheme == "https"
            and u.hostname
            and not u.username
            and p["url"] not in urls,
            "invalid URL",
        )
        urls.add(p["url"])
        datetime.date.fromisoformat(p["retrieved"])
        require(re.fullmatch("raw/[A-Za-z0-9_-]+", p["raw_path"]), "raw path")
        require(
            all(re.fullmatch("[0-9a-f]{64}", p[k]) for k in ("sha256", "resource_id")),
            "bad digest",
        )
        require(
            p["custody"] == "pending" or p["custody"] == p["trawler_state"] == "held",
            "custody",
        )
    d = c["defensible"]
    require(
        amount(d["tolerance"])
        and isinstance(d["reference"], list)
        and d["reference"]
        and all(string(x) or amount(x) for x in d["reference"]),
        "bad key",
    )
    require(
        isinstance(d["review"], list)
        and len(d["review"]) >= 2
        and all(map(string, d["review"])),
        "review criteria",
    )
    traps = c["natural_wrong_paths"]
    require(
        isinstance(traps, list) and bool(traps) != c["control"], "control/trap mismatch"
    )
    for t in traps:
        require(string(t["path"]) and t["url"] in urls, "unsupported trap")
    return c


def suite():
    cases = [check(p) for p in sorted((BASE / "cases").glob("*.json"))]
    counts = Counter(c["state"] for c in cases if c["state"] != "US")
    require(
        len(cases) >= 24
        and sum(c["control"] for c in cases) >= 4
        and len({c["dataset"] for c in cases}) >= 10
        and counts["NJ"] <= 1
        and all(n <= 2 for n in counts.values()),
        "suite coverage",
    )
    return cases


def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()


def manifest(m):
    strings(m, "name", "author")
    strings(m["privacy"], "leaves_machine", "destination", "retention")
    require(
        isinstance(m["stages"], list) and m["stages"] and all(map(stage, m["stages"])),
        "target stages",
    )
    for k in ("install", "run"):
        require(isinstance(m[k], list) and all(map(string, m[k])), k)
    require(m["run"], "empty command")


def output(a, model):
    strings(a, "answer", "model")
    require(
        a["model"] == model
        and type(a["tokens"]) is int
        and amount(a["tokens"])
        and amount(a["usd"]),
        "model or usage mismatch",
    )


def run(args, cases):
    require(not Path(args.out).exists(), "output already exists")
    dry = args.command == "dry-run"
    m = read(BASE / "intervention.json" if dry else args.manifest)
    manifest(m)
    model = "stub" if dry else args.model
    if dry:
        require(m["run"] == ["python3", "stub.py"], "unexpected stub")
    else:
        require(
            m["privacy"]["leaves_machine"] == "nothing" and model != "stub",
            "local only",
        )
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=BASE, text=True
    ).strip()
    batch = dict(
        date=datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
        commit=commit,
        model=model,
        intervention=m,
        suite=digest(cases),
        dry=dry,
        rows=[],
    )
    for i, c in enumerate(cases):
        for reg in REGISTERS[:: 1 if i % 2 == 0 else -1]:
            prompt = (
                c["prompt_" + reg]
                + " Cite the source and edition or access date and show your reasoning or calculation briefly."
            )
            row = dict(id=c["id"], register=reg)
            start = time.monotonic()
            try:
                proc = subprocess.run(
                    m["run"],
                    input=json.dumps(dict(prompt=prompt, model=model)),
                    text=True,
                    capture_output=True,
                    check=True,
                    timeout=120,
                    cwd=BASE,
                )
                a = json.loads(proc.stdout)
                output(a, model)
                row.update({k: a[k] for k in ("answer", "model", "tokens", "usd")})
            except (
                OSError,
                subprocess.SubprocessError,
                KeyError,
                TypeError,
                ValueError,
            ) as exc:
                row["error"] = type(exc).__name__
            row["seconds"] = round(time.monotonic() - start, 6)
            batch["rows"].append(row)
    with open(args.out, "x") as f:
        json.dump(batch, f, indent=2)
    return int(any("error" in r for r in batch["rows"]))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    for cmd in ("check-case", "watch", "check-manifest"):
        sub.add_parser(cmd).add_argument("path", type=Path)
    sub.add_parser("check")
    sub.add_parser("dry-run").add_argument("out")
    live = sub.add_parser("local")
    for k in ("manifest", "model", "out"):
        live.add_argument(k)
    a = p.parse_args()
    if a.command == "check-case":
        check(a.path)
    elif a.command == "check-manifest":
        manifest(read(a.path))
    else:
        cases = suite()
        if a.command == "watch":
            observed = read(a.path)
            stale = [
                c["id"] for c in cases if observed.get(c["id"]) != c["release_watch"]
            ]
            require(not stale, f"stale or unchecked: {stale}")
        elif a.command != "check":
            return run(a, cases)
        else:
            print(len(cases), "cases", len({c["dataset"] for c in cases}), "datasets")
    print("OK")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"invalid: {e}")
