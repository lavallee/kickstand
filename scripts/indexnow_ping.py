#!/usr/bin/env python3
"""Submit kickstart.fyi URLs to IndexNow (Bing, ChatGPT search, Yandex).

Usage:
  python3 scripts/indexnow_ping.py --dry-run
  python3 scripts/indexnow_ping.py
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent.parent / "website" / "site"
HOST = "kickstand.fyi"
KEY = "7f4e9c2a1b8d4e6f9a3c5d7e8b2a1f4c"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
CHILD_SITEMAPS = [
    "sitemap-core.xml",
    "sitemap-datasets-live.xml",
    "sitemap-problems.xml",
    "sitemap-datasets-planned.xml",
]


def collect_urls() -> list[str]:
    urls: list[str] = []
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for name in CHILD_SITEMAPS:
        p = SITE_DIR / name
        if not p.is_file():
            continue
        root = ET.fromstring(p.read_text(encoding="utf-8"))
        for loc in root.findall("sm:url/sm:loc", ns):
            if loc.text:
                urls.append(loc.text.strip())
    return urls


def main() -> int:
    ap = argparse.ArgumentParser(description="Ping IndexNow with kickstart.fyi sitemap URLs")
    ap.add_argument("--dry-run", action="store_true", help="Print payload summary without sending")
    args = ap.parse_args()

    urls = collect_urls()
    if not urls:
        print("No URLs found in child sitemaps; run website/build.py first.", file=sys.stderr)
        return 1
    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    if args.dry_run:
        print(f"DRY RUN: would submit {len(urls)} URLs to https://api.indexnow.org/IndexNow (keyLocation={KEY_LOCATION})")
        return 0

    req = urllib.request.Request(
        "https://api.indexnow.org/IndexNow",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "Kickstand-IndexNow/1.0 (+https://kickstand.fyi)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"IndexNow submitted {len(urls)} URLs -> HTTP {resp.status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
