#!/usr/bin/env python3
"""Turn tested packs (packs/<slug>/pack.json + page.json) into the site's and MCP server's data files.

    python3 scripts/import_packs.py

Writes website/packs-data.json, replaces those datasets in website/corpus-data.json, and writes
website/case-studies/<slug>.json. Raw file locations on the maintainer's disk are dropped;
URLs, dates and hashes stay so anyone can download the same bytes and run packs/<slug>/probe.py.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEBSITE = ROOT / "website"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, value) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def site_note(n: dict, p: dict, sources: dict) -> dict:
    s = sources.get(n.get("source"))
    note = {k: n[k] for k in ("id", "observation", "action", "consequence", "family", "issue_type")}
    note |= {
        "evidence_kind": "publisher" if s else "probe",
        "source_url": s["url"] if s else p["route"]["files"][0]["url"],
        "retrieved": s["retrieved"] if s else p["retrieved"],
        "anchor": "resolved",
        "support": n.get("support", "unjudged"),
        "reproduced": "yes" if n.get("tested") else "not-tried",
    }
    if n.get("quote"):
        note["quote"] = n["quote"]
    if n.get("tested"):
        note["tested"] = {k: n["tested"][k] for k in ("wrong", "right", "unit", "says")}
    return note


def case_study(p: dict, page: dict, notes: list[dict]) -> dict:
    ranked = sorted(notes, key=lambda n: "tested" not in n)
    lead = next(n for n in ranked if n["id"] == page["lead_note"])
    traps = [lead] + [n for n in ranked if n is not lead][:4]
    checks = [f"Compare your total with the published one: {c['what']} is {c['published']:,} {c['unit']}." for c in p["check_figures"][:2]]
    return {
        "slug": p["slug"],
        "headline": page["headline"],
        "problem_slug": page["problem_slug"],
        "problem_title": page["problem_title"],
        "direct_answer": page["direct_answer"],
        "who_uses_it": page["who_uses_it"],
        "top_traps": [
            {
                "id": n["id"],
                "title": page.get("titles", {}).get(n["id"]) or n["observation"].split(". ")[0].rstrip("."),
                "what_happens": n["tested"]["says"] if "tested" in n else n["consequence"],
                "what_to_do": n["action"],
                "source_url": n["source_url"],
                "retrieved": n["retrieved"],
                "evidence_kind": n["evidence_kind"],
            }
            for n in traps
        ],
        "worked_scenario": {
            "question": page["question"],
            "naive_agent_mistake": lead["tested"]["says"] if "tested" in lead else lead["consequence"],
            "receipt_check": lead["action"],
        },
        "agent_checklist": checks + [n["action"] for n in traps],
        "faqs": [{"q": f["question"], "a": f"{f['why']} Use instead: {f['instead']}"} for f in p["not_for"]],
    }


def main() -> int:
    corpus = {d["slug"]: d for d in load(WEBSITE / "corpus-data.json")}
    public = []
    for path in sorted((ROOT / "packs").glob("*/pack.json")):
        p, page = load(path), load(path.parent / "page.json")
        sources = {s["id"]: s for s in p["sources"]}
        notes = [site_note(n, p, sources) for n in p["notes"] if not n.get("hold")]
        corpus[p["slug"]] = {
            "slug": p["slug"], "title": p["title"], "publisher": p["publisher"], "domain": p["domain"],
            "home_url": p["home_url"], "count": len(notes), "items": notes,
        }
        figures = []
        for c in p["check_figures"]:
            s = sources[c["source"]]
            figures.append({k: c.get(k) for k in ("what", "computed", "published", "unit", "difference")} | {"published_url": s["url"]})
        route = dict(p["route"], files=[{k: f[k] for k in ("url", "sha256", "bytes", "retrieved")} for f in p["route"]["files"]])
        public.append({k: p[k] for k in ("slug", "edition", "retrieved", "shape", "answers", "not_for", "unknowns")} | {"route": route, "check_figures": figures})
        dump(WEBSITE / "case-studies" / f"{p['slug']}.json", case_study(p, page, notes))
    dump(WEBSITE / "packs-data.json", public)
    dump(WEBSITE / "corpus-data.json", list(corpus.values()))
    print(f"imported {len(public)} packs; corpus now {len(corpus)} datasets, {sum(d['count'] for d in corpus.values())} notes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
