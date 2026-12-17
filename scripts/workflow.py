#!/usr/bin/env python3
"""Kickstand Pipeline Workflow CLI (stdlib-only).

Unified workflow to inspect the dataset funnel, validate Kickstand v1 records,
run automated link/freshness gardening, generate spare-AI-credit harvest prompts
for any planned dataset, and validate candidate notes for promotion to Live.

Usage:
  python3 scripts/workflow.py status
  python3 scripts/workflow.py validate
  python3 scripts/workflow.py garden
  python3 scripts/workflow.py prompt <dataset-slug>
  python3 scripts/workflow.py promote <dataset-slug> <candidate-notes.json>
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
WEBSITE_DIR = REPO_ROOT / "website"
CORPUS_PATH = WEBSITE_DIR / "corpus-data.json"
ROADMAP_PATH = WEBSITE_DIR / "roadmap-data.json"
GARDEN_REPORT_PATH = WEBSITE_DIR / "garden-report.json"

sys.path.insert(0, str(WEBSITE_DIR))
from taxonomy_v1 import FAMILY_BY_SLUG, ISSUE_TYPE_BY_SLUG  # noqa: E402


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def format_taxonomy_cheatsheet() -> str:
    by_fam: dict[str, list[str]] = {fam: [] for fam in FAMILY_BY_SLUG}
    for slug, meta in ISSUE_TYPE_BY_SLUG.items():
        by_fam[meta["family"]].append(slug)
    lines = []
    for fam, types in by_fam.items():
        lines.append(f"- {fam}: {', '.join(types)}")
    return "\n".join(lines)


def build_harvest_prompt(ds: dict) -> str:
    today = dt.date.today().isoformat()
    fams = ", ".join(ds.get("likely_v1_families", []))
    cq = ds.get("civic_questions", {})
    tax = format_taxonomy_cheatsheet()
    return f"""You are helping contribute verified public-data caveats to Kickstand (https://kickstand.fyi) for:

Dataset: {ds['title']} (`{ds['slug']}`)
Publisher: {ds['publisher']}
Official URL: {ds['official_url']}
Geography / Cadence: {ds.get('geo_granularity', '')} / {ds.get('cadence', '')}
Initial gotcha lead to verify: {ds.get('known_gotcha_hint', '')}
Likely Kickstand v1 issue families: {fams}

Example civic questions this dataset answers:
- Journalist: {cq.get('journalist', '')}
- Policy / Nonprofit: {cq.get('analyst_nonprofit', '')}
- Everyday / AI User: {cq.get('ambient_ai', '')}

TASK:
Research ONLY official publisher documentation, codebooks, release notes, errata, and well-known public loaders for this dataset.
Produce 8–10 high-impact, verified Kickstand v1 JSON notes in a single JSON array.

RESEARCH BUDGET (FOLLOW STRICTLY):
- Make at most 3 targeted web searches or page fetches on the official publisher domain.
- Do NOT download large PDFs or crawl more than 3 pages.
- Once you have 8–10 verified caveats with live official URLs, immediately output the JSON array.

STRICT RULES:
1. Public evidence ONLY. Every note MUST include a verbatim official `source_url` you actually checked today (`retrieved`: "{today}"). Never invent URLs or findings.
2. Every `family` and `issue_type` MUST come from the exact Kickstand v1 list below (and `issue_type` must belong to its listed `family`). Do NOT use a `kind` field.
3. Focus on caveats that silently cause wrong numbers: suppressed zeros, sentinel codes, aggregate/subtotal double-counting, overlapping time windows, series breaks, boundary changes, unit/scale traps, API defaults, and missing confounders.
4. Keep `observation` and `action` concise, plain English, and directly actionable.

VALID KICKSTAND V1 TAXONOMY (`family`: `issue_type`s):
{tax}

OUTPUT SCHEMA (JSON array):
[
  {{
    "id": "{ds['slug']}-01",
    "family": "<valid v1 family slug>",
    "issue_type": "<valid v1 issue_type slug>",
    "observation": "<1-2 sentence verified fact about what goes wrong>",
    "action": "<1-2 sentence concrete check or filter to apply>",
    "source_url": "<verbatim official URL>",
    "retrieved": "{today}",
    "evidence_kind": "publisher"
  }}
]

When finished, validate your JSON with:
  python3 scripts/workflow.py promote {ds['slug']} path/to/notes.json
"""


def cmd_status(_args: argparse.Namespace) -> int:
    corpus = load_json(CORPUS_PATH)
    roadmap = load_json(ROADMAP_PATH) if ROADMAP_PATH.is_file() else []
    live_slugs = {d["slug"] for d in corpus}
    planned = [r for r in roadmap if r["slug"] not in live_slugs]
    total_notes = sum(len(d["items"]) for d in corpus)
    p_counts = Counter(r["priority"] for r in planned)

    print("=== Kickstand Pipeline Status ===")
    print(f"Live datasets (kickstand.fyi):  {len(corpus)} datasets, {total_notes} cited v1 notes")
    print(f"Planned US funnel (roadmap):    {len(planned)} datasets (P1={p_counts['P1-next-wave']}, P2={p_counts['P2-high-value']}, P3={p_counts['P3-long-tail']})")
    print(f"Total public dataset pages:     {len(corpus) + len(planned)}")

    if GARDEN_REPORT_PATH.is_file():
        g = load_json(GARDEN_REPORT_PATH)
        print(
            f"Latest garden audit ({g['checked_at']}): "
            f"{g['urls_reachable']}/{g['unique_urls']} official URLs reachable, "
            f"{g['urls_redirected']} redirected, {g['urls_broken']} broken, {g['stale_over_180d']} stale (>180d)"
        )
    return 0


def cmd_validate(_args: argparse.Namespace) -> int:
    rc = subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "validate_v1.py")]).returncode
    if rc != 0:
        return rc
    if ROADMAP_PATH.is_file():
        roadmap = load_json(ROADMAP_PATH)
        seen = set()
        errs = []
        for r in roadmap:
            slug = r.get("slug", "")
            if not slug or slug in seen:
                errs.append(f"Duplicate or missing roadmap slug: {slug!r}")
            seen.add(slug)
            for fam in r.get("likely_v1_families", []):
                if fam not in FAMILY_BY_SLUG:
                    errs.append(f"roadmap/{slug}: invalid family {fam!r}")
            if not r.get("official_url", "").startswith("http"):
                errs.append(f"roadmap/{slug}: missing/invalid official_url")
        if errs:
            print(f"Roadmap validation FAILED ({len(errs)} errors):", file=sys.stderr)
            for e in errs[:20]:
                print(f"  - {e}", file=sys.stderr)
            return 1
        print(f"Validated {len(roadmap)} roadmap entries: 0 errors.")
    return 0


def cmd_garden(_args: argparse.Namespace) -> int:
    return subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "garden.py")]).returncode


def cmd_prompt(args: argparse.Namespace) -> int:
    roadmap = load_json(ROADMAP_PATH)
    by_slug = {r["slug"]: r for r in roadmap}
    if args.slug not in by_slug:
        print(f"Unknown dataset slug {args.slug!r}. Try one of: {', '.join(sorted(by_slug)[:12])}...", file=sys.stderr)
        return 1
    print(build_harvest_prompt(by_slug[args.slug]))
    return 0


def cmd_promote(args: argparse.Namespace) -> int:
    notes_path = Path(args.notes_file)
    if not notes_path.is_file():
        print(f"File not found: {notes_path}", file=sys.stderr)
        return 1
    notes = load_json(notes_path)
    if not isinstance(notes, list) or not notes:
        print("Expected a non-empty JSON array of Kickstand v1 note objects.", file=sys.stderr)
        return 1
    errs = []
    for i, it in enumerate(notes, 1):
        iid = it.get("id", f"#{i}")
        if "kind" in it:
            errs.append(f"{iid}: legacy Ergo 'kind' field not allowed; use family + issue_type")
        fam = it.get("family")
        itype = it.get("issue_type")
        if fam not in FAMILY_BY_SLUG:
            errs.append(f"{iid}: invalid family {fam!r}")
        if itype not in ISSUE_TYPE_BY_SLUG:
            errs.append(f"{iid}: invalid issue_type {itype!r}")
        elif ISSUE_TYPE_BY_SLUG[itype]["family"] != fam:
            errs.append(f"{iid}: family {fam!r} does not match issue_type {itype!r}")
        for req in ("observation", "action", "source_url", "retrieved"):
            if not str(it.get(req, "")).strip():
                errs.append(f"{iid}: missing required field {req!r}")
        if not str(it.get("source_url", "")).startswith("http"):
            errs.append(f"{iid}: source_url must be an http(s) URL")
    if errs:
        print(f"Promotion check FAILED for {args.slug} ({len(errs)} error(s)):", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print(
        f"READY TO PROMOTE `{args.slug}`: {len(notes)} valid Kickstand v1 notes "
        f"across {len({n['issue_type'] for n in notes})} issue types (0 schema errors)."
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Kickstand dataset pipeline workflow CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="Show pipeline funnel status and latest garden health")
    sub.add_parser("validate", help="Validate live corpus, roadmap, and open eval cases")
    sub.add_parser("garden", help="Check all official publisher URLs for link rot and staleness")
    p_prompt = sub.add_parser("prompt", help="Print a ready-to-run spare-AI-credits harvest prompt for a dataset slug")
    p_prompt.add_argument("slug", help="Dataset slug from roadmap-data.json (e.g. epa-tri, openfema-nfip)")
    p_promote = sub.add_parser("promote", help="Validate candidate v1 notes for promoting a planned dataset to Live")
    p_promote.add_argument("slug", help="Dataset slug")
    p_promote.add_argument("notes_file", help="Path to JSON array of candidate Kickstand v1 notes")

    args = ap.parse_args()
    dispatch = {
        "status": cmd_status,
        "validate": cmd_validate,
        "garden": cmd_garden,
        "prompt": cmd_prompt,
        "promote": cmd_promote,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
