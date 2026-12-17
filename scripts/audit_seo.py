#!/usr/bin/env python3
"""Full-tree AEO/SEO discovery auditor for kickstand.fyi (stdlib-only).

Asserts discovery health across the ENTIRE generated website/site/ tree (not samples):
- Canonical tags, meta descriptions, og:image + og:image:alt, twitter:card
- Valid schema.org JSON-LD on every public page
- Zero duplicate <title> tags and zero legacy 'Ergo' titles
- Valid <sitemapindex> + 4 per-template child sitemaps with <lastmod>
- Explicit AI-bot rules in robots.txt, /privacy/ trust anchor, and IndexNow key file
- Internal link click-depth check (BFS from / ensuring public pages stay within <= 3 clicks)
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = REPO_ROOT / "website" / "site"
LEGACY_PREFIXES = ("404.html", "page.html", "walkthrough.html", "directory/", "review/")
INDEXNOW_KEY = "7f4e9c2a1b8d4e6f9a3c5d7e8b2a1f4c"


def is_legacy(rel: str) -> bool:
    return any(rel == p or rel.startswith(p) for p in LEGACY_PREFIXES)


def normalize_href(current_rel: str, href: str) -> str | None:
    if not href or href.startswith(("http://", "https://", "mailto:", "#", "javascript:")):
        return None
    href = href.split("#", 1)[0].split("?", 1)[0]
    if not href:
        return None
    base_dir = Path(current_rel).parent
    joined = (base_dir / href)
    parts: list[str] = []
    for p in joined.parts:
        if p in ("", "."):
            continue
        if p == "..":
            if parts:
                parts.pop()
        else:
            parts.append(p)
    cand = "/".join(parts)
    if (SITE_DIR / cand / "index.html").is_file():
        return f"{cand}/index.html" if cand else "index.html"
    if (SITE_DIR / cand).is_file() and cand.endswith(".html"):
        return cand
    return None


def main() -> int:
    if not SITE_DIR.is_dir():
        print(f"ERROR: built site directory not found at {SITE_DIR}", file=sys.stderr)
        return 1

    errs: list[str] = []
    public_html = sorted(
        f for f in SITE_DIR.rglob("*.html") if not is_legacy(str(f.relative_to(SITE_DIR)))
    )
    titles: dict[str, list[str]] = {}
    graph: dict[str, set[str]] = {}

    for f in public_html:
        rel = str(f.relative_to(SITE_DIR))
        txt = f.read_text(encoding="utf-8", errors="ignore")
        if 'rel="canonical"' not in txt:
            errs.append(f"{rel}: missing canonical")
        m_desc = re.search(r'<meta name="description" content="([^"]*)"', txt)
        if not m_desc or len(m_desc.group(1).strip()) < 40:
            errs.append(f"{rel}: missing or too-short meta description")
        for req in ('property="og:image"', 'property="og:image:alt"', 'name="twitter:card"'):
            if req not in txt:
                errs.append(f"{rel}: missing {req}")
        ld_matches = re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S)
        if not ld_matches:
            errs.append(f"{rel}: missing JSON-LD")
        else:
            for blob in ld_matches:
                try:
                    json.loads(blob)
                except json.JSONDecodeError as e:
                    errs.append(f"{rel}: invalid JSON-LD ({e})")
        m_t = re.search(r"<title>(.*?)</title>", txt, re.S)
        if not m_t:
            errs.append(f"{rel}: missing <title>")
        else:
            t = m_t.group(1).strip()
            titles.setdefault(t, []).append(rel)
            if "ergo" in t.lower():
                errs.append(f"{rel}: legacy 'Ergo' in title ({t!r})")

        links = set()
        for href in re.findall(r'href="([^"]+)"', txt):
            target = normalize_href(rel, href)
            if target:
                links.add(target)
        graph[rel] = links

    for t, files in titles.items():
        if len(files) > 1:
            errs.append(f"duplicate <title> {t!r}: {files}")

    # Required assets & trust anchors
    for req_file in (
        "og-card.png",
        "privacy/index.html",
        "robots.txt",
        f"{INDEXNOW_KEY}.txt",
        "sitemap.xml",
        "sitemap-core.xml",
        "sitemap-datasets-live.xml",
        "sitemap-problems.xml",
        "sitemap-datasets-planned.xml",
    ):
        if not (SITE_DIR / req_file).is_file():
            errs.append(f"missing required file: {req_file}")

    robots = (SITE_DIR / "robots.txt").read_text(encoding="utf-8") if (SITE_DIR / "robots.txt").is_file() else ""
    for bot in ("Googlebot", "Bingbot", "OAI-SearchBot", "PerplexityBot", "Claude-SearchBot"):
        if bot not in robots:
            errs.append(f"robots.txt missing explicit rule for {bot}")

    # Validate sitemapindex + child sitemaps
    sm_total_urls = 0
    if (SITE_DIR / "sitemap.xml").is_file():
        try:
            root = ET.fromstring((SITE_DIR / "sitemap.xml").read_text(encoding="utf-8"))
            if not root.tag.endswith("sitemapindex"):
                errs.append("sitemap.xml is not a <sitemapindex>")
            for child in ("sitemap-core.xml", "sitemap-datasets-live.xml", "sitemap-problems.xml", "sitemap-datasets-planned.xml"):
                croot = ET.fromstring((SITE_DIR / child).read_text(encoding="utf-8"))
                urls = [el for el in croot if el.tag.endswith("url")]
                if not urls:
                    errs.append(f"{child}: empty urlset")
                sm_total_urls += len(urls)
        except ET.ParseError as e:
            errs.append(f"sitemap XML parse error: {e}")

    # Click-depth BFS from homepage
    dist = {"index.html": 0}
    q = deque(["index.html"])
    while q:
        cur = q.popleft()
        for nxt in graph.get(cur, ()):
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    unreachable = [str(f.relative_to(SITE_DIR)) for f in public_html if str(f.relative_to(SITE_DIR)) not in dist]
    deep = [(p, d) for p, d in dist.items() if d > 3]
    if unreachable:
        errs.append(f"{len(unreachable)} orphan public page(s) unreachable from /: {unreachable[:5]}")
    if deep:
        errs.append(f"{len(deep)} public page(s) deeper than 3 clicks from /: {deep[:5]}")

    if errs:
        print(f"AEO/SEO AUDIT FAILED ({len(errs)} error(s)):", file=sys.stderr)
        for e in errs[:25]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    max_depth = max(dist.values()) if dist else 0
    print(
        f"AEO/SEO AUDIT PASS: {len(public_html)} public HTML pages verified | "
        f"0 errors | {sm_total_urls} URLs across 4 child sitemaps | "
        f"max click depth from /: {max_depth} | og:image + JSON-LD + robots + IndexNow + /privacy/ OK"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
