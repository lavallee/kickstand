#!/usr/bin/env python3
"""Run an analysis script and write down what actually ran, for an editor (stdlib only, no network, nothing uploaded).

  python3 mcp/record.py analysis.py --data prep/orgs.csv payments.csv --question "How many..." --answer 12 --out record.md

The record is made from the run, not from anybody's description of it. It shows that the script gives the answer from these files.
It cannot show that the script asks the right question.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import gzip
import hashlib
import re
import subprocess
import sys
from pathlib import Path


def describe(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    out = f"- **{path.name}**, {path.stat().st_size:,} bytes, sha256 `{h.hexdigest()[:16]}`"
    name = path.name.lower()
    if name.endswith((".csv", ".csv.gz")):
        with (gzip.open if name.endswith(".gz") else open)(path, "rt", encoding="utf-8", errors="replace", newline="") as f:
            rows = csv.reader(f)
            head = next(rows, [])
            out += f": {sum(1 for _ in rows):,} rows, {len(head)} columns"
    return out


def run(script: Path) -> tuple[int, str]:
    p = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=900)
    return p.returncode, (p.stdout + ("\n" + p.stderr if p.returncode else "")).strip()


def printed(answer: str, output: str) -> bool:
    """Is the claimed answer among the figures the script printed? Rounding to the digits claimed is allowed."""
    m = re.fullmatch(r"-?[\d,]*\.?\d+", answer.replace("$", "").replace("%", "").strip())
    if not m:
        return answer.strip().lower() in output.lower()
    want, places = float(m[0].replace(",", "")), len(m[0].partition(".")[2])
    return any(abs(round(float(x.replace(",", "")), places) - want) < 1e-9 for x in re.findall(r"-?\d[\d,]*\.?\d*", output) if x.strip(","))


def record(script: Path, data: list[Path], question: str = "", answer: str = "") -> tuple[str, dict]:
    code, first = run(script)
    again = run(script)
    source = script.read_text(encoding="utf-8", errors="replace")
    unnamed = sorted({m for m in re.findall(r"[\w./-]+\.(?:csv|xlsx?|txt|dat|zip|json|parquet)(?:\.gz)?\b", source) if Path(m).name not in {d.name for d in data}})
    facts = {"ran": code == 0, "same_twice": again == (code, first), "answer_printed": bool(answer) and code == 0 and printed(answer, first), "other_files": unnamed}
    yes = lambda b: "yes" if b else "NO"
    out = ["# What ran", ""]
    if question:
        out += [f"**Question:** {question}", ""]
    if answer:
        out += [f"**Answer given:** {answer}", ""]
    out += [
        f"- The script ran without an error: **{yes(facts['ran'])}**",
        f"- Run twice, it gave the same result: **{yes(facts['same_twice'])}**",
        *([f"- The answer given is in what it printed: **{yes(facts['answer_printed'])}**"] if answer else []),
        *([f"- It names files not listed below: {', '.join(unnamed)}"] if unnamed else []),
        "",
        "## Files used",
        "",
        *[describe(d) for d in data],
        "",
        "## What it printed",
        "",
        "```",
        first[:4000],
        "```",
        "",
        "## Still for a person to check",
        "",
        "- Does the script answer the question that was asked, for the right people, place and dates?",
        "- Does a total from it match one the publisher prints?",
        "- What was left out, and would it change the answer?",
        "",
        "## The script",
        "",
        "```python",
        source.strip(),
        "```",
        "",
        f"Made {datetime.date.today()} on this computer. This record names your files and shows your script, so treat it as confidential if they are.",
    ]
    return "\n".join(out) + "\n", facts


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("script", type=Path)
    a.add_argument("--data", nargs="*", type=Path, default=[])
    a.add_argument("--question", default="")
    a.add_argument("--answer", default="")
    a.add_argument("--out", type=Path)
    x = a.parse_args()
    text, facts = record(x.script, x.data, x.question, x.answer)
    x.out.write_text(text, encoding="utf-8") if x.out else print(text)
    raise SystemExit(0 if facts["ran"] and facts["same_twice"] and (facts["answer_printed"] or not x.answer) else 1)
