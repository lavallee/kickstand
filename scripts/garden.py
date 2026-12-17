#!/usr/bin/env python3
"""Kickstand Automated Gardening (v1) — link-rot, redirect, and staleness audit.

Checks every unique official source_url in website/corpus-data.json concurrently
using a generic non-PII User-Agent, flags broken/redirected/stale notes, and
writes a deterministic JSON health report.
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CORPUS_PATH = REPO_ROOT / "website" / "corpus-data.json"
REPORT_PATH = REPO_ROOT / "website" / "garden-report.json"
UA = "Kickstand-Garden/1.0 (+https://kickstand.fyi)"


def check_url(url: str) -> dict:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return {"url": url, "status": resp.status, "final_url": resp.geturl(), "ok": 200 <= resp.status < 400}
    except urllib.error.HTTPError as e:
        if e.code in (403, 405, 429):
            # Fallback to lightweight GET for servers that reject HEAD
            try:
                req_get = urllib.request.Request(url, method="GET", headers={"User-Agent": UA, "Range": "bytes=0-1024"})
                with urllib.request.urlopen(req_get, timeout=12) as resp:
                    return {"url": url, "status": resp.status, "final_url": resp.geturl(), "ok": 200 <= resp.status < 400}
            except urllib.error.HTTPError as e2:
                return {"url": url, "status": e2.code, "final_url": url, "ok": e2.code in (403, 429), "note": f"HTTP {e2.code} (bot-gated or rate-limited)"}
            except Exception as e2:
                return {"url": url, "status": 0, "final_url": url, "ok": False, "note": str(e2)[:120]}
        return {"url": url, "status": e.code, "final_url": url, "ok": False, "note": f"HTTP {e.code}"}
    except Exception as e:
        return {"url": url, "status": 0, "final_url": url, "ok": False, "note": str(e)[:120]}


def main() -> int:
    corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    today = dt.date.today()
    urls = sorted({it["source_url"] for ds in corpus for it in ds["items"] if it.get("source_url")})
    total_items = sum(len(ds["items"]) for ds in corpus)

    stale_items = []
    for ds in corpus:
        for it in ds["items"]:
            ret = it.get("retrieved", "")
            try:
                age = (today - dt.date.fromisoformat(ret)).days
                if age > 180:
                    stale_items.append({"dataset": ds["slug"], "id": it["id"], "retrieved": ret, "age_days": age})
            except ValueError:
                stale_items.append({"dataset": ds["slug"], "id": it["id"], "retrieved": ret, "age_days": -1})

    print(f"Gardening {len(corpus)} datasets, {total_items} items, {len(urls)} unique official URLs...")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(check_url, urls):
            results.append(r)

    ok_count = sum(1 for r in results if r["ok"])
    redirected = [r for r in results if r["ok"] and r["final_url"].rstrip("/") != r["url"].rstrip("/")]
    broken = [r for r in results if not r["ok"]]

    report = {
        "checked_at": today.isoformat(),
        "datasets": len(corpus),
        "items": total_items,
        "unique_urls": len(urls),
        "urls_reachable": ok_count,
        "urls_redirected": len(redirected),
        "urls_broken": len(broken),
        "stale_over_180d": len(stale_items),
        "broken_details": broken[:25],
        "redirected_sample": redirected[:15],
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Garden complete: {ok_count}/{len(urls)} unique official URLs reachable, "
        f"{len(redirected)} redirected, {len(broken)} broken/unreachable, {len(stale_items)} stale (>180d)."
    )
    print(f"Report written to {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
