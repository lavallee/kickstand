#!/usr/bin/env python3
"""Run an analysis script and write down what actually ran, for an editor (stdlib only, no network, nothing uploaded).

  python3 mcp/record.py analysis.py --question "How many..." --answer 12 --out record.md

The record is made from the run, not from anybody's description of it. It lists the files the script really opened and whether
each one is whole. It cannot show that the answer is right.
"""

from __future__ import annotations

import argparse
import bz2
import datetime
import gzip
import hashlib
import json
import lzma
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SLOW = 30  # seconds: a script slower than this is run once, not twice
OPENERS = {".gz": gzip.open, ".xz": lzma.open, ".bz2": bz2.open}
# Runs the script with a hook that notes each file it opens. Files opened by a separate program, or by a library's own
# compiled code, are not seen; names written in the script are added to cover most of those.
WATCH = """
import json, os, runpy, sys
log, script = sys.argv[1:3]
seen = {}
def hook(event, args):
    if event == "open" and isinstance(args[0], (str, bytes)):
        seen[os.path.abspath(os.fsdecode(args[0]))] = bool((args[2] or 0) & (os.O_WRONLY | os.O_RDWR)) or None
    elif event == "sqlite3.connect":
        seen[os.path.abspath(os.fsdecode(args[0]))] = None
sys.addaudithook(hook)
sys.argv = [script]
sys.path[0] = os.path.dirname(os.path.abspath(script))
try:
    runpy.run_path(script, run_name="__main__")
finally:
    found = [[p for p, w in list(seen.items()) if not w], [p for p, w in list(seen.items()) if w]]
    with open(log, "w") as f:
        json.dump(found, f)
"""


def look(path: Path) -> tuple[str, str]:
    """One pass over a file: (a line describing it, what is wrong with it or ''). Reading a compressed file to its end shows it is whole."""
    h, lines, problem = hashlib.sha256(), 0, ""
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    kind = path.suffix.lower()
    text = path.name.lower().removesuffix(kind if kind in OPENERS else "").endswith((".csv", ".tsv", ".txt"))
    try:
        if kind == ".zip":
            with zipfile.ZipFile(path) as z:
                bad = z.testzip()
            problem = f"damaged inside: {bad}" if bad else ""
        elif kind in OPENERS or text:
            with OPENERS.get(kind, open)(path, "rb") as f:
                while block := f.read(1 << 22):
                    lines += block.count(b"\n")
    except (EOFError, OSError, lzma.LZMAError, zlib.error, zipfile.BadZipFile) as e:
        problem = f"cut short or damaged ({e})"
    out = f"- **{path.name}**, {path.stat().st_size:,} bytes, sha256 `{h.hexdigest()[:16]}`"
    if problem:
        out += f": **NOT WHOLE, {problem}**"
    elif text:
        out += f": {lines:,} lines"
    return out, problem


def run(script: Path) -> tuple[int, str, list[list[str]]]:
    with tempfile.TemporaryDirectory() as d:
        log = Path(d) / "opened.json"
        p = subprocess.run([sys.executable, "-c", WATCH, str(log), str(script)], capture_output=True, text=True, timeout=900)
        opened = json.loads(log.read_text()) if log.exists() else [[], []]
    return p.returncode, (p.stdout + ("\n" + p.stderr if p.returncode else "")).strip(), opened


def data_files(opened: list[list[str]], source: str, given: list[Path], script: Path) -> list[Path]:
    """The files the script opened, those it names, and those the person listed. Python's own files are left out."""
    skip = ("/usr/", "/proc/", "/sys/", "/dev/", "/etc/", os.path.abspath(sys.prefix) + os.sep, os.path.abspath(sys.base_prefix) + os.sep)
    named = re.findall(r"""["']([^"'\n]+\.(?:csv|tsv|xlsx?|txt|dat|zip|json|parquet|db|sqlite|dta|sav)(?:\.(?:gz|xz|bz2))?)["']""", source)
    read, written = opened
    out = {}
    for p in [*given, *(Path(x) for x in read if not x.startswith(skip)), *(Path(x) for x in named if os.path.abspath(x) not in written)]:
        if p.is_file() and p.suffix not in (".py", ".pyc", ".so", ".pth") and "site-packages" not in p.parts and p.resolve() != script.resolve():
            out.setdefault(p.resolve(), p)
    return list(out.values())


def printed(answer: str, output: str) -> bool:
    """Is the claimed answer among the figures the script printed? Rounding to the digits claimed is allowed."""
    m = re.fullmatch(r"-?[\d,]*\.?\d+", answer.replace("$", "").replace("%", "").strip())
    if not m:
        return answer.strip().lower() in output.lower()
    want, places = float(m[0].replace(",", "")), len(m[0].partition(".")[2])
    return any(abs(round(float(x.replace(",", "")), places) - want) < 1e-9 for x in re.findall(r"-?\d[\d,]*\.?\d*", output) if x.strip(","))


def record(script: Path, data: list[Path], question: str = "", answer: str = "") -> tuple[str, dict]:
    source = script.read_text(encoding="utf-8", errors="replace")
    began = time.monotonic()
    code, first, opened = run(script)
    took = time.monotonic() - began
    files = data_files(opened, source, data, script)
    with ThreadPoolExecutor(4) as pool:
        second = pool.submit(run, script) if took <= SLOW else None
        looked = list(pool.map(look, files))
        same = second.result()[:2] == (code, first) if second else None
    warned = [x.strip() for x in first.splitlines() if re.search(r"warn|truncat|corrupt|incomplete|cut short|damaged", x, re.I)][:5]
    facts = {
        "ran": code == 0,
        "same_twice": same,
        "answer_printed": bool(answer) and code == 0 and printed(answer, first),
        "files_whole": not any(problem for _, problem in looked),
        "no_warnings": not warned,
        "files": [str(f) for f in files],
    }
    yes = lambda b: "yes" if b else "NO"
    out = ["# What ran", "", "This shows how the answer was made. It does not show that the answer is right: a script can run cleanly and still be wrong.", ""]
    if question:
        out += [f"**Question:** {question}", ""]
    if answer:
        out += [f"**Answer given:** {answer}", ""]
    out += [
        f"- The script ran without an error: **{yes(facts['ran'])}**",
        f"- Run twice, it printed the same thing: **{'not checked, it takes ' + format(took, '.0f') + ' seconds' if same is None else yes(same)}**",
        *([f"- The answer given is in what it printed: **{yes(facts['answer_printed'])}**"] if answer else []),
        f"- Every compressed file it used can be read to the end: **{yes(facts['files_whole'])}**",
        *([f"- **It printed a warning. Read this first:** {' / '.join(warned)[:600]}"] if warned else []),
        "",
        "## Before you rely on it",
        "",
        "- Does the script answer the question that was asked, for the right people, place and dates?",
        "- Does a total from it match one the publisher prints?",
        "- Look up two or three of the results by hand in the publisher's own search page or report.",
        "- What was left out, and would it change the answer?",
        "",
        "## Files it used",
        "",
        *([line for line, _ in looked] or ["- None seen. Ask which files the script reads."]),
        "",
        "## What it printed",
        "",
        "```",
        first[:4000],
        "```",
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
    a.add_argument("--data", nargs="*", type=Path, default=[], help="files to list even if the script does not open them")
    a.add_argument("--question", default="")
    a.add_argument("--answer", default="")
    a.add_argument("--out", type=Path)
    x = a.parse_args()
    text, facts = record(x.script, x.data, x.question, x.answer)
    x.out.write_text(text, encoding="utf-8") if x.out else print(text)
    # 0 means only that nothing went wrong with the run and its files, never that the answer is right
    raise SystemExit(0 if all(facts[k] for k in ("ran", "files_whole", "no_warnings")) and facts["same_twice"] is not False and (facts["answer_printed"] or not x.answer) else 1)
