#!/usr/bin/env python3
"""Kickstand Local MCP Server (stdlib-only, zero telemetry, offline-first).

Exposes Kickstand's v1 civic-data caveat library, trusted civic consolidators wayfinding
directory, and show-your-work check skill to any MCP-compatible agent harness (Claude Code,
Codex, Cursor, or local Ollama/LM Studio runners).

Tools exposed:
- kickstand_start: From a plain-English question to the official file, a total to check against, and the traps that matter.
- kickstand_list_datasets: List all covered civic datasets and note counts.
- kickstand_search_caveats: Search caveats by dataset slug, v1 issue family, or keyword.
- kickstand_find_consolidators: Wayfind to vetted civic-data consolidation/enrichment projects (e.g. OpenElections, IPUMS/NHGIS, Urban Institute Education Data Portal) with open lineage and provenance.
- kickstand_show_your_work_skill: Return the show-your-work check instructions.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from search import Index  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
CONSOLIDATORS_PATH = REPO_ROOT / "website" / "consolidators-data.json"
SKILL_PATH = REPO_ROOT / "skills" / "editors-receipt" / "SKILL.md"

INDEX = Index()
CORPUS = INDEX.corpus
CONSOLIDATORS = json.loads(CONSOLIDATORS_PATH.read_text(encoding="utf-8")) if CONSOLIDATORS_PATH.is_file() else []
SKILL_TEXT = SKILL_PATH.read_text(encoding="utf-8") if SKILL_PATH.is_file() else ""

TOOLS = [
    {
        "name": "kickstand_start",
        "description": "Call this first, before searching the web or downloading anything, when a question needs US public or civic data. Takes the question in plain English and returns the most likely official datasets, how to get the right file, a published total to check your work against, what the data cannot answer, and the notes that matter for this question.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "question": {"type": "string", "description": "The question as the person asked it, or a dataset name or URL."},
                "limit": {"type": "integer", "description": "How many datasets to return (default 3, max 5)."},
            },
            "required": ["question"],
            "additionalProperties": False,
        },
    },
    {
        "name": "kickstand_list_datasets",
        "description": "List all public civic datasets in Kickstand's offline v1 caveat library with publisher, domain, and cited note counts.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "kickstand_search_caveats",
        "description": "Search Kickstand's offline civic-data notes, best match first, in ordinary words or by dataset slug and v1 issue family.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "dataset": {"type": "string", "description": "Optional dataset slug (e.g. acs-5year, bls-qcew, hmda, fec-bulk)."},
                "family": {"type": "string", "description": "Optional v1 issue family slug (e.g. missing-and-suppression, rows-and-duplicates)."},
                "query": {"type": "string", "description": "Ordinary words or a code, e.g. 'compare ACS years', 'suppressed employment', -9999."},
                "limit": {"type": "integer", "description": "Max items to return (default 8, max 50)."},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "kickstand_find_consolidators",
        "description": "Find trusted civic-data consolidation & enrichment projects (e.g. OpenElections, IPUMS/NHGIS, Urban Institute Education Data Portal, OpenStates) that normalize fragmented government records with verifiable open lineage and provenance.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Optional topic, domain, or keyword (e.g. elections, precinct, census, schools, policing, eviction, 990, zoning, sanctions)."},
                "domain": {"type": "string", "description": "Optional domain filter (e.g. Elections, Education, Policing, Housing)."},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "kickstand_show_your_work_skill",
        "description": "Return Kickstand's plain-English show-your-work check instructions (Editor's Receipt format) to attach beside civic-data answers.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def handle_tool_call(name: str, args: dict) -> str:
    if name == "kickstand_list_datasets":
        rows = [
            {
                "slug": d["slug"],
                "title": d["title"],
                "publisher": d["publisher"],
                "domain": d["domain"],
                "home_url": d["home_url"],
                "notes": len(d["items"]),
            }
            for d in CORPUS
        ]
        return json.dumps({"datasets": rows, "total_notes": sum(r["notes"] for r in rows)}, indent=2)

    if name == "kickstand_start":
        found = INDEX.start(args.get("question") or "", min(max(int(args.get("limit") or 3), 1), 5))
        note = "" if found else "Kickstand lists no dataset for this. That is not evidence that none exists."
        return json.dumps({"datasets": found, "note": note}, indent=2, ensure_ascii=False)

    if name == "kickstand_search_caveats":
        matches = INDEX.find_notes(
            query=(args.get("query") or "").strip(),
            dataset=(args.get("dataset") or "").strip(),
            family=(args.get("family") or "").strip().lower(),
            limit=min(max(int(args.get("limit") or 8), 1), 50),
        )
        note = "" if matches else "No matching notes. That is not evidence that the data is clean."
        return json.dumps({"count": len(matches), "caveats": matches, "note": note}, indent=2, ensure_ascii=False)

    if name == "kickstand_find_consolidators":
        q = (args.get("query") or "").strip().lower()
        dom = (args.get("domain") or "").strip().lower()
        out = []
        for c in CONSOLIDATORS:
            if dom and dom not in c.get("domain", "").lower():
                continue
            blob = " ".join(
                str(c.get(k, "")) for k in ("slug", "name", "steward", "domain", "replaces_raw", "what_it_does", "provenance", "caveats")
            ).lower()
            if q and q not in blob:
                continue
            out.append(c)
        return json.dumps({"count": len(out), "consolidators": out}, indent=2)

    if name == "kickstand_show_your_work_skill":
        return SKILL_TEXT

    raise ValueError(f"Unknown tool: {name}")


def send(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if method == "initialize":
            send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "kickstand-mcp", "version": "1.0.0"},
                    },
                }
            )
        elif method == "notifications/initialized":
            continue
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            try:
                text = handle_tool_call(params.get("name", ""), params.get("arguments") or {})
                send(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": text}]},
                    }
                )
            except Exception as e:
                send(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"isError": True, "content": [{"type": "text", "text": str(e)}]},
                    }
                )
        elif req_id is not None:
            send({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
