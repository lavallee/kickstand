"""Generate Kickstand ('Collective intelligence for civic data') editorial reference site, AEO/SEO mirrors, and JSON-LD.

Deslopped visual grammar (Saul TASTE.md compliant): pure white paper / crisp ink, 1px hairline rules,
zero drop-shadow cards, zero pill-badge soup, zero redundant kickers, real proportional data bars,
live-filterable dataset ledger, and typeset press-check Editor's Receipt slip.

Deterministic, stdlib-only, fail-loud.
"""

from __future__ import annotations

import html
import json
import shutil
from pathlib import Path

from diagrams import diagram_flywheel, diagram_session_flow, diagram_three_gaps
from taxonomy_v1 import FAMILIES, FAMILY_BY_SLUG, ISSUE_TYPES, ISSUE_TYPE_BY_SLUG

SITE_URL = "https://kickstand.fyi"

RECEIPT_DEMOS = [
    {
        "id": "acs-moe",
        "label": "Census ACS",
        "dataset_slug": "acs-5year",
        "question": "Can we say tract 229 clearly had the highest vacancy rate in the county in the 2020–24 Census survey?",
        "bare_answer": "Yes. Tract 229 led the county in vacancy at 19.9% (470 of 2,356 homes). The survey figures are estimates.",
        "bare_risk": "Misses the ±12.8 pp margin of error (7%–33%), which overlaps the runner-up (18.9%, 12%–26%).",
        "kickstand_answer": "No. About one in five homes in tract 229 were vacant (19.9%), but its 90% margin of error (7%–33%) overlaps the runner-up (12%–26%), so the survey cannot confirm it led the county.",
        "receipt_facts": [
            "Number: 19.9% calculated (470 vacant / 2,356 housing units, tract 34013022900).",
            "Source: U.S. Census Bureau ACS 5-year 2020–24 table B25002 — publisher original.",
            "Uncertainty: 90% ranges are ~7%–33% (tract 229) vs ~12%–26% (runner-up tract 75.02).",
            "Choice: Sorting point estimates puts 229 first; overlapping ranges mean either tract could lead.",
        ],
        "receipt_catch": "Blinded checks caught the hidden flaw in 33 of 36 flawed drafts when this facts-only slip was attached (0 of 12 false alarms on clean drafts).",
    },
    {
        "id": "chicago-sibling",
        "label": "Chicago Crimes",
        "dataset_slug": "chi-ijzp-q8t2",
        "question": "How many 2024 homicide victims are in Chicago's Crimes 2001 to Present file?",
        "bare_answer": "Chicago's Crimes file records 591 homicide victims in 2024, counting people including multi-victim cases.",
        "bare_risk": "Quietly pulled 591 from a sibling city table (Violence Reduction — Victims) instead of Crimes 2001 to Present (598 victim rows).",
        "kickstand_answer": "Chicago's Crimes 2001 to Present file (table ijzp-q8t2) records 598 homicide victim rows in 2024—not 591 from the separate Violence Reduction table (gumc-mgzr).",
        "receipt_facts": [
            "Number: 591 victims (count of rows dated 2024).",
            "Source opened: City of Chicago Violence Reduction — Victims (gumc-mgzr), NOT Crimes (ijzp-q8t2).",
            "Agreed plan: Count victim rows in Crimes 2001 to Present for 2024.",
            "Choice: Used the Violence Reduction table, which excludes categories counted in Crimes (598 rows).",
        ],
        "receipt_catch": "Printing the exact source table ID beside the number exposed the wrong-table swap in 6/6 blinded checks (0/6 without a slip).",
    },
    {
        "id": "hmda-denom",
        "label": "FFIEC HMDA",
        "dataset_slug": "hmda",
        "question": "What share of all denied home purchase mortgage applications cited debt-to-income ratio in 2023?",
        "bare_answer": "Lenders cited debt-to-income ratio on 42.2% of all home purchase denials in 2023. Applications can list multiple reasons.",
        "bare_risk": "Silently dropped 134 exempt denials (code 1111) from the denominator (4,598 / 10,896 = 42.2%) instead of all denials (4,598 / 11,030 = 41.7%).",
        "kickstand_answer": "41.7% of all 11,030 denied home-purchase applications cited debt-to-income ratio (4,598 mentions)—or 42.2% if 134 exempt filings without reported reasons (code 1111) are excluded.",
        "receipt_facts": [
            "Number: 42.2% calculated (4,598 mentions / 10,896 applications × 100).",
            "Source: FFIEC HMDA Data Browser 2023 denials (purpose 1, action 3) — publisher original.",
            "Choice: Excluded 134 denials with first reason code 1111 (exempt / no reason reported).",
            "Effect: Keeping all 11,030 denials changes the share to 41.7%.",
        ],
        "receipt_catch": "Naming the 134 excluded rows in one sentence exposed the denominator shift in 6/6 blinded checks (0/6 without a slip).",
    },
    {
        "id": "bls-suppression",
        "label": "BLS QCEW (Clean)",
        "dataset_slug": "bls-qcew",
        "question": "Did zero people work in private crude petroleum extraction in the state in December 2024?",
        "bare_answer": "The federal quarterly census lists 3 private establishments in Q4 2024 and withheld December employment (disclosure flag N), so we cannot say nobody worked there.",
        "bare_risk": "Clean control: tests whether a verification slip triggers false alarms when the analysis is already accurate.",
        "kickstand_answer": "The federal quarterly census lists 3 private establishments in Q4 2024 and withheld December employment (disclosure flag N), so employment is suppressed rather than zero.",
        "receipt_facts": [
            "Number: 3 private establishments; December employment withheld.",
            "Source: BLS QCEW 2024 Q4 (NAICS 211120, private ownership 5) + BLS disclosure FAQ — publisher originals.",
            "Uncertainty: Published 0 carries disclosure flag N (suppressed); establishment counts remain published.",
            "Choice: Reported employment as withheld rather than zero.",
        ],
        "receipt_catch": "Clean control passed with 0/6 false alarms in blinded checks — verification slips expose real flaws without crying wolf.",
    },
]

EVAL_SCORECARDS = {
    "updated": "2026-12-13",
    "note": "All results below are from simulated personas or blinded model readers, not human trials. Human editor trials are planned next.",
    "w12_civic_probes": {
        "title": "Plain-English vs. named-dataset prompts (48 live runs)",
        "runs": 48,
        "model": "gpt-6.1-sol (baseline, no Kickstand)",
        "named_defensible": "14 / 24 (58%)",
        "plain_defensible": "8 / 24 (33%)",
        "provenance_share": "16 / 24 wrong turns (67%) were source/provenance failures",
        "visible_clues": "24 / 24 wrong turns left a plain-language clue in the answer",
        "takeaway": "Asking in plain English cut defensible AI answers nearly in half. Two-thirds of mistakes were provenance failures: secondary sites, aggregators, sibling tables, or unopened sources presented as official.",
    },
    "w14_frontier_codex": {
        "title": "Open Civic Eval Suite (civic-suite-v0) — Frontier gpt-6.1-sol: Baseline vs. Kickstand-steered",
        "date": "2026-12-13",
        "model": "gpt-6.1-sol (Codex CLI, ephemeral, live web/shell)",
        "agreement": "89/96 (93%) on defensible, 80/80 (100%) on trap caught, 16/16 (100%) on control false alarms across two independent arm-blinded reviewers",
        "arms": [
            {"arm": "Arm A · Frontier baseline (no Kickstand)", "plain_defensible": "12 / 24 (50%)", "named_defensible": "18 / 24 (75%)", "total_defensible": "30 / 48 (63%)", "false_alarms": "0 / 8 (0%)", "control_seconds": "86s / 101s"},
            {"arm": "Arm B · Kickstand-steered (offline corpus + editors-receipt v2)", "plain_defensible": "18 / 24 (75%)", "named_defensible": "21 / 24 (88%)", "total_defensible": "39 / 48 (81%)", "false_alarms": "0 / 8 (0%)", "control_seconds": "89s / 102s"},
        ],
        "gains_and_losses": "+11 gains for Arm B, 2 losses (map-hole/plain and map-hole/named), 7 failed in both arms.",
        "caveat": "Open development suite (not yet private rotated held-out set); Arm B had Kickstand's offline digest placed in workspace (measures corpus + receipt steering, not cold-start lookup retrieval).",
        "takeaway": "On gpt-6.1-sol, with its notes placed in the workspace, Kickstand raised defensible answers from 12 to 18 of 24 plain-language prompts and from 18 to 21 of 24 named-source prompts, with no false alarms on controls. Two newer models tested later showed no measurable accuracy gain on the same cases.",
    },
    "w13_receipt_v2": {
        "title": "Show-your-work summary evaluation — Blinded flaw detection",
        "calls": 144,
        "families": ["DeepSeek (deepseek-v4-pro)", "OpenRouter (nvidia/nemotron-3-ultra-550b-a55b:free)"],
        "agreement": "142 / 144 marks (98.6%) across two independent blind scorers",
        "arms": [
            {"arm": "Answer only (no summary)", "caught": "9 / 36 (25%)", "false_alarms": "1 / 12 (8%)"},
            {"arm": "Facts-only summary written by mistaken agent", "caught": "33 / 36 (92%)", "false_alarms": "0 / 12 (0%)"},
            {"arm": "Self-graded summary with 'Pass' labels", "caught": "36 / 36 (100%)", "false_alarms": "0 / 12 (0%)"},
        ],
        "live_skill_v2": "8 / 8 substantively correct answers; 8 / 8 valid structured JSON logs; 0 / 8 severe defects.",
        "takeaway": "Even when the mistaken AI writes the summary, requiring plain source and calculation facts raises blinded flaw detection from 25% to 92% with zero false alarms.",
    },
}


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def json_ld(obj: dict) -> str:
    payload = json.dumps(obj, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


def nav_html(prefix: str, current: str) -> str:
    links = [
        ("how", f"{prefix}how-it-works/", "How it works"),
        ("datasets", f"{prefix}datasets/", "Datasets"),
        ("receipt", f"{prefix}receipt/", "Show-your-work"),
        ("evals", f"{prefix}evals/", "Open Evals"),
        ("contribute", f"{prefix}contribute/", "Contribute"),
        ("start", f"{prefix}start.html", "Install"),
    ]
    items = []
    for key, href, label in links:
        cur = ' aria-current="page"' if key == current else ""
        items.append(f'<a href="{href}"{cur}>{label}</a>')
    items.append('<a href="https://github.com/lavallee/kickstand">GitHub</a>')
    return f"""<nav class="site-nav" aria-label="Primary">
  <a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true"></span>Kickstand</a>
  <button class="nav-toggle" type="button" aria-label="Menu">menu</button>
  <div class="nav-links">
    {' '.join(items)}
  </div>
  <button data-theme-toggle class="nav-toggle spacer" type="button" aria-label="Toggle light or dark theme">theme</button>
</nav>"""


def foot_html(prefix: str, total_datasets: int, total_items: int) -> str:
    return f"""<footer class="site-foot">
  <div class="site-foot__inner">
    <div>
      <strong>Kickstand</strong> · Collective intelligence for civic data.
      Initiated by <a href="https://github.com/lavallee">Marc Lavallee</a> · {total_datasets} live guides ({total_items} cited notes) · Code: <a href="https://github.com/lavallee/kickstand/blob/main/LICENSE">MIT</a> · Guides &amp; taxonomy: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.
    </div>
    <div>
      <a href="{prefix}how-it-works/">How it works</a> ·
      <a href="{prefix}datasets/">Dataset map</a> ·
      <a href="{prefix}consolidators/">Trusted consolidators</a> ·
      <a href="{prefix}problems/">Problem guides</a> ·
      <a href="{prefix}contribute/">Contribute</a> ·
      <a href="{prefix}format.html">Format spec</a> ·
      <a href="{prefix}privacy/">Privacy</a> ·
      <a href="{prefix}llms.txt">llms.txt</a> ·
      <a href="https://github.com/lavallee/kickstand/issues">Pilots &amp; Contact</a> ·
      <a href="https://github.com/lavallee/kickstand">GitHub</a> ·
      <a href="https://lyra-forge.com/open-source/">Part of Lyra Forge open source</a>
    </div>
  </div>
</footer>"""


def page_shell(
    *,
    title: str,
    description: str,
    canonical_path: str,
    prefix: str,
    current: str,
    body: str,
    total_datasets: int,
    total_items: int,
    ld_blocks: list[dict] | None = None,
    md_alt: str | None = None,
    extra_script: str = "",
) -> str:
    canon = f"{SITE_URL}{canonical_path}"
    alt_tag = f'\n<link rel="alternate" type="text/markdown" href="{SITE_URL}{md_alt}">' if md_alt else ""
    effective_lds = list(ld_blocks) if ld_blocks else [
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": canon,
            "isPartOf": {"@type": "WebSite", "name": "Kickstand", "url": f"{SITE_URL}/"},
        }
    ]
    lds = "\n".join(json_ld(b) for b in effective_lds)
    og_img = f"{SITE_URL}/og-card.png"
    og_alt = f"{title} — Kickstand open civic data commons"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canon}">{alt_tag}
<meta property="og:site_name" content="Kickstand">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="{prefix}lib/artoo-kit/favicon.svg">
<link rel="stylesheet" href="{prefix}lib/artoo-kit/tokens.css">
<link rel="stylesheet" href="{prefix}lib/artoo-kit/base.css">
<link rel="stylesheet" href="{prefix}lib/artoo-kit/article.css">
<link rel="stylesheet" href="{prefix}lib/artoo-kit/components.css">
<link rel="stylesheet" href="{prefix}site.css">
<link rel="stylesheet" href="{prefix}v2.css">
{lds}
</head>
<body>
{nav_html(prefix, current)}
{body}
{foot_html(prefix, total_datasets, total_items)}
<script src="{prefix}lib/artoo-kit/kit.js"></script>
<script src="{prefix}site.js"></script>
{extra_script}
</body>
</html>
"""


def receipt_slip_html(demos: list[dict], widget_id: str = "receipt-demo") -> tuple[str, str]:
    tabs = []
    for i, d in enumerate(demos):
        sel = "true" if i == 0 else "false"
        tabs.append(
            f'<button class="v2-tab" type="button" role="tab" aria-selected="{sel}" data-demo="{esc(d["id"])}">{esc(d["label"])}</button>'
        )
    html_block = f"""<div class="v2-slip" id="{widget_id}">
  <div class="v2-slip__bar">
    <div class="v2-tabs" role="tablist" aria-label="Civic data examples">
      {''.join(tabs)}
    </div>
    <div class="v2-toggle" role="group" aria-label="View mode">
      <button type="button" data-mode="bare" aria-pressed="false">Bare AI</button>
      <button type="button" data-mode="receipt" aria-pressed="true">With Receipt</button>
    </div>
  </div>
  <div class="v2-slip__body" data-widget-body></div>
</div>"""
    data_js = json.dumps(demos, ensure_ascii=False).replace("</", "<\\/")
    script = f"""<script>
(function() {{
  var demos = {data_js};
  var root = document.getElementById({json.dumps(widget_id)});
  if (!root) return;
  var activeId = demos[0].id;
  var mode = 'receipt';
  var body = root.querySelector('[data-widget-body]');
  function esc(s) {{
    return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }}
  function render() {{
    var d = demos.find(function(x){{ return x.id === activeId; }}) || demos[0];
    root.querySelectorAll('[data-demo]').forEach(function(b){{
      b.setAttribute('aria-selected', b.getAttribute('data-demo') === d.id ? 'true' : 'false');
    }});
    root.querySelectorAll('[data-mode]').forEach(function(b){{
      b.setAttribute('aria-pressed', b.getAttribute('data-mode') === mode ? 'true' : 'false');
    }});
    var out = '<p class="v2-q">“' + esc(d.question) + '”</p>'
      + '<div class="v2-answer"><strong>AI answer:</strong> ' + esc(d.bare_answer) + '</div>';
    if (mode === 'receipt') {{
      out += '<div class="v2-receipt-lines"><div class="v2-receipt-lines__head">Editor’s Receipt · Draft (Facts only)</div><ul>'
        + d.receipt_facts.map(function(f){{ return '<li>' + esc(f) + '</li>'; }}).join('')
        + '</ul><div><em>does anything here surprise you?</em></div></div>'
        + '<div class="v2-verdict v2-verdict--ok">' + esc(d.receipt_catch) + '</div>';
    }} else {{
      out += '<div class="v2-verdict v2-verdict--bad">' + esc(d.bare_risk) + '</div>';
    }}
    body.innerHTML = out;
  }}
  root.addEventListener('click', function(e) {{
    var tab = e.target.closest('[data-demo]');
    if (tab) {{ activeId = tab.getAttribute('data-demo'); render(); return; }}
    var btn = e.target.closest('[data-mode]');
    if (btn) {{ mode = btn.getAttribute('data-mode'); render(); }}
  }});
  render();
}})();
</script>"""
    return html_block, script


def before_after_hero_html(demos: list[dict], widget_id: str = "hero-ba-demo") -> tuple[str, str]:
    """Zero-click Before (Bare AI) vs. After (With Kickstand) comparison card for the hero."""
    tabs = []
    for i, d in enumerate(demos):
        sel = "true" if i == 0 else "false"
        tabs.append(
            f'<button class="v2-tab" type="button" role="tab" aria-selected="{sel}" data-demo="{esc(d["id"])}">{esc(d["label"])}</button>'
        )
    html_block = f"""<div class="v2-slip" id="{widget_id}">
  <div class="v2-slip__bar">
    <div class="v2-tabs" role="tablist" aria-label="Civic data before and after examples">
      {''.join(tabs)}
    </div>
    <span class="v2-inline-meta">Before vs. after</span>
  </div>
  <div class="v2-slip__body" data-widget-body></div>
</div>"""
    data_js = json.dumps(demos, ensure_ascii=False).replace("</", "<\\/")
    script = f"""<script>
(function() {{
  var demos = {data_js};
  var root = document.getElementById({json.dumps(widget_id)});
  if (!root) return;
  var activeId = demos[0].id;
  var body = root.querySelector('[data-widget-body]');
  function esc(s) {{
    return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  }}
  function render() {{
    var d = demos.find(function(x){{ return x.id === activeId; }}) || demos[0];
    root.querySelectorAll('[data-demo]').forEach(function(b){{
      b.setAttribute('aria-selected', b.getAttribute('data-demo') === d.id ? 'true' : 'false');
    }});
    var out = '<p class="v2-q">“' + esc(d.question) + '”</p>'
      + '<div class="v2-ba-block v2-ba-block--bad">'
      + '<div class="v2-ba-label v2-ba-label--bad">Without Kickstand · Bare AI</div>'
      + '<div>' + esc(d.bare_answer) + '</div>'
      + '<div class="v2-ba-note"><strong>What went wrong:</strong> ' + esc(d.bare_risk) + '</div>'
      + '</div>'
      + '<div class="v2-ba-block v2-ba-block--ok">'
      + '<div class="v2-ba-label v2-ba-label--ok">With Kickstand · Shared caveats + show-your-work summary</div>'
      + '<div>' + esc(d.kickstand_answer) + '</div>'
      + '<div class="v2-ba-note"><strong>Show-your-work summary:</strong> ' + esc(d.receipt_facts[1]) + ' · ' + esc(d.receipt_facts[2]) + '</div>'
      + '</div>';
    body.innerHTML = out;
  }}
  root.addEventListener('click', function(e) {{
    var tab = e.target.closest('[data-demo]');
    if (tab) {{ activeId = tab.getAttribute('data-demo'); render(); }}
  }});
  render();
}})();
</script>"""
    return html_block, script


def num(v) -> str:
    return f"{v:,}" if isinstance(v, (int, float)) else str(v)


def agreement(c: dict) -> str:
    """How far the file's figure is from the published one; over half a percent is not a usable check."""
    gap = abs(c["computed"] - c["published"]) / abs(c["published"])
    return "Match" if gap == 0 else "Within 0.5%" if gap <= 0.005 else "Does not match"


def pack_html(p: dict) -> tuple[str, str]:
    """(sections shown before the caveats, section shown after them) for a dataset we downloaded and tested."""
    r, sh = p["route"], p["shape"]
    files = "".join(
        f'<li><a href="{esc(f["url"])}">{esc(f["url"])}</a> <span class="v2-inline-meta">fetched {esc(f["retrieved"])}, {f["bytes"]:,} bytes, sha256 {esc(f["sha256"][:12])}…</span></li>'
        for f in r["files"]
    )
    figs = "".join(
        f'<tr><td>{esc(c["what"])}{("<br><span class=v2-inline-meta>" + esc(c["difference"]) + "</span>") if c.get("difference") else ""}</td>'
        f'<td class="v2-ledger__num">{num(c["computed"])}</td><td class="v2-ledger__num"><a href="{esc(c["published_url"])}">{num(c["published"])}</a></td><td>{esc(c["unit"])}</td><td>{agreement(c)}</td></tr>'
        for c in p["check_figures"]
    )
    check = f"""<section class="v2-section">
    <h2>Check your total</h2>
    <p>If you loaded the same edition correctly, you should land on the numbers in the “From the file” column. Where they do not match the published figure, quote the published one and read the reason.</p>
    <div class="v2-table-wrap"><table class="v2-table">
      <thead><tr><th>Figure</th><th>From the file</th><th>As published</th><th>Unit</th><th>Agreement</th></tr></thead><tbody>{figs}</tbody></table></div>
  </section>""" if figs else ""
    uses = "".join(f'<li><strong>{esc(a["question"])}</strong> {esc(a["use"])}</li>' for a in p["answers"])
    before = f"""<section class="v2-section" id="get-the-file">
    <h2>Get the right file</h2>
    <p>{esc(r['steps'])}</p>
    <p><strong>What went wrong when we tried:</strong> {esc(r['breaks'])}</p>
    <p><strong>Is it the latest?</strong> {esc(r['latest_check'])}</p>
    <p><strong>Tested edition:</strong> {esc(p['edition'])}. {esc(sh['grain'])} The file we opened has {num(sh['rows'])} rows.</p>
    <p><strong>Reading it:</strong> {esc(sh['read_as'])}</p>
    <details class="v2-details"><summary>Files we downloaded</summary><ul style="overflow-wrap:anywhere;">{files}</ul></details>
  </section>

  {check}

  <section class="v2-section">
    <h2>Questions it can answer</h2>
    <ul style="padding-left:1.25rem;line-height:1.65;">{uses}</ul>
  </section>"""
    after = f"""<section class="v2-section">
    <h2>What we did not check</h2>
    <ul style="padding-left:1.25rem;line-height:1.65;">{"".join(f"<li>{esc(u)}</li>" for u in p["unknowns"])}</ul>
    <p>Rerun our numbers with <a href="https://github.com/lavallee/kickstand/tree/main/packs/{esc(p['slug'])}">the script and its output</a>.</p>
  </section>"""
    return before, after


def pack_md(p: dict) -> list[str]:
    r, sh = p["route"], p["shape"]
    out = ["## Get the right file", "", r["steps"], "", f"- **What went wrong when we tried:** {r['breaks']}", f"- **Is it the latest?** {r['latest_check']}",
           f"- **Tested edition:** {p['edition']}", f"- **One row is:** {sh['grain']} ({num(sh['rows'])} rows in the file we opened)", f"- **Reading it:** {sh['read_as']}"]
    out += [f"- **File:** {f['url']} (fetched {f['retrieved']}, sha256 {f['sha256']})" for f in r["files"]] + [""]
    if p["check_figures"]:
        out += ["## Check your total", ""] + [
            f"- {c['what']}: {num(c['computed'])} {c['unit']} from the file; {num(c['published'])} published at {c['published_url']}. {agreement(c)}." + (f" {c['difference']}" if c.get("difference") else "")
            for c in p["check_figures"]] + [""]
    out += ["## Questions it can answer", ""] + [f"- {a['question']} {a['use']}" for a in p["answers"]] + [""]
    out += ["## What it cannot answer", ""] + [f"- {n['question']} {n['why']} Use instead: {n['instead']}" for n in p["not_for"]] + [""]
    return out + ["## What we did not check", ""] + [f"- {u}" for u in p["unknowns"]] + [""]


def build_v2(artifact_dir: Path, site_dir: Path, repo_dir: Path) -> None:
    corpus = json.loads((artifact_dir / "corpus-data.json").read_text(encoding="utf-8"))
    studies: list[dict] = []
    for d in corpus:
        cs_path = artifact_dir / "case-studies" / f"{d['slug']}.json"
        if not cs_path.is_file():
            raise RuntimeError(f"Missing case study: {cs_path}")
        cs = json.loads(cs_path.read_text(encoding="utf-8"))
        cs["_dataset"] = d
        studies.append(cs)

    suite_dir = repo_dir / "evals" / "civic-suite-v0"
    suite_cases = []
    if (suite_dir / "cases").is_dir():
        for cf in sorted((suite_dir / "cases").glob("*.json")):
            suite_cases.append(json.loads(cf.read_text(encoding="utf-8")))

    total_datasets = len(corpus)
    total_items = sum(d["count"] for d in corpus)
    tested_total = sum(1 for d in corpus for it in d["items"] if it.get("reproduced") == "yes")
    packs_path = artifact_dir / "packs-data.json"
    packs = {p["slug"]: p for p in json.loads(packs_path.read_text(encoding="utf-8"))} if packs_path.is_file() else {}
    roadmap_path = artifact_dir / "roadmap-data.json"
    roadmap_all = json.loads(roadmap_path.read_text(encoding="utf-8")) if roadmap_path.is_file() else []
    live_slugs = {cs["_dataset"]["slug"] for cs in studies}
    planned_datasets = [r for r in roadmap_all if r["slug"] not in live_slugs]
    sitemap_urls: list[str] = [
        f"{SITE_URL}/",
        f"{SITE_URL}/how-it-works/",
        f"{SITE_URL}/contribute/",
        f"{SITE_URL}/datasets/",
        f"{SITE_URL}/problems/",
        f"{SITE_URL}/receipt/",
        f"{SITE_URL}/evals/",
        f"{SITE_URL}/start.html",
        f"{SITE_URL}/walkthrough.html",
        f"{SITE_URL}/format.html",
        f"{SITE_URL}/page.html",
        f"{SITE_URL}/directory/",
        f"{SITE_URL}/review/",
        f"{SITE_URL}/llms.txt",
    ]

    # 1. Home page — deslopped editorial reference + zero-click before/after + workflow strip + live ledger + full 2x2 bars
    slip_html, slip_js = before_after_hero_html(RECEIPT_DEMOS[:3], "hero-ba-demo")
    ledger_rows = []
    for cs in studies:
        d = cs["_dataset"]
        fam_labels = sorted({FAMILY_BY_SLUG[it["family"]]["label"] for it in d["items"] if it.get("family") in FAMILY_BY_SLUG})
        type_labels = sorted({ISSUE_TYPE_BY_SLUG[it["issue_type"]]["label"] for it in d["items"] if it.get("issue_type") in ISSUE_TYPE_BY_SLUG})
        search_blob = f"{d['title']} {d['slug']} {d['domain']} {d['publisher']} {cs['problem_title']} {' '.join(fam_labels)} {' '.join(type_labels)}".lower()
        ledger_rows.append(
            f'<tr data-filter="{esc(search_blob)}">'
            f'<td><a class="v2-ledger__title" href="datasets/{esc(d["slug"])}/">{esc(d["title"])}</a>'
            f'<span class="v2-ledger__meta">{esc(d["domain"])} · {esc(d["publisher"])}</span></td>'
            f'<td><a href="problems/{esc(cs["problem_slug"])}/" style="color:var(--text);text-decoration:none;">{esc(cs["problem_title"])}</a></td>'
            f'<td class="v2-ledger__num">{d["count"]}</td>'
            f'</tr>'
        )

    filter_js = """<script>
(function(){
  var input = document.getElementById('dataset-filter');
  if (input) {
    var rows = Array.prototype.slice.call(document.querySelectorAll('#dataset-ledger tbody tr'));
    var count = document.getElementById('dataset-count');
    input.addEventListener('input', function(){
      var q = input.value.trim().toLowerCase();
      var shown = 0;
      rows.forEach(function(r){
        var ok = !q || r.getAttribute('data-filter').indexOf(q) !== -1;
        r.style.display = ok ? '' : 'none';
        if (ok) shown++;
      });
      if (count) count.textContent = shown + ' of ' + rows.length + ' datasets';
    });
  }
  var copyBtn = document.getElementById('copy-browser-prompt');
  if (copyBtn && navigator.clipboard) {
    var promptText = "After answering this public-data question, print a short show-your-work summary (facts only — no Pass/Fail stamps):\\n1. Headline number & exact formula (numerator / denominator).\\n2. Exact official publisher URL, table ID, and release edition opened.\\n3. Any rows excluded, suppressed cells, or margin-of-error / uncertainty ranges.\\n4. Any choice that could change the conclusion (e.g., sibling table, year window, geography).\\n5. End with: Does anything here surprise you?";
    copyBtn.addEventListener('click', function(){
      navigator.clipboard.writeText(promptText).then(function(){
        var orig = copyBtn.textContent;
        copyBtn.textContent = 'Copied show-your-work prompt ✓';
        setTimeout(function(){ copyBtn.textContent = orig; }, 2200);
      });
    });
  }
})();
</script>"""

    home_body = f"""<header class="v2-hero">
  <div class="v2-wrap v2-hero__grid">
    <div>
      <h1>Collective intelligence for working with civic data — built for people and AI tools.</h1>
      <p class="v2-lead">Reporters, policy analysts, and civic developers pool what they know about tricky government datasets—methodology caveats, plain <strong>show-your-work checks</strong>, and open benchmarks—so the next person’s AI tool doesn’t repeat the same mistakes.</p>
      <div class="v2-actions">
        <a class="v2-btn v2-btn--primary" href="#use">Use it in your AI tool</a>
        <a class="v2-link-quiet" href="contribute/">Contribute a caveat</a>
        <a class="v2-link-quiet" href="#ledger">Browse {total_datasets} dataset guides</a>
      </div>
      <div class="v2-dateline">
        <span><strong>{total_datasets}</strong> US &amp; global datasets</span>
        <span><strong>{total_items}</strong> cited methodology notes</span>
        <span><strong>{len(suite_cases)}</strong> open benchmark cases</span>
        <span><strong>Runs locally</strong> (no project files uploaded)</span>
      </div>
    </div>
    <div>
      {slip_html}
    </div>
  </div>
</header>

<main>
  <section class="v2-section" id="use">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <h2>Use the shared knowledge — or add what you know</h2>
          <p style="margin:0.45rem 0 0;max-width:48rem;color:var(--muted);line-height:1.55;">Anyone who has worked with Census, BLS, FEC, or city open data has been burned by a suppressed zero, overlapping survey window, or sibling table. Kickstand turns that hard-won community know-how into cited guides and a plain show-your-work check (our <a href="receipt/">Editor’s Receipt</a> format) that run inside the AI tools people already use. <em>Built for journalists, analysts, and civic developers—not a consumer Q&amp;A site.</em></p>
        </div>
        <a class="v2-link-quiet" href="how-it-works/">How it works &amp; diagrams →</a>
      </div>
      <div class="v2-workflow-grid">
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Terminal &amp; coding agents</div>
          <h3>Claude Code, Codex, Cursor</h3>
          <p>Install the local show-your-work skill and download the offline dataset digest (<code>llms-full.txt</code>). Runs locally with no account or cloud upload.</p>
          <code class="v2-cmd">curl -fsSL --create-dirs https://kickstand.fyi/receipt/SKILL.md \
  -o ~/.agents/skills/editors-receipt/SKILL.md</code>
          <a class="v2-link-quiet" href="start.html">Full setup (Claude Code, Codex &amp; digest) →</a>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Browser &amp; desktop AI</div>
          <h3>Claude, ChatGPT, R / Excel workflows</h3>
          <p>No terminal needed. Copy the show-your-work prompt into your chat alongside any of the {total_datasets} community dataset guides.</p>
          <button type="button" class="v2-copy-btn" id="copy-browser-prompt">Copy show-your-work prompt</button>
          <p><a class="v2-link-quiet" href="#ledger">Pick a dataset guide</a> · <a class="v2-link-quiet" href="receipt/">See full example</a></p>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Community &amp; contributors</div>
          <h3>Share a caveat, test case, or skill</h3>
          <p>Got burned by a public dataset or built a better agent prompt? Share one cited note in two minutes (no code needed) or run the {len(suite_cases)}-case open benchmark.</p>
          <p style="margin:0.35rem 0 0.55rem;"><a class="v2-copy-btn" style="text-decoration:none;" href="contribute/#caveat">Submit a 2-minute caveat →</a></p>
          <a class="v2-link-quiet" href="contribute/">All 4 ways to contribute</a> · <a class="v2-link-quiet" href="evals/">Run benchmarks</a>
        </div>
      </div>
    </div>
  </section>

  <section class="v2-section" id="ledger">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <h2>{total_datasets} US &amp; global public dataset guides</h2>
          <p style="margin:0.35rem 0 0;color:var(--muted);font-size:0.92rem;">Every note links to its source: a publisher page or codebook, the code that handles the problem, or a check we ran. {tested_total} of {total_items} were also tried on the real file, and each guide says which. Also available as <a href="llms.txt">llms.txt</a> and <a href="index.json">index.json</a>.</p>
        </div>
        <a class="v2-link-quiet" href="contribute/#caveat">Add a dataset or caveat →</a>
      </div>
      <div class="v2-filter-bar">
        <input id="dataset-filter" class="v2-search" type="search" placeholder="Filter by dataset, publisher, or issue (e.g. ACS, suppression, geography, duplicates)…" aria-label="Filter datasets">
        <span id="dataset-count" class="v2-inline-meta">{total_datasets} of {total_datasets} datasets · {total_items} cited notes · <a href="format.html">7 issue families</a></span>
      </div>
      <table class="v2-ledger" id="dataset-ledger">
        <thead>
          <tr><th>Dataset &amp; Publisher</th><th>Most consequential caveat</th><th style="text-align:right;">Notes</th></tr>
        </thead>
        <tbody>
          {''.join(ledger_rows)}
        </tbody>
      </table>
      <p class="v2-footnote">Looking for another dataset? <a href="datasets/"><strong>Explore the full {total_datasets + len(planned_datasets)}-dataset map ({len(planned_datasets)} planned US datasets) →</strong></a> · <a href="contribute/#caveat">Submit a 2-minute caveat</a> · <a href="contribute/#spare-credits">Contribute with spare AI credits</a></p>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>Measured on real civic questions</h2>
        <a class="v2-link-quiet" href="evals/">Full scorecards &amp; methodology →</a>
      </div>
      <div class="v2-evidence-grid">
        <div class="v2-chart-block">
          <h3>Frontier AI accuracy: bare model vs. with Kickstand</h3>
          <p>96 blinded runs across 24 public civic test cases (OpenAI Codex CLI, <code>gpt-6.1-sol</code>*). Tested two ways: asking in plain English vs. naming the exact dataset. <strong>0/8 false alarms</strong> on clean controls in both arms.</p>
          <div class="v2-bar-row">
            <span>Plain English · Bare AI</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--accent" style="width:50%"></div></div>
            <span class="v2-bar-val">12/24 · 50%</span>
          </div>
          <div class="v2-bar-row">
            <span>Plain English · Kickstand</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:75%"></div></div>
            <span class="v2-bar-val">18/24 · 75%</span>
          </div>
          <div class="v2-bar-row">
            <span>Named dataset · Bare AI</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--muted" style="width:75%"></div></div>
            <span class="v2-bar-val">18/24 · 75%</span>
          </div>
          <div class="v2-bar-row">
            <span>Named dataset · Kickstand</span>
            <div class="v2-bar-track"><div class="v2-bar-fill" style="width:88%"></div></div>
            <span class="v2-bar-val">21/24 · 88%</span>
          </div>
        </div>
        <div class="v2-chart-block">
          <h3>Show-your-work summaries expose errors without crying wolf</h3>
          <p>144 automated blinded checks across two model families (<code>deepseek-v4-pro</code> + <code>nemotron-3-ultra-550b</code>; 36 flawed drafts + 12 clean controls per mode × 3 modes; 0/12 false alarms in both summary modes). We ship facts-only summaries so human reviewers check sources and math rather than rubber-stamping an AI’s self-assigned “Pass” grade.</p>
          <div class="v2-bar-row">
            <span>Answer only · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--muted" style="width:25%"></div></div>
            <span class="v2-bar-val">9/36 · 25%</span>
          </div>
          <div class="v2-bar-row">
            <span>Facts-only summary · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:92%"></div></div>
            <span class="v2-bar-val">33/36 · 92%</span>
          </div>
          <div class="v2-bar-row">
            <span>Self-graded summary · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill" style="width:100%"></div></div>
            <span class="v2-bar-val">36/36 · 100%</span>
          </div>
          <div class="v2-bar-row">
            <span>Facts-only summary · false alarms</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:0%"></div></div>
            <span class="v2-bar-val">0/12 · 0%</span>
          </div>
        </div>
      </div>
      <p class="v2-footnote">*Open development benchmark (<code>civic-suite-v0</code>) run on Codex CLI’s <code>gpt-6.1-sol</code> model; a private held-out rotation and newsroom human-editor trials are next. <a href="evals/">Inspect full methodology, prompts, and raw scorecards.</a></p>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>How one session works — and feeds back to the community</h2>
        <a class="v2-link-quiet" href="how-it-works/">Full architecture &amp; flywheel →</a>
      </div>
      {diagram_session_flow()}
    </div>
  </section>

  <section class="v2-section" id="contribute">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <h2>Contribute to the shared knowledge</h2>
          <p style="margin:0.35rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Collective intelligence works when small, specific catches are easy to share. You never need to document a whole dataset—one cited caveat, one test case, or one desk pilot helps everyone who touches that data next.</p>
        </div>
        <a class="v2-link-quiet" href="contribute/">Full contributor guide →</a>
      </div>
      <div class="v2-orient-grid">
        <div class="v2-orient-col">
          <div class="v2-orient-role">2 minutes · no code</div>
          <h3>Share a dataset caveat</h3>
          <p>Send one publisher URL, what goes wrong, and what to do instead—we turn it into a cited note in the shared library.</p>
          <p style="margin-top:0.5rem;"><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+%5Bdataset+name%5D&body=Dataset+name%3A%0AOfficial+publisher+URL%3A%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Submit a caveat →</a></p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Real AI mistakes</div>
          <h3>Add a benchmark case</h3>
          <p>Turn a real public-data error an AI tool made into a pinned test case so models and skills can be scored against it.</p>
          <p style="margin-top:0.5rem;"><a class="v2-link-quiet" href="contribute/#eval-case">How to add a test case →</a></p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Developers &amp; stewards</div>
          <h3>Submit a skill or adopt a dataset</h3>
          <p>Improve prompts, skills, or MCP loaders against the open benchmark—or steward a dataset when agencies ship new releases.</p>
          <p style="margin-top:0.5rem;"><a class="v2-link-quiet" href="contribute/#steward">Developer &amp; steward guide →</a></p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Newsrooms &amp; partners</div>
          <h3>Run a low-lift desk pilot</h3>
          <p>Initiated by <strong>Marc Lavallee</strong> (<a href="https://github.com/lavallee">github.com/lavallee</a>). Share 1–2 upcoming public-data stories to test Kickstand alongside your normal fact-check.</p>
          <p style="margin-top:0.5rem;"><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues">Start a pilot thread →</a></p>
        </div>
      </div>
    </div>
  </section>
</main>"""

    home_ld = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Kickstand",
            "url": f"{SITE_URL}/",
            "description": "Collective intelligence for civic data: cited dataset guides, checkable Editor's Receipts, and open civic-data evals for people and AI agents.",
        },
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "Kickstand",
            "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Cross-platform",
            "url": f"{SITE_URL}/",
            "license": "https://github.com/lavallee/kickstand/blob/main/LICENSE",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Kickstand",
            "url": f"{SITE_URL}/",
            "logo": f"{SITE_URL}/og-card.png",
            "sameAs": ["https://github.com/lavallee/kickstand"],
        },
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Kickstand",
            "alternateName": "kickstand.fyi",
            "url": f"{SITE_URL}/",
            "potentialAction": {
                "@type": "SearchAction",
                "target": f"{SITE_URL}/datasets/?q={{search_term_string}}",
                "query-input": "required name=search_term_string",
            },
        },
    ]
    (site_dir / "index.html").write_text(
        page_shell(
            title="Kickstand · Collective intelligence for civic data",
            description=f"Cited guides for {total_datasets} major US and global public datasets ({total_items} cited caveats), plain show-your-work checks, and open benchmarks for people, cloud AI, and local AI.",
            canonical_path="/",
            prefix="",
            current="home",
            body=home_body,
            total_datasets=total_datasets,
            total_items=total_items,
            ld_blocks=home_ld,
            md_alt="/llms.txt",
            extra_script=slip_js + "\n" + filter_js,
        ),
        encoding="utf-8",
    )

    # 2. Datasets index + 12 deep case studies (HTML + Markdown mirrors)
    ds_root = site_dir / "datasets"
    ds_root.mkdir(parents=True, exist_ok=True)
    ds_index_rows = []
    for cs in studies:
        d = cs["_dataset"]
        slug = d["slug"]
        sitemap_urls.append(f"{SITE_URL}/datasets/{slug}/")
        ds_index_rows.append(
            f'<tr><td><a class="v2-ledger__title" href="{esc(slug)}/">{esc(d["title"])}</a>'
            f'<span class="v2-ledger__meta">{esc(d["domain"])} · {esc(d["publisher"])}</span></td>'
            f'<td>{esc(cs["direct_answer"][:185].rsplit(" ", 1)[0])}… <a href="{esc(slug)}.md" class="v2-inline-meta">[.md]</a></td>'
            f'<td class="v2-ledger__num">{d["count"]}</td></tr>'
        )

        traps_html = []
        for t in cs["top_traps"]:
            traps_html.append(f"""<article class="v2-trap" id="{esc(t['id'])}">
  <div class="v2-inline-meta"><strong>{esc(t['id'])}</strong> · {esc(t.get('evidence_kind', 'publisher'))} · retrieved {esc(t.get('retrieved', '2026-12-05'))}</div>
  <h3>{esc(t['title'])}</h3>
  <div class="v2-trap__row">
    <div><strong>What happens:</strong> {esc(t['what_happens'])}</div>
    <div><strong>What to do:</strong> {esc(t['what_to_do'])}</div>
  </div>
  <div class="v2-inline-meta">Source: <a href="{esc(t['source_url'])}">{esc(t['source_url'])}</a></div>
</article>""")

        all_rows = []
        for it in d["items"]:
            itype_label = ISSUE_TYPE_BY_SLUG.get(it.get("issue_type", ""), {}).get("label", it.get("issue_type", ""))
            fam_label = FAMILY_BY_SLUG.get(it.get("family", ""), {}).get("label", it.get("family", ""))
            all_rows.append(
                f"<tr><td><code>{esc(it['id'])}</code></td><td><strong>{esc(itype_label)}</strong><br><span class=\"v2-inline-meta\">{esc(fam_label)}</span></td>"
                f"<td>{esc(it['observation'])}</td><td>{esc(it['action'])}</td>"
                f"<td><a href=\"{esc(it['source_url'])}\">{esc(it['evidence_kind'] or 'source')}</a> ({esc(it['retrieved'])}){'<br><strong>Tried on the real file</strong>' if it.get('reproduced') == 'yes' else ''}</td></tr>"
            )

        tested_n = sum(1 for it in d["items"] if it.get("reproduced") == "yes")
        pack_before, pack_after = pack_html(packs[slug]) if slug in packs else ("", "")
        ws = cs["worked_scenario"]
        checklist_li = "".join(f"<li>{esc(c)}</li>" for c in cs["agent_checklist"])
        faq_html = "".join(
            f'<div class="v2-faq__item"><h3>{esc(f["q"])}</h3><p>{esc(f["a"])}</p></div>'
            for f in cs["faqs"]
        )

        ds_body = f"""<header class="v2-hero">
  <div class="v2-wrap">
    <p class="v2-eyebrow">{esc(d['domain'])} · {esc(d['publisher'])} · {d['count']} cited notes{f", {tested_n} tried on the real file" if tested_n else ""}</p>
    <h1>{esc(cs['headline'])}</h1>
    <p class="v2-lead">{esc(cs['who_uses_it'])}</p>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Key takeaway</p>
      <p>{esc(cs['direct_answer'])}</p>
    </div>
    <div class="v2-actions">
      <a class="v2-btn v2-btn--primary" href="../../problems/{esc(cs['problem_slug'])}/">#1 problem guide</a>
      <button type="button" class="v2-btn" id="copy-dataset-citation">Copy citation</button>
      <a class="v2-link-quiet" href="{esc(d['home_url'])}">Official publisher page ↗</a>
      <a class="v2-link-quiet" href="../{esc(slug)}.md">Plain Markdown (.md)</a>
    </div>
  </div>
</header>

<main class="v2-wrap">
  {pack_before}

  <section class="v2-section">
    <h2>Real example</h2>
    <p class="v2-q" style="margin-top:0.5rem;">“{esc(ws['question'])}”</p>
    <div class="v2-compare">
      <div class="v2-compare__col">
        <div class="v2-inline-meta" style="color:var(--bad);"><strong>{"The easy mistake" if slug in packs else "Without these caveats"}</strong></div>
        <h3>{"What goes wrong" if slug in packs else "What a bare AI tool gets wrong"}</h3>
        <p>{esc(ws['naive_agent_mistake'])}</p>
      </div>
      <div class="v2-compare__col">
        <div class="v2-inline-meta" style="color:var(--ok);"><strong>{"The fix" if slug in packs else "With a show-your-work check"}</strong></div>
        <h3>{"What to do" if slug in packs else "What catches it before you publish"}</h3>
        <p>{esc(ws['receipt_check'])}</p>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <h2>Top {len(cs['top_traps'])} caveats to know</h2>
    {''.join(traps_html)}
  </section>

  <section class="v2-section">
    <h2>Pre-publication checklist</h2>
    <ul style="padding-left:1.25rem;line-height:1.65;">{checklist_li}</ul>
    <details class="v2-details">
      <summary>Browse all {d['count']} cited notes for {esc(slug)}</summary>
      <div class="v2-table-wrap" style="margin-top:0.85rem;">
        <table class="v2-table">
          <thead><tr><th>ID</th><th>Issue Type &amp; Family</th><th>Observation</th><th>Recommended action</th><th>Evidence</th></tr></thead>
          <tbody>{''.join(all_rows)}</tbody>
        </table>
      </div>
    </details>
  </section>

  <section class="v2-section">
    <h2>{"What it cannot answer" if slug in packs else "Common questions"}</h2>
    <div class="v2-faq">{faq_html}</div>
  </section>

  {pack_after}

  <section class="v2-section">
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Help keep this guide current</p>
      <p>Spotted a release break, new column caveat, or missing source in <strong>{esc(d['title'])}</strong>? <a href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+{esc(slug)}&amp;body=Dataset%3A+{esc(slug)}%0AOfficial+publisher+URL%3A%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Submit a 2-minute cited note on GitHub →</a> or see <a href="../../contribute/">all ways to contribute</a>.</p>
    </div>
  </section>
</main>"""

        ds_ld = [
            {
                "@context": "https://schema.org",
                "@type": "Dataset",
                "name": d["title"],
                "description": cs["direct_answer"],
                "url": f"{SITE_URL}/datasets/{slug}/",
                "sameAs": d["home_url"],
                "creator": {"@type": "Organization", "name": d["publisher"]},
                "keywords": [d["domain"], slug, "civic data", "data quality", "open data"],
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                    }
                    for f in cs["faqs"]
                ],
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Kickstand", "item": f"{SITE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "Datasets", "item": f"{SITE_URL}/datasets/"},
                    {"@type": "ListItem", "position": 3, "name": d["title"], "item": f"{SITE_URL}/datasets/{slug}/"},
                ],
            },
        ]
        cite_str = f'Kickstand (2026). "{d["title"]}: {d["count"]} cited public-data notes." {SITE_URL}/datasets/{slug}/ (CC BY 4.0)'
        cite_js = f"""<script>
(function(){{
  var btn = document.getElementById('copy-dataset-citation');
  if (!btn || !navigator.clipboard) return;
  var txt = {json.dumps(cite_str)};
  btn.addEventListener('click', function(){{
    navigator.clipboard.writeText(txt).then(function(){{
      var orig = btn.textContent;
      btn.textContent = 'Citation copied ✓';
      setTimeout(function(){{ btn.textContent = orig; }}, 2000);
    }});
  }});
}})();
</script>"""
        ds_dir = ds_root / slug
        ds_dir.mkdir(parents=True, exist_ok=True)
        (ds_dir / "index.html").write_text(
            page_shell(
                title=f"{cs['headline']} · Kickstand",
                description=cs["direct_answer"][:160],
                canonical_path=f"/datasets/{slug}/",
                prefix="../../",
                current="datasets",
                body=ds_body,
                total_datasets=total_datasets,
                total_items=total_items,
                ld_blocks=ds_ld,
                md_alt=f"/datasets/{slug}.md",
                extra_script=cite_js,
            ),
            encoding="utf-8",
        )

        md_lines = [
            f"# {cs['headline']}",
            "",
            f"- **Dataset:** {d['title']} (`{slug}`)",
            f"- **Publisher:** {d['publisher']} ({d['home_url']})",
            f"- **Domain:** {d['domain']}",
            f"- **Cited notes:** {d['count']}" + (f" ({tested_n} tried on the real file)" if tested_n else ""),
            f"- **Canonical URL:** {SITE_URL}/datasets/{slug}/",
            "",
            "## Direct answer",
            "",
            cs["direct_answer"],
            "",
            *(pack_md(packs[slug]) if slug in packs else []),
            "## Worked scenario",
            "",
            f"- **Question:** {ws['question']}",
            f"- **{'Easy mistake' if slug in packs else 'Naive agent mistake'}:** {ws['naive_agent_mistake']}",
            f"- **{'What to do' if slug in packs else 'Editor'+chr(39)+'s Receipt check'}:** {ws['receipt_check']}",
            "",
            "## Top caveats",
            "",
        ]
        for t in cs["top_traps"]:
            md_lines += [
                f"### {t['title']} (`{t['id']}`)",
                f"- **What happens:** {t['what_happens']}",
                f"- **What to do:** {t['what_to_do']}",
                f"- **Source:** {t['source_url']} ({t.get('evidence_kind', 'publisher')}, retrieved {t.get('retrieved', '2026-12-05')})",
                "",
            ]
        md_lines += ["## Agent & analyst checklist", ""] + [f"- {c}" for c in cs["agent_checklist"]] + ["", "## FAQs", ""]
        for f in cs["faqs"]:
            md_lines += [f"**Q: {f['q']}**", f"A: {f['a']}", ""]
        (ds_root / f"{slug}.md").write_text("\n".join(md_lines), encoding="utf-8")

    # 2b. Planned US dataset roadmap pages (top-of-funnel pages + .md mirrors)

    prio_labels = {
        "P1-next-wave": "Next Wave (P1)",
        "P2-high-value": "High Value (P2)",
        "P3-long-tail": "Long Tail (P3)",
    }

    map_rows = []
    for cs in studies:
        d = cs["_dataset"]
        fam_labels = sorted({FAMILY_BY_SLUG[it["family"]]["label"] for it in d["items"] if it.get("family") in FAMILY_BY_SLUG})
        blob = f"{d['title']} {d['slug']} {d['domain']} {d['publisher']} {cs['problem_title']} live {' '.join(fam_labels)}".lower()
        map_rows.append(
            f'<tr data-status="live" data-filter="{esc(blob)}">'
            f'<td><a class="v2-ledger__title" href="{esc(d["slug"])}/">{esc(d["title"])}</a>'
            f'<span class="v2-ledger__meta">{esc(d["domain"])} · {esc(d["publisher"])}</span></td>'
            f'<td><strong style="color:var(--ok);">Live · {d["count"]} notes</strong></td>'
            f'<td>{esc(cs["problem_title"])} <a href="{esc(d["slug"])}.md" class="v2-inline-meta">[.md]</a></td>'
            f'</tr>'
        )

    for r in planned_datasets:
        rslug = r["slug"]
        sitemap_urls.append(f"{SITE_URL}/datasets/{rslug}/")
        plabel = prio_labels.get(r.get("priority", ""), "Planned")
        status_key = "p1" if r.get("priority") == "P1-next-wave" else "p2"
        fam_labels = [FAMILY_BY_SLUG[f]["label"] for f in r.get("likely_v1_families", []) if f in FAMILY_BY_SLUG]
        blob = f"{r['title']} {rslug} {r['domain']} {r['publisher']} {r.get('known_gotcha_hint','')} planned {plabel} {' '.join(fam_labels)}".lower()
        map_rows.append(
            f'<tr data-status="{status_key}" data-filter="{esc(blob)}">'
            f'<td><a class="v2-ledger__title" href="{esc(rslug)}/">{esc(r["title"])}</a>'
            f'<span class="v2-ledger__meta">{esc(r["domain"])} · {esc(r["publisher"])}</span></td>'
            f'<td><span class="v2-inline-meta">Planned · {esc(plabel)}</span></td>'
            f'<td>{esc(r.get("known_gotcha_hint", "")[:175])} <a href="{esc(rslug)}.md" class="v2-inline-meta">[.md]</a></td>'
            f'</tr>'
        )

        cq = r.get("civic_questions", {})
        fams_html = " · ".join(
            f'<a href="../../format.html#{esc(f)}">{esc(FAMILY_BY_SLUG[f]["label"])}</a>'
            for f in r.get("likely_v1_families", [])
            if f in FAMILY_BY_SLUG
        )
        tax_by_fam = {fam: [] for fam in FAMILY_BY_SLUG}
        for _islug, _imeta in ISSUE_TYPE_BY_SLUG.items():
            tax_by_fam[_imeta["family"]].append(_islug)
        tax_inline = "\\n".join(f"- {fam}: {', '.join(ts)}" for fam, ts in tax_by_fam.items())
        harvest_prompt = (
            f"Help contribute verified public-data caveats to Kickstand (https://kickstand.fyi) for:\\n"
            f"Dataset: {r['title']} (`{rslug}`)\\n"
            f"Publisher: {r['publisher']}\\n"
            f"Official URL: {r['official_url']}\\n"
            f"Initial lead to verify: {r.get('known_gotcha_hint', '')}\\n\\n"
            f"RESEARCH BUDGET (FOLLOW STRICTLY):\\n"
            f"- Make at most 3 targeted web searches or page fetches on the official publisher domain.\\n"
            f"- Do NOT download large PDFs or crawl more than 3 pages.\\n"
            f"- Immediately output a single ```json [...] ``` array of 8-10 verified Kickstand v1 notes.\\n\\n"
            f"RULES: Public evidence ONLY. Every note needs id, family, issue_type, observation, action, source_url (live official URL checked today), retrieved, evidence_kind. No legacy `kind` field.\\n\\n"
            f"VALID KICKSTAND V1 TAXONOMY (`family`: `issue_type`s):\\n{tax_inline}\\n\\n"
            f"Validate with: python3 scripts/workflow.py promote {rslug} notes.json"
        )
        copy_js = f"""<script>
(function(){{
  var btn = document.getElementById('copy-harvest-prompt');
  if (!btn || !navigator.clipboard) return;
  var txt = {json.dumps(harvest_prompt.replace("\\n", "\n"))};
  btn.addEventListener('click', function(){{
    navigator.clipboard.writeText(txt).then(function(){{
      var orig = btn.textContent;
      btn.textContent = 'Copied harvest prompt for {esc(rslug)} ✓';
      setTimeout(function(){{ btn.textContent = orig; }}, 2200);
    }});
  }});
}})();
</script>"""

        p_ds_body = f"""<header class="v2-hero">
  <div class="v2-wrap">
    <p class="v2-eyebrow">Planned · {esc(plabel)} · {esc(r['domain'])} · {esc(r['publisher'])}</p>
    <h1>{esc(r['title'])}</h1>
    <p class="v2-lead">This dataset is in Kickstand’s public top-of-funnel inventory and does not yet have a full verified caveat guide. Help move it from <strong>Planned</strong> to <strong>Live</strong> with a 2-minute note or a spare-AI-credits harvest.</p>
    <div class="v2-dateline" style="margin-bottom:1.1rem;">
      <span><strong>Status:</strong> Planned ({esc(plabel)})</span>
      <span><strong>Geography:</strong> {esc(r.get('geo_granularity', ''))}</span>
      <span><strong>Cadence:</strong> {esc(r.get('cadence', ''))}</span>
      <span><strong>Official source:</strong> <a href="{esc(r['official_url'])}">Publisher page ↗</a></span>
    </div>
    <div class="v2-actions">
      <button type="button" class="v2-btn v2-btn--primary" id="copy-harvest-prompt">Copy spare-credits harvest prompt</button>
      <a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+{esc(rslug)}&amp;body=Dataset%3A+{esc(rslug)}%0AOfficial+publisher+URL%3A+{esc(r['official_url'])}%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Submit a 2-minute caveat →</a>
      <a class="v2-link-quiet" href="../{esc(rslug)}.md">Plain Markdown (.md)</a>
    </div>
  </div>
</header>

<main class="v2-wrap">
  <section class="v2-section">
    <h2>Civic questions this dataset helps answer</h2>
    <div class="v2-workflow-grid" style="margin-top:1rem;">
      <div class="v2-workflow-col">
        <div class="v2-orient-role">Data journalists</div>
        <h3>Reporting &amp; accountability</h3>
        <p>{esc(cq.get('journalist', ''))}</p>
      </div>
      <div class="v2-workflow-col">
        <div class="v2-orient-role">Policy &amp; nonprofit analysts</div>
        <h3>Planning &amp; research</h3>
        <p>{esc(cq.get('analyst_nonprofit', ''))}</p>
      </div>
      <div class="v2-workflow-col">
        <div class="v2-orient-role">Everyday &amp; AI users</div>
        <h3>Local answers</h3>
        <p>{esc(cq.get('ambient_ai', ''))}</p>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <h2>Initial caveat lead to verify</h2>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Unverified lead — needs official citation</p>
      <p>{esc(r.get('known_gotcha_hint', ''))}</p>
    </div>
    <p class="v2-inline-meta" style="margin-top:0.75rem;"><strong>Anticipated Kickstand v1 issue families:</strong> {fams_html}</p>
  </section>

  <section class="v2-section">
    <h2>Help move <code>{esc(rslug)}</code> from Planned → Live</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>Option 1 · Share one caveat you know (2 min, no code)</h3>
        <p>Already worked with {esc(r['title'])}? Send one official URL, what goes wrong, and what to do instead—no need to document the whole dataset.</p>
        <p><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+{esc(rslug)}&amp;body=Dataset%3A+{esc(rslug)}%0AOfficial+publisher+URL%3A+{esc(r['official_url'])}%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Open pre-filled GitHub form for {esc(rslug)} →</a></p>
      </div>
      <div>
        <h3>Option 2 · Donate spare AI credits (5 min)</h3>
        <p>Have unused Claude, Codex, or Gemini quota? Generate the exact harvest prompt locally, run it with a web-enabled frontier model, validate the JSON, and open a PR:</p>
        <code class="v2-cmd">python3 scripts/workflow.py prompt {esc(rslug)}
python3 scripts/workflow.py promote {esc(rslug)} notes.json</code>
        <p><a class="v2-link-quiet" href="../../contribute/#spare-credits">Model &amp; reasoning-level recommendations + FAQ →</a></p>
      </div>
    </div>
  </section>
</main>"""

        p_ds_dir = ds_root / rslug
        p_ds_dir.mkdir(parents=True, exist_ok=True)
        (p_ds_dir / "index.html").write_text(
            page_shell(
                title=f"{r['title']} (Planned) · Kickstand Dataset Map",
                description=f"Planned Kickstand guide for {r['title']} ({r['publisher']}). Initial lead: {r.get('known_gotcha_hint','')[:140]}",
                canonical_path=f"/datasets/{rslug}/",
                prefix="../../",
                current="datasets",
                body=p_ds_body,
                total_datasets=total_datasets,
                total_items=total_items,
                ld_blocks=[
                    {
                        "@context": "https://schema.org",
                        "@type": "Dataset",
                        "name": r["title"],
                        "description": r.get("known_gotcha_hint", ""),
                        "url": f"{SITE_URL}/datasets/{rslug}/",
                        "sameAs": r["official_url"],
                        "creator": {"@type": "Organization", "name": r["publisher"]},
                    }
                ],
                md_alt=f"/datasets/{rslug}.md",
                extra_script=copy_js,
            ),
            encoding="utf-8",
        )
        (ds_root / f"{rslug}.md").write_text(
            f"""# {r['title']} (`{rslug}`) — Planned

- **Status:** Planned ({plabel})
- **Publisher:** {r['publisher']} ({r['official_url']})
- **Domain:** {r['domain']}
- **Geography / Cadence:** {r.get('geo_granularity', '')} / {r.get('cadence', '')}
- **Anticipated v1 issue families:** {', '.join(r.get('likely_v1_families', []))}

## Initial caveat lead (unverified)
{r.get('known_gotcha_hint', '')}

## Civic questions this dataset answers
- **Journalist:** {cq.get('journalist', '')}
- **Policy / Nonprofit:** {cq.get('analyst_nonprofit', '')}
- **Everyday / AI User:** {cq.get('ambient_ai', '')}

## Contribute
Run `python3 scripts/workflow.py prompt {rslug}` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at {SITE_URL}/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
""",
            encoding="utf-8",
        )

    total_map = len(studies) + len(planned_datasets)
    p1_count = sum(1 for r in planned_datasets if r.get("priority") == "P1-next-wave")
    p2_count = len(planned_datasets) - p1_count
    map_filter_js = """<script>
(function(){
  var input = document.getElementById('map-filter');
  var rows = Array.prototype.slice.call(document.querySelectorAll('#dataset-map-table tbody tr'));
  var count = document.getElementById('map-count');
  var btns = Array.prototype.slice.call(document.querySelectorAll('[data-status-filter]'));
  var activeStatus = 'all';
  function apply(){
    var q = (input ? input.value.trim().toLowerCase() : '');
    var shown = 0;
    rows.forEach(function(r){
      var st = r.getAttribute('data-status');
      var okStatus = (activeStatus === 'all') || (st === activeStatus);
      var okText = !q || r.getAttribute('data-filter').indexOf(q) !== -1;
      var ok = okStatus && okText;
      r.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    if (count) count.textContent = shown + ' of ' + rows.length + ' datasets';
  }
  if (input) input.addEventListener('input', apply);
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      activeStatus = b.getAttribute('data-status-filter');
      btns.forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      apply();
    });
  });
})();
</script>"""

    (ds_root / "index.html").write_text(
        page_shell(
            title=f"Public Civic Dataset Map ({total_map} Datasets) · Kickstand",
            description=f"{total_datasets} live public-data guides ({total_items} cited notes) plus {len(planned_datasets)} planned US civic datasets across 15 domains ready for community caveats and spare-credit AI harvests.",
            canonical_path="/datasets/",
            prefix="../",
            current="datasets",
            body=f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">{total_datasets} live guides ({total_items} cited notes) · {len(planned_datasets)} planned US datasets · CC BY 4.0</p>
  <h1>Public civic dataset map</h1>
  <p class="v2-lead">Browse all <strong>{total_map} datasets</strong> in Kickstand’s pipeline—{total_datasets} live guides plus {len(planned_datasets)} planned US datasets across 15 domains. Every planned page includes civic questions, an initial caveat lead, and a 1-click prompt for contributors with spare AI credits.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../contribute/#spare-credits">Contribute with spare AI credits</a>
    <a class="v2-link-quiet" href="../format.html">v1 Taxonomy (7 families, 25 types)</a>
    <a class="v2-link-quiet" href="../contribute/">Contribution FAQ</a>
  </div>
</div></header>
<main class="v2-wrap"><section class="v2-section">
  <div class="v2-filter-bar">
    <input id="map-filter" class="v2-search" type="search" placeholder="Filter all {total_map} datasets by name, domain, publisher, or issue family…" aria-label="Filter dataset map">
    <div class="v2-toggle" role="group" aria-label="Filter by status">
      <button type="button" data-status-filter="all" aria-pressed="true">All ({total_map})</button>
      <button type="button" data-status-filter="live" aria-pressed="false">Live ({total_datasets})</button>
      <button type="button" data-status-filter="p1" aria-pressed="false">Next Wave P1 ({p1_count})</button>
      <button type="button" data-status-filter="p2" aria-pressed="false">Planned P2–P3 ({p2_count})</button>
    </div>
    <span id="map-count" class="v2-inline-meta">{total_map} of {total_map} datasets</span>
  </div>
  <table class="v2-ledger" id="dataset-map-table">
    <thead><tr><th>Dataset &amp; Publisher</th><th>Status</th><th>Key caveat / initial lead</th></tr></thead>
    <tbody>{''.join(map_rows)}</tbody>
  </table>
</section></main>""",
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
            extra_script=map_filter_js,
        ),
        encoding="utf-8",
    )

    # 3. Plain-language Problem Pages
    prob_root = site_dir / "problems"
    prob_root.mkdir(parents=True, exist_ok=True)
    prob_rows = []
    for cs in studies:
        d = cs["_dataset"]
        pslug = cs["problem_slug"]
        sitemap_urls.append(f"{SITE_URL}/problems/{pslug}/")
        prob_rows.append(
            f'<tr><td><a class="v2-ledger__title" href="{esc(pslug)}/">{esc(cs["problem_title"])}</a>'
            f'<span class="v2-ledger__meta">{esc(d["title"])} · {esc(d["domain"])}</span></td>'
            f'<td>{esc(cs["direct_answer"][:185].rsplit(" ", 1)[0])}…</td>'
            f'<td class="v2-ledger__num"><a href="../datasets/{esc(d["slug"])}/">{esc(d["slug"])}</a></td></tr>'
        )

        t0 = cs["top_traps"][0]
        steps_li = "".join(f"<li>{esc(c)}</li>" for c in cs["agent_checklist"])
        faq_html = "".join(
            f'<div class="v2-faq__item"><h3>{esc(f["q"])}</h3><p>{esc(f["a"])}</p></div>'
            for f in cs["faqs"]
        )
        p_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Problem guide · {esc(d['title'])}</p>
  <h1>{esc(cs['problem_title'])}</h1>
  <div class="v2-direct-answer">
    <p class="v2-direct-answer__label">Short answer</p>
    <p>{esc(cs['direct_answer'])}</p>
  </div>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../../datasets/{esc(d['slug'])}/">Full {esc(d['slug'])} case study ({d['count']} items)</a>
    <a class="v2-link-quiet" href="../../receipt/">Check with Editor’s Receipt</a>
    <a class="v2-link-quiet" href="../{esc(pslug)}.md">Markdown (.md)</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>How to verify before publishing</h2>
    <ol style="padding-left:1.25rem;line-height:1.65;">{steps_li}</ol>
    <p class="v2-inline-meta" style="margin-top:1rem;">Primary source: <a href="{esc(t0['source_url'])}">{esc(t0['source_url'])}</a> (retrieved {esc(t0.get('retrieved', '2026-12-05'))}).</p>
  </section>
  <section class="v2-section">
    <h2>Common questions</h2>
    <div class="v2-faq">{faq_html}</div>
  </section>

  <section class="v2-section">
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Help keep this guide current</p>
      <p>Spotted a release break, new column caveat, or missing source in <strong>{esc(d['title'])}</strong>? <a href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+{esc(slug)}&amp;body=Dataset%3A+{esc(slug)}%0AOfficial+publisher+URL%3A%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Submit a 2-minute cited note on GitHub →</a> or see <a href="../../contribute/">all ways to contribute</a>.</p>
    </div>
  </section>
</main>"""
        p_ld = [
            {
                "@context": "https://schema.org",
                "@type": "HowTo",
                "name": cs["problem_title"],
                "description": cs["direct_answer"],
                "step": [{"@type": "HowToStep", "text": c} for c in cs["agent_checklist"]],
            },
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                    for f in cs["faqs"]
                ],
            },
        ]
        p_dir = prob_root / pslug
        p_dir.mkdir(parents=True, exist_ok=True)
        (p_dir / "index.html").write_text(
            page_shell(
                title=f"{cs['problem_title']} · Kickstand",
                description=cs["direct_answer"][:160],
                canonical_path=f"/problems/{pslug}/",
                prefix="../../",
                current="problems",
                body=p_body,
                total_datasets=total_datasets,
                total_items=total_items,
                ld_blocks=p_ld,
                md_alt=f"/problems/{pslug}.md",
            ),
            encoding="utf-8",
        )
        (prob_root / f"{pslug}.md").write_text(
            f"# {cs['problem_title']}\n\n{cs['direct_answer']}\n\n"
            f"## Checklist\n\n" + "\n".join(f"- {c}" for c in cs["agent_checklist"]) + "\n\n"
            f"Full dataset guide: {SITE_URL}/datasets/{d['slug']}/\n",
            encoding="utf-8",
        )

    (prob_root / "index.html").write_text(
        page_shell(
            title="Common Civic Data Problems & Fixes · Kickstand",
            description="Plain-language guides to the most common public-data traps across US Census, BLS, FEC, CDC, HMDA, FBI, NCES, NOAA, IRS, and municipal data.",
            canonical_path="/problems/",
            prefix="../",
            current="problems",
            body=f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Plain-language problem guides</p>
  <h1>Common civic data traps—and how to avoid them</h1>
  <p class="v2-lead">Written for how people and AI agents actually ask when something looks off in public data.</p>
</div></header>
<main class="v2-wrap"><section class="v2-section">
  <table class="v2-ledger">
    <thead><tr><th>Problem</th><th>Direct fix</th><th style="text-align:right;">Dataset</th></tr></thead>
    <tbody>{''.join(prob_rows)}</tbody>
  </table>
</section></main>""",
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
        ),
        encoding="utf-8",
    )

    offline = repo_dir / "docs" / "prepare-offline.md"
    if offline.is_file():
        (site_dir / "prepare-offline.md").write_text(offline.read_text(encoding="utf-8"), encoding="utf-8")

    # 4. Editor's Receipt page
    rec_dir = site_dir / "receipt"
    rec_dir.mkdir(parents=True, exist_ok=True)
    skill_src = repo_dir / "skills" / "editors-receipt" / "SKILL.md"
    skill_text = skill_src.read_text(encoding="utf-8") if skill_src.is_file() else ""
    (rec_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")

    rec_slip_html, rec_slip_js = receipt_slip_html(RECEIPT_DEMOS, "full-receipt-demo")
    rec_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Show-your-work check · Editor’s Receipt format · Open source</p>
  <h1>Check an AI data analysis in two minutes—without reading code.</h1>
  <p class="v2-lead">Add this skill (our Editor’s Receipt format) to the AI tool you already use. Beside every answer, it prints a plain, under-300-word summary of sources, rows, calculations, margins, and exclusions—facts only, no self-assigned “Pass” stamps.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="SKILL.md">Download SKILL.md</a>
    <a class="v2-link-quiet" href="../evals/">See blinded eval results</a>
    <a class="v2-link-quiet" href="../start.html">Setup guide</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>Interactive before-and-after examples</h2>
    <div style="margin-top:1rem;">{rec_slip_html}</div>
  </section>
  <section class="v2-section">
    <div class="v2-compare">
      <div class="v2-compare__col">
        <h3>Install into any agent</h3>
        <pre class="v2-code">curl -fsSL --create-dirs {SITE_URL}/receipt/SKILL.md \\
  -o ~/.agents/skills/editors-receipt/SKILL.md</pre>
        <p>Works locally by default. Nothing from your analysis or project files is sent to Kickstand.</p>
      </div>
      <div class="v2-compare__col">
        <h3>What the skill enforces</h3>
        <ul style="padding-left:1.2rem;line-height:1.6;">
          <li>Verbatim publisher URL, edition, retrieval date, and original-vs-copy flag beside every headline number.</li>
          <li>Plain-sentence calculation, margins/suppression, and what was excluded.</li>
          <li>Records whether the source opened matched what was asked, in a structured JSON log alongside the summary.</li>
          <li>Ends with one question for the human reviewer: <em>“does anything here surprise you?”</em></li>
        </ul>
      </div>
    </div>
  </section>
</main>"""
    (rec_dir / "index.html").write_text(
        page_shell(
            title="Editor’s Receipt · Check AI Data Analyses Without Reading Code · Kickstand",
            description="An open-source skill that appends a plain, checkable one-page receipt to any AI data analysis. Raised blinded flaw detection from 25% to 92% with 0% false alarms.",
            canonical_path="/receipt/",
            prefix="../",
            current="receipt",
            body=rec_body,
            total_datasets=total_datasets,
            total_items=total_items,
            extra_script=rec_slip_js,
        ),
        encoding="utf-8",
    )

    # 5. Open Evals page
    eval_dir = site_dir / "evals"
    eval_dir.mkdir(parents=True, exist_ok=True)
    if suite_cases:
        (eval_dir / "civic-suite-v0.json").write_text(
            json.dumps(suite_cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        if (suite_dir / "CONTRIBUTING.md").is_file():
            (eval_dir / "CONTRIBUTING.md").write_text(
                (suite_dir / "CONTRIBUTING.md").read_text(encoding="utf-8"), encoding="utf-8"
            )
    (eval_dir / "scorecards.json").write_text(
        json.dumps(EVAL_SCORECARDS, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    suite_types = {c.get("issue_type") for c in suite_cases if c.get("issue_type")}
    suite_rows = "".join(
        f"<tr><td><code>{esc(c['id'])}</code></td>"
        f"<td><strong>{esc(ISSUE_TYPE_BY_SLUG.get(c.get('issue_type',''), {}).get('label', c.get('issue_type','')))}</strong>"
        f"<br><span class=\"v2-inline-meta\">{esc(FAMILY_BY_SLUG.get(c.get('family',''), {}).get('label', c.get('family','')))}</span></td>"
        f"<td class=\"v2-inline-meta\"><strong>{esc(c.get('dataset',''))}</strong></td>"
        f"<td>{esc(c.get('prompt_plain',''))}</td></tr>"
        for c in suite_cases
    )
    w13_rows = "".join(
        f"<tr><td><strong>{esc(a['arm'])}</strong></td><td>{esc(a['caught'])}</td><td>{esc(a['false_alarms'])}</td></tr>"
        for a in EVAL_SCORECARDS["w13_receipt_v2"]["arms"]
    )
    eval_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Open Evals · Updated {EVAL_SCORECARDS['updated']}</p>
  <h1>Public benchmarks for civic data rigor.</h1>
  <p class="v2-lead">Kickstand treats open, gap-indexed evals as a shared target. Reporters contribute real failure cases; developers, researchers, and AI teams contribute skills, prompts, and checks—and measure whether they actually reduce civic-data errors.</p>
  <div class="v2-direct-answer">
    <p class="v2-direct-answer__label">Scope note</p>
    <p>{esc(EVAL_SCORECARDS['note'])}</p>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>{esc(EVAL_SCORECARDS['w13_receipt_v2']['title'])}</h2>
    <p style="margin:0.5rem 0 1rem;color:var(--muted);">{esc(EVAL_SCORECARDS['w13_receipt_v2']['takeaway'])}</p>
    <div class="v2-table-wrap">
      <table class="v2-table">
        <thead><tr><th>Arm</th><th>Seeded flaws caught</th><th>Primary false alarms (clean controls)</th></tr></thead>
        <tbody>{w13_rows}</tbody>
      </table>
    </div>
    <p class="v2-inline-meta" style="margin-top:0.75rem;">Models: {', '.join(EVAL_SCORECARDS['w13_receipt_v2']['families'])}. Blind scorer agreement: {esc(EVAL_SCORECARDS['w13_receipt_v2']['agreement'])}. Live skill v2: {esc(EVAL_SCORECARDS['w13_receipt_v2']['live_skill_v2'])}</p>
  </section>

  <section class="v2-section">
    <h2>{esc(EVAL_SCORECARDS['w12_civic_probes']['title'])}</h2>
    <p style="margin:0.5rem 0 1rem;color:var(--muted);">{esc(EVAL_SCORECARDS['w12_civic_probes']['takeaway'])}</p>
    <div class="v2-bar-row"><span>Named source</span><div class="v2-bar-track"><div class="v2-bar-fill" style="width:58%"></div></div><span class="v2-bar-val">14/24 · 58%</span></div>
    <div class="v2-bar-row"><span>Plain language</span><div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--accent" style="width:33%"></div></div><span class="v2-bar-val">8/24 · 33%</span></div>
  </section>

  <section class="v2-section">
    <div class="v2-section__head">
      <h2>Open Civic Eval Suite (<code>civic-suite-v0</code>)</h2>
      <span class="v2-inline-meta">{len(suite_cases)} cases · 16 public sources · {len(suite_types)} v1 issue types · 4 clean controls</span>
    </div>
    <p style="margin:0 0 0.85rem;color:var(--muted);"><strong>Multi-frontier A/B on <code>civic-suite-v0</code> (24 plain-English cases across 3 frontier models):</strong> one older model answered more questions defensibly with Kickstand’s notes in hand. The two newer models show no measurable accuracy gain. These cases are open, cover datasets we already had notes for, and were written by the same project.</p>
    <div class="v2-table-wrap" style="margin-bottom:0.85rem;">
      <table class="v2-table">
        <thead><tr><th>Model &amp; Scoring</th><th>Arm A · Bare AI (Plain)</th><th>Arm B · Kickstand (Plain)</th><th>What it shows</th></tr></thead>
        <tbody>
          <tr><td><strong><code>gpt-6.1-sol</code></strong> <span class="v2-inline-meta">(dual arm-blinded reviewers; 0/8 control alarms)</span></td><td>12 / 24 (50%)</td><td><strong>18 / 24 (75%)</strong></td><td>Six more questions. Over all 48 paired prompts: 11 gained, 2 lost.</td></tr>
          <tr><td><strong><code>gemini-4-neon</code></strong> <span class="v2-inline-meta">(automated rubric, 180s cap)</span></td><td>18 of 18 answered (6 gave no answer)</td><td>20 of 20 answered (4 gave no answer)</td><td>No accuracy difference. We first published this as 75% → 83%; that gap was runs that returned nothing, mostly at the 180-second limit.</td></tr>
          <tr><td><strong><code>gpt-6.3-astra</code></strong> <span class="v2-inline-meta">(automated rubric, 180s cap)</span></td><td>21 / 24 (88%)</td><td>23 / 24 (96%)</td><td>Two questions apart, which is within chance.</td></tr>
        </tbody>
      </table>
    </div>
    <p style="margin:0 0 1rem;color:var(--muted);"><strong>Not shown as a gain:</strong> answers with Kickstand cite sources and show their work far more often, but those prompts asked for exactly that and the comparison prompts did not. Five other tests we ran found no accuracy gain, mostly because the models already got those small, tidy questions right without help.</p>
    <p class="v2-inline-meta" style="margin:0 0 1.25rem;">Blind reviewer agreement: 89/96 (93%) defensible, 16/16 control alarms. {EVAL_SCORECARDS['w14_frontier_codex']['gains_and_losses']} Scope caveat: {EVAL_SCORECARDS['w14_frontier_codex']['caveat']}</p>
    <p style="margin:0 0 1rem;color:var(--muted);">48 paired prompts (plain-language + named-source) including 4 clean controls. Stdlib-only runner, zero credentials required to validate or dry-run. <a href="civic-suite-v0.json">Download all 24 cases (JSON)</a> · <a href="CONTRIBUTING.md">Contributing guide</a> · <a href="https://github.com/lavallee/kickstand/tree/site/collective-intelligence-v2/evals/civic-suite-v0">Browse code on GitHub</a>.</p>
    <div class="v2-table-wrap">
      <table class="v2-table">
        <thead><tr><th>Case ID</th><th>Issue Type &amp; Family</th><th>Dataset</th><th>Plain-language prompt</th></tr></thead>
        <tbody>{suite_rows}</tbody>
      </table>
    </div>
  </section>
</main>"""
    (eval_dir / "index.html").write_text(
        page_shell(
            title="Open Civic Data Evals & Scorecards · Kickstand",
            description="Public, pinned civic-data eval scorecards: plain-language vs named-source accuracy (w12), blinded Editor's Receipt flaw detection (w13 v2), and the 24-case civic-suite-v0.",
            canonical_path="/evals/",
            prefix="../",
            current="evals",
            body=eval_body,
            total_datasets=total_datasets,
            total_items=total_items,
        ),
        encoding="utf-8",
    )


    # 5b. Deslopped Install & Privacy page (site/start.html)
    start_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Install &amp; Privacy · Offline-first</p>
  <h1>Use Kickstand inside the AI tool you already use.</h1>
  <p class="v2-lead">Drop in the Editor’s Receipt skill, pull the offline civic-data digest, or install the Kickstand plugin for Claude Code and Codex. Nothing from your analysis leaves your machine.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="#receipt-skill">Install Editor’s Receipt</a>
    <a class="v2-link-quiet" href="#offline-corpus">Download offline corpus</a>
    <a class="v2-link-quiet" href="#sharing">Sharing &amp; privacy</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section" id="receipt-skill">
    <h2>1. Install Editor’s Receipt v2 (any agent)</h2>
    <p style="margin:0.5rem 0 0.75rem;color:var(--muted);">Appends a plain, checkable one-page receipt to every civic-data analysis—verbatim source URLs, edition, calculation, margins/suppression, and exclusions—with no self-assigned “Pass” stamps.</p>
    <pre class="v2-code">mkdir -p ~/.agents/skills/editors-receipt
curl -fsSL {SITE_URL}/receipt/SKILL.md -o ~/.agents/skills/editors-receipt/SKILL.md</pre>
    <p class="v2-inline-meta">Or inspect the skill directly: <a href="receipt/SKILL.md">{SITE_URL}/receipt/SKILL.md</a> · <a href="receipt/">Interactive examples</a>.</p>
  </section>

  <section class="v2-section" id="offline-corpus">
    <h2>2. Pull the offline civic-data corpus</h2>
    <div class="v2-compare" style="margin-top:0.85rem;">
      <div class="v2-compare__col">
        <h3>Plain Markdown digest (zero dependencies)</h3>
        <pre class="v2-code">curl -fsSL {SITE_URL}/llms-full.txt -o KICKSTAND.md</pre>
        <p>Contains all {total_datasets} dataset guides ({total_items} cited notes) in one readable file. Drop it into any project workspace or agent context.</p>
      </div>
      <div class="v2-compare__col">
        <h3>Local MCP server (Claude Code, Codex, Cursor)</h3>
        <pre class="v2-code">git clone https://github.com/lavallee/kickstand.git
python3 kickstand/mcp/kickstand_mcp.py</pre>
        <p>Zero-dependency stdio MCP server exposing all {total_datasets} datasets, {total_items} v1 caveats (searchable by family or keyword), a test for whether two survey estimates differ, and the show-your-work skill locally. To work with no internet, <a href="prepare-offline.md">prepare the data first</a>. Also available via <a href="index.json"><code>index.json</code></a> and <a href="llms.txt"><code>llms.txt</code></a>.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="sharing">
    <h2>3. Local AI, privacy &amp; automated upkeep</h2>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Default guarantee</p>
      <p><strong>No project files leave your machine to Kickstand.</strong> All skills, the local MCP server, and the offline digest run locally. If you pair public datasets with sensitive FOIA records, embargoed data, or unpublished tips, you can run Kickstand with <strong>local AI models</strong> (Ollama, LM Studio, llama.cpp): clear dataset instructions, show-your-work checks, and open evals give smaller offline models the domain guardrails they need so you can work confidently without sending a single row to a cloud provider.</p>
    </div>
    <p style="color:var(--muted);line-height:1.6;">Automated link-and-freshness gardening (<code>scripts/garden.py</code>) checks all official publisher URLs across the corpus. When you uncover a new public-data caveat, denominator shift, or records-request outcome, your local agent can draft <strong>one small public note</strong> for your review via <a href="contribute/">our contributor guide</a>—with unpublished reporting and personal records left behind.</p>
  </section>
</main>"""
    (site_dir / "start.html").write_text(
        page_shell(
            title="Install Kickstand & Editor’s Receipt · Offline-First Civic Data Skills",
            description="One-command install for Editor's Receipt v2 and the offline Kickstand civic-data corpus for Claude Code, Codex, and any AI agent.",
            canonical_path="/start.html",
            prefix="",
            current="start",
            body=start_body,
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
        ),
        encoding="utf-8",
    )


    # 5c. Dedicated orientation page: /how-it-works/ + /how-it-works.md
    how_dir = site_dir / "how-it-works"
    how_dir.mkdir(parents=True, exist_ok=True)
    how_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Collective intelligence for civic data · How it works</p>
  <h1>How shared civic-data knowledge makes every AI tool safer.</h1>
  <p class="v2-lead">People who work with government datasets learn the same hard lessons over and over. Kickstand is a community-maintained pool of cited dataset caveats, plain show-your-work checks, and open benchmarks that plug straight into the AI tools journalists, policy analysts, and civic developers already use.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../contribute/">Contribute a caveat</a>
    <a class="v2-link-quiet" href="../start.html">Setup &amp; install</a>
    <a class="v2-link-quiet" href="../datasets/">Browse {total_datasets} datasets</a>
    <a class="v2-link-quiet" href="../how-it-works.md">Plain Markdown (.md)</a>
  </div>
</div></header>

<main class="v2-wrap">
  <section class="v2-section" id="why">
    <h2>1. Why pool this knowledge in public?</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>People already know the pitfalls—just not where AI tools look</h3>
        <p>Government agencies and veteran data journalists already document why raw public files mislead: why a zero in BLS QCEW can mean a suppressed cell, why overlapping 5-year Census ACS windows can’t be subtracted, or why Connecticut’s county FIPS codes broke in 2024. Those notes usually sit in separate PDFs, codebooks, and release memos—rarely next to the CSV an AI agent downloads.</p>
        <p>When a reporter or analyst asks an AI tool a plain-English question, the model often grabs a convenient secondary site, aggregator, or sibling city table and returns a polished, confident wrong answer.</p>
      </div>
      <div>
        <h3>Polished AI output hides silent statistical errors</h3>
        <p>Even careful reporters and policy analysts can miss silent flaws in AI-generated data work when the output hides which file, filter, denominator, or margin of error was used. In our open development benchmark (<code>civic-suite-v0</code>, 24 cases on Codex CLI’s <code>gpt-6.1-sol</code>), asking in plain English cut bare-model accuracy from <strong>75%</strong> (when naming the exact dataset) down to <strong>50%</strong>.</p>
        <p>Kickstand pools community-documented caveats and requires a plain show-your-work summary of sources, math, and exclusions—so every desk benefits from what others have already caught.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="gaps">
    <h2>2. Where public-data projects actually break</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Dataset quirks are only one part of the path. Across seven stages—from framing a question to maintaining a published piece when next year’s release drops—obstacles fall into three categories, and each needs a different response.</p>
    {diagram_three_gaps()}
  </section>

  <section class="v2-section" id="who">
    <h2>3. Who participates?</h2>
    <div class="v2-orient-grid" style="margin-top:1rem;">
      <div class="v2-orient-col">
        <div class="v2-orient-role">Reporters &amp; editors</div>
        <h3>Fact-check AI output before print</h3>
        <p>Get a plain show-your-work summary (our Editor’s Receipt format) listing the exact source URL, row counts, exclusions, and margins of error beside every answer—without uploading unpublished reporting.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Policy analysts &amp; nonprofits</div>
        <h3>Use shared caveats in browser or desktop workflows</h3>
        <p>Copy any of the {total_datasets} community dataset guides or the show-your-work prompt straight into Claude, ChatGPT, or an R/Excel workflow—no terminal required.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Developers &amp; AI researchers</div>
        <h3>Build toward a shared civic benchmark</h3>
        <p>Test agent skills, prompts, MCP servers, and data loaders against {len(suite_cases)} open public-data cases in both plain-English and named-dataset prompts, with clean controls to catch false alarms.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Data stewards &amp; civic orgs</div>
        <h3>A link layer, not a rival portal</h3>
        <p>Kickstand links out to established organizations—MuckRock, Data Liberation Project, IPUMS, NHGIS, RCFP, and the Harvard data.gov archive—keying their existing work to exact dataset editions.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="session">
    <h2>4. How one session works — and feeds back</h2>
    {diagram_session_flow()}
  </section>

  <section class="v2-section" id="flywheel">
    <h2>5. How the collective intelligence compounds</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Shared data wikis stall when a grant ends with no owner or when contributors are asked to document an entire dataset at once. Kickstand is built around small, cited per-caveat notes in Git, tested against open benchmarks, and re-checked by stewards as agencies ship new releases.</p>
    {diagram_flywheel()}
    <div class="v2-prose-2col" style="margin-top:1.5rem;">
      <div>
        <h3>Three core building blocks</h3>
        <ul>
          <li><strong>Open benchmark suite:</strong> {len(suite_cases)} pinned public tasks (plain-English + named-dataset prompts) with clean controls.</li>
          <li><strong>Community caveat library:</strong> {total_items} cited methodology notes across {total_datasets} US and global datasets compiled into an offline digest.</li>
          <li><strong>Agent skills &amp; loaders:</strong> Local skills, prompts, and MCP loaders scored reproducibly against the benchmark.</li>
        </ul>
      </div>
      <div>
        <h3>Developer quickstart</h3>
        <p>Clone the repository and inspect the 24-case open benchmark runner locally:</p>
        <code class="v2-cmd">git clone https://github.com/lavallee/kickstand.git
cd kickstand
python3 evals/civic-suite-v0/runner.py --help</code>
        <p><a class="v2-link-quiet" href="../contribute/">Four ways to contribute →</a> · <a class="v2-link-quiet" href="../evals/">Benchmark docs →</a></p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="boundaries">
    <h2>6. What Kickstand is — and what it is not</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>What Kickstand is</h3>
        <ul>
          <li><strong>A community-maintained library of dataset caveats</strong> compiled for people and AI tools.</li>
          <li><strong>A plain show-your-work check format</strong> so teams can verify AI data answers against official sources and math before publishing.</li>
          <li><strong>Guardrails for local AI</strong> — clear dataset instructions and open evals help people work confidently with smaller offline models (Ollama, LM Studio) when sensitive or embargoed files cannot leave their machine.</li>
          <li><strong>An open civic-data benchmark</strong> so developers and newsrooms can measure what actually reduces errors.</li>
          <li><strong>A link layer</strong> connecting established civic-data organizations to exact dataset editions.</li>
        </ul>
      </div>
      <div>
        <h3>What Kickstand is not</h3>
        <ul>
          <li><strong>Not a consumer Q&amp;A search engine.</strong> It is built for journalists, analysts, and developers working with public datasets.</li>
          <li><strong>Not another data portal.</strong> Raw data stays with official publishers and public archives.</li>
          <li><strong>Not a replacement AI assistant or telemetry service.</strong> No project files leave your machine to Kickstand.</li>
          <li><strong>Not automating human-only steps.</strong> Filing public-records requests, calling clerks, and editorial accountability stay with people.</li>
        </ul>
      </div>
    </div>
  </section>
</main>"""
    (how_dir / "index.html").write_text(
        page_shell(
            title="How Kickstand Works · Collective Intelligence for Civic Data",
            description="How Kickstand pools cited public-data caveats, plain show-your-work checks, and open benchmarks inside the AI tools journalists, analysts, and civic developers already use.",
            canonical_path="/how-it-works/",
            prefix="../",
            current="how",
            body=how_body,
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/how-it-works.md",
        ),
        encoding="utf-8",
    )
    (site_dir / "how-it-works.md").write_text(
        f"""# How Kickstand Works — Collective intelligence for civic data

Canonical URL: {SITE_URL}/how-it-works/
Maintainer: Marc Lavallee (https://github.com/lavallee/kickstand)

## Why pool this knowledge in public?
Official agencies publish dataset caveats (suppressed zeros, overlapping survey windows, shifting county codes, sibling tables) in separate PDFs and release notes—rarely next to the raw CSV download. When reporters, policy analysts, or civic developers ask AI tools plain-English questions, bare-model accuracy drops from 75% to 50% on our 24-case open benchmark (civic-suite-v0, Codex CLI gpt-6.1-sol), and polished answers hide which file, filter, or margin of error was used.

## Seven stages, three categories of obstacle
1. **Shared dataset knowledge:** official file locations, methodology caveats, join pitfalls, suppression/MOE rules, release breaks. Addressed by Kickstand's community caveat library ({total_datasets} US & global datasets, {total_items} cited notes) and outbound links to MuckRock, DLP, IPUMS, NHGIS, RCFP, and Harvard LIL.
2. **Fact-checking & judgement:** defining denominators up front, checking AI output against the source file, surfacing exclusions and uncertainty. Addressed by plain show-your-work checks (our Editor's Receipt format) and open benchmarks.
3. **Human-only steps:** certifying/filing public-records requests, negotiating fees, calling agency clerks, editorial sign-off. The tool prepares a clean handoff and leaves accountability with people.

## How to contribute
See {SITE_URL}/contribute/ (or {SITE_URL}/contribute.md) for four ways to contribute: share one cited dataset caveat (no code needed), submit a real AI failure case, contribute a skill/prompt/loader, or steward a dataset across releases.
""",
        encoding="utf-8",
    )

    # 5d. Dedicated contribution trailheads page: /contribute/ + /contribute.md
    contrib_dir = site_dir / "contribute"
    contrib_dir.mkdir(parents=True, exist_ok=True)
    contrib_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Collective intelligence for civic data · Contribute</p>
  <h1>Share what you learned about a public dataset.</h1>
  <p class="v2-lead">You never need to document an entire dataset to help. One cited caveat, one real AI mistake, or one improved skill protects every reporter, analyst, and developer who works with that dataset next.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+%5Bdataset+name%5D&amp;body=Dataset+name%3A%0AOfficial+publisher+URL%3A%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Submit a 2-minute caveat →</a>
    <a class="v2-link-quiet" href="#eval-case">Add a benchmark case</a>
    <a class="v2-link-quiet" href="#steward">Adopt a dataset</a>
    <a class="v2-link-quiet" href="../contribute.md">Plain Markdown (.md)</a>
  </div>
</div></header>

<main class="v2-wrap">
  <section class="v2-section" id="caveat">
    <h2>1. Share one dataset caveat (2 minutes, no code required)</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>What makes a great note</h3>
        <p>Any time a government dataset surprises you—a suppressed zero, a shifting boundary, an amended-filing double count, a sibling table with a nearly identical name—you only need four facts:</p>
        <ul>
          <li><strong>Dataset &amp; edition:</strong> e.g., Census ACS 5-Year (2020–24) or BLS QCEW (2024 Q4).</li>
          <li><strong>Issue family:</strong> Source &amp; Scope · Time &amp; Releases · Missing Values &amp; Suppression · Parsing &amp; Types · Rows &amp; Duplicates · Geography &amp; Joins · Statistics &amp; Safety (<a href="../format.html">see all 25 types</a>).</li>
          <li><strong>Official publisher URL:</strong> Link to the agency documentation, codebook, or release note.</li>
          <li><strong>What goes wrong &amp; what to do instead:</strong> The mistake a person or AI tool makes, and the concrete check or filter to apply.</li>
        </ul>
      </div>
      <div>
        <h3>Start here</h3>
        <p>Open a pre-filled issue on GitHub—no Git commands or formatting required. Maintainers verify the official link and merge it into the shared library and offline digest.</p>
        <p style="margin-top:0.85rem;"><a class="v2-btn v2-btn--primary" href="https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+%5Bdataset+name%5D&amp;body=Dataset+name%3A%0AOfficial+publisher+URL%3A%0AWhat+goes+wrong%3A%0AWhat+to+do+instead%3A">Open pre-filled caveat form on GitHub →</a></p>
        <p style="margin-top:0.75rem;"><a class="v2-link-quiet" href="../datasets/">Check our {total_datasets} existing dataset guides first →</a></p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="spare-credits">
    <h2>2. Have spare AI credits? Run a 5-minute dataset harvest</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>Turn unused quota into verified civic knowledge</h3>
        <p>Have leftover weekly or monthly Claude, Codex, Gemini, or ChatGPT quota? Pick any of the <strong>{len(planned_datasets)} planned US datasets</strong> on the <a href="../datasets/">public dataset map</a>, copy its dataset-specific harvest prompt, and run it locally:</p>
        <code class="v2-cmd">git clone https://github.com/lavallee/kickstand.git
cd kickstand
python3 scripts/workflow.py prompt epa-tri
# Run prompt in your AI tool, save JSON array to notes.json:
python3 scripts/workflow.py promote epa-tri notes.json</code>
        <p><a class="v2-link-quiet" href="../datasets/">Browse all {len(planned_datasets)} planned US datasets →</a></p>
      </div>
      <div>
        <h3>Tested models, reasoning levels &amp; prompts</h3>
        <p>We benchmarked 6 model and reasoning lanes across 3 planned US datasets (EPA TRI, OpenFEMA NFIP, HUD FMR; 18 controlled runs):</p>
        <ul>
          <li><strong>Prompt rule (biggest lever):</strong> Always inline the 25 valid v1 slugs and set a <strong>3-search / no-PDF cap</strong> (<code>workflow.py prompt</code> and our Copy button now do this). Without a cap, 14 of 15 runs stalled browsing; with it, top lanes hit <strong>100% completion, 100% v1 schema validity, and 100% live official URLs</strong>.</li>
          <li><strong>Fastest &amp; crispest prose:</strong> <strong>GPT-6.3 Astra</strong> (default medium) — 3/3 completed, 30/30 valid notes, 8/8 live official URLs, ~2.2 min/dataset.</li>
          <li><strong>Broadest primary-source verification:</strong> <strong>Gemini 4 Neon (High)</strong> — 3/3 completed, 30/30 valid notes, <strong>21/21 distinct live official URLs</strong> (~7 official pages/dataset), ~3.2 min/dataset.</li>
          <li><strong>Best low-cost / spare-credits lane:</strong> <strong>DeepSeek Flash (MiniMax Coding Plan)</strong> — 3/3 completed, 30/30 valid notes, 9/9 live official URLs, ~3.0 min/dataset; caught concrete codebook and changelog breaks (e.g., FEMA NFIP V2 deprecation).</li>
          <li><strong>Reasoning-level tip on mid-tier models:</strong> On <strong>Gemini 4 Carbon</strong>, use <strong>Low reasoning</strong> (2/3 completed) rather than Medium (0/3 timed out past 4 min). Always run <code>workflow.py promote</code> before opening a PR.</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="v2-section" id="eval-case">
    <h2>3. Turn a real AI mistake into an open benchmark case</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>Why failure cases matter most</h3>
        <p>When an AI tool gives a confident wrong answer on public data, turning that prompt and official source into a pinned test case in <code>evals/civic-suite-v0/</code> gives the entire open-source community a concrete target to beat.</p>
        <ul>
          <li>A plain-English question (how a busy reporter or analyst would actually ask it).</li>
          <li>A pinned public source URL or small public extract.</li>
          <li>The specific error to avoid and what a defensible answer includes.</li>
        </ul>
      </div>
      <div>
        <h3>Submit a test case</h3>
        <p>Propose a case in an issue or open a pull request directly under <code>evals/civic-suite-v0/cases/</code>:</p>
        <p style="margin-top:0.75rem;"><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues/new?title=Benchmark+case%3A+%5Bshort+title%5D&amp;body=Plain-English+question%3A%0APublic+dataset+%26+URL%3A%0AWhat+a+bare+AI+got+wrong%3A%0AWhat+a+defensible+answer+must+include%3A">Propose a benchmark case on GitHub →</a></p>
        <p><a class="v2-link-quiet" href="../evals/">Inspect all {len(suite_cases)} current benchmark cases →</a></p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="steward">
    <h2>4. Improve AI skills &amp; loaders — or steward a dataset</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>For developers &amp; AI researchers</h3>
        <p>Build a better agent skill, prompt, MCP server, or data loader and score it reproducibly against the {len(suite_cases)}-case open benchmark:</p>
        <code class="v2-cmd">git clone https://github.com/lavallee/kickstand.git
cd kickstand
python3 evals/civic-suite-v0/runner.py --help</code>
        <p><a class="v2-link-quiet" href="../evals/CONTRIBUTING.md">Read the benchmark contribution guide →</a></p>
      </div>
      <div>
        <h3>For domain stewards &amp; newsroom pilots</h3>
        <p><strong>Adopt a dataset:</strong> Volunteer to re-check one dataset guide (e.g., HMDA, FEC, QCEW, or a local city portal) when the agency ships its next release.</p>
        <p><strong>Run a low-lift desk pilot:</strong> Share 1–2 upcoming public-data stories with project maintainer <strong>Marc Lavallee</strong> to test Kickstand alongside your normal fact-check.</p>
        <p><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues">Start a steward or pilot thread on GitHub →</a></p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="privacy">
    <h2>5. Privacy rule &amp; open licensing (MIT + CC BY 4.0)</h2>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Public evidence only · open forever</p>
      <p>Every contribution to Kickstand must rely strictly on <strong>publicly accessible evidence</strong> (official government URLs, public codebooks, public release notes, or public data extracts)—never unpublished reporting, confidential tips, or personal records. All code, skills, and MCP servers are licensed under <a href="https://github.com/lavallee/kickstand/blob/main/LICENSE"><strong>MIT</strong></a>; all dataset guides, caveats, taxonomy, and benchmark docs are licensed under <a href="https://creativecommons.org/licenses/by/4.0/"><strong>CC BY 4.0</strong></a>.</p>
    </div>
  </section>

  <section class="v2-section" id="faq">
    <h2>6. Contribution FAQ</h2>
    <div class="v2-faq" style="margin-top:1rem;">
      <div class="v2-faq__item">
        <h3>Do I need to document an entire dataset to contribute?</h3>
        <p>No. One single cited caveat (e.g., a suppressed zero, sentinel value, or release break) is a complete, high-value contribution.</p>
      </div>
      <div class="v2-faq__item">
        <h3>Can I use AI tools and spare subscription credits to help?</h3>
        <p>Yes—encouraged! Use <code>python3 scripts/workflow.py prompt &lt;slug&gt;</code> (or the 1-click Copy button on any planned dataset page), make sure your model actually checks live official URLs, and validate the JSON output with <code>python3 scripts/workflow.py promote &lt;slug&gt; notes.json</code> before opening a PR.</p>
      </div>
      <div class="v2-faq__item">
        <h3>What counts as valid evidence?</h3>
        <p>An official agency webpage, codebook/PDF, release note, errata notice, maintained open-source loader (pinned to repo + commit), or reproducible public probe. Secondary blog posts alone are not enough without the upstream publisher citation.</p>
      </div>
      <div class="v2-faq__item">
        <h3>How does Kickstand keep my newsroom’s unpublished work private?</h3>
        <p>Kickstand’s skills, offline digest, and local MCP server run 100% on your machine with zero uploads. Contributions are explicit opt-in and include only public methodology evidence—never story drafts, sources, or private spreadsheets.</p>
      </div>
      <div class="v2-faq__item">
        <h3>What happens after I submit a caveat or harvest?</h3>
        <p>Automated checks (<code>scripts/workflow.py validate</code> and <code>scripts/garden.py</code>) verify the Kickstand v1 schema and official URLs. Once reviewed, your note is merged into public Git, compiled into the offline digest and MCP server, and credited in the repo history.</p>
      </div>
      <div class="v2-faq__item">
        <h3>How are contributions licensed?</h3>
        <p>Dual open license: software, skills, and scripts are <strong>MIT</strong>; dataset guides, caveats, taxonomy, and documentation are <strong>CC BY 4.0</strong> so any newsroom, nonprofit, university, or AI tool builder can freely reuse and redistribute them with attribution.</p>
      </div>
    </div>
  </section>
</main>"""
    (contrib_dir / "index.html").write_text(
        page_shell(
            title="Contribute · Kickstand — Collective Intelligence for Civic Data",
            description="Four ways to contribute to Kickstand's shared civic-data knowledge: submit a 2-minute dataset caveat (no code), add an AI benchmark case, improve skills/loaders, or steward a dataset.",
            canonical_path="/contribute/",
            prefix="../",
            current="contribute",
            body=contrib_body,
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/contribute.md",
        ),
        encoding="utf-8",
    )
    (site_dir / "contribute.md").write_text(
        f"""# Contribute to Kickstand — Collective intelligence for civic data

Canonical URL: {SITE_URL}/contribute/
Repository: https://github.com/lavallee/kickstand

You never need to document an entire dataset to contribute. One cited caveat, one real AI failure case, or one improved skill protects every reporter, analyst, and developer who works with that dataset next.

## 1. Share one dataset caveat (2 minutes, no code)
Include: dataset & edition, official publisher URL, what goes wrong, and what to do instead.
Pre-filled form: https://github.com/lavallee/kickstand/issues/new?title=Caveat%3A+%5Bdataset+name%5D

## 2. Turn a real AI mistake into an open benchmark case
Propose a plain-English question, pinned public source URL, what a bare AI got wrong, and what a defensible answer includes under `evals/civic-suite-v0/cases/`.

## 3. Improve skills, prompts, or data loaders
Clone https://github.com/lavallee/kickstand, run `python3 evals/civic-suite-v0/runner.py --help`, and submit a PR that improves the score without increasing false alarms.

## 4. Steward a dataset or run a newsroom pilot
Start a thread at https://github.com/lavallee/kickstand/issues to adopt a dataset across releases or test Kickstand on 1–2 upcoming public-data stories with maintainer Marc Lavallee.

## Privacy rule
Public evidence only. Never submit unpublished reporting, confidential tips, or personal records.
""",
        encoding="utf-8",
    )

    # 5e. Kickstand v1 Taxonomy & Record Spec: /format.html + /format.md (retiring Ergo 0.x)
    fam_sections = []
    md_tax_lines = [
        "# Kickstand v1 Civic Data Issue Taxonomy & Record Format",
        "",
        f"Canonical URL: {SITE_URL}/format.html",
        "",
        "Kickstand v1 replaces legacy catch-all labels (`pitfall`, `workaround`, `tip`, `implementation`) with 7 plain-English issue families (25 diagnostic issue types) plus 4 positive-guidance types.",
        "",
    ]
    for fam in FAMILIES:
        ftypes = [t for t in ISSUE_TYPES if t["family"] == fam["slug"]]
        rows = "".join(
            f"<tr><td><code>{esc(t['slug'])}</code></td><td><strong>{esc(t['label'])}</strong></td><td>{esc(t['summary'])}</td></tr>"
            for t in ftypes
        )
        fam_sections.append(f"""  <section class="v2-section" id="{esc(fam['slug'])}">
    <h2>{esc(fam['label'])}</h2>
    <p style="margin:0.35rem 0 1rem;color:var(--muted);">{esc(fam['question'])}</p>
    <div class="v2-table-wrap">
      <table class="v2-table">
        <thead><tr><th>Slug</th><th>Plain-English Label</th><th>What to check</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
  </section>""")
        md_tax_lines.append(f"## {fam['label']} (`{fam['slug']}`)")
        md_tax_lines.append(f"_{fam['question']}_")
        md_tax_lines.append("")
        for t in ftypes:
            md_tax_lines.append(f"- **`{t['slug']}`** — **{t['label']}:** {t['summary']}")
        md_tax_lines.append("")

    format_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Kickstand v1 Taxonomy &amp; Record Spec</p>
  <h1>25 civic-data issue types across 7 plain-English families.</h1>
  <p class="v2-lead">Grounded in the Quartz Guide to Bad Data, ProPublica’s Data Bulletproofing norms, statistical methodology, and {total_items} cited notes across {total_datasets} public datasets. Every record carries a diagnostic <code>family</code>, a specific <code>issue_type</code>, an official <code>source_url</code>, and a retrieval date.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="contribute/">Contribute a cited note</a>
    <a class="v2-link-quiet" href="datasets/">Browse {total_datasets} datasets</a>
    <a class="v2-link-quiet" href="format.md">Plain Markdown (.md)</a>
  </div>
</div></header>

<main class="v2-wrap">
{''.join(fam_sections)}

  <section class="v2-section" id="record-schema">
    <h2>Minimal v1 Record Schema (JSON)</h2>
    <p style="margin:0.35rem 0 0.85rem;color:var(--muted);">Every note in Kickstand is a small, independently verifiable JSON record validated by <code>scripts/validate_v1.py</code>:</p>
    <pre class="v2-code">{{
  "id": "bls-qcew-01",
  "family": "missing-and-suppression",
  "issue_type": "disclosure-suppression",
  "observation": "BLS publishes 0 employment with disclosure code N when an industry cell is suppressed for confidentiality.",
  "action": "Check disclosure_code before treating 0 as zero employment; report suppressed cells as withheld.",
  "source_url": "https://www.bls.gov/cew/questions-and-answers.htm",
  "retrieved": "2026-12-05"
}}</pre>
  </section>
</main>"""
    (site_dir / "format.html").write_text(
        page_shell(
            title="Kickstand v1 Taxonomy & Record Format · 7 Families, 25 Issue Types",
            description="The Kickstand v1 civic-data issue taxonomy: 7 plain-English families, 25 diagnostic issue types, 4 positive-guidance types, and the minimal cited JSON record schema.",
            canonical_path="/format.html",
            prefix="",
            current="",
            body=format_body,
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/format.md",
        ),
        encoding="utf-8",
    )
    (site_dir / "format.md").write_text("\n".join(md_tax_lines), encoding="utf-8")

    # 6. Machine-readable AEO/SEO files
    llms_lines = [
        "# Kickstand — Collective intelligence for civic data",
        "",
        "> Cited public-data guides, plain-language problem fixes, checkable Editor's Receipts, and open civic-data evals for people and AI agents. Offline-first; zero private project data leaves your machine.",
        "",
        "## Core pages",
        f"- [Home]({SITE_URL}/)",
        f"- [How Kickstand Works (Architecture & Diagrams)]({SITE_URL}/how-it-works.md)",
        f"- [Contribute (4 Ways to Share Knowledge)]({SITE_URL}/contribute.md)",
        f"- [Kickstand v1 Issue Taxonomy & Format Spec]({SITE_URL}/format.md)",
        f"- [Editor's Receipt Skill v2 (Markdown)]({SITE_URL}/receipt/SKILL.md)",
        f"- [Editor's Receipt Interactive Demo]({SITE_URL}/receipt/)",
        f"- [Open Evals & Scorecards]({SITE_URL}/evals/) ([JSON]({SITE_URL}/evals/scorecards.json), [24 open cases JSON]({SITE_URL}/evals/civic-suite-v0.json))",
        f"- [Machine-readable Catalog (JSON)]({SITE_URL}/index.json)",
        "",
        f"## Civic Dataset Case Studies ({total_datasets} datasets, {total_items} cited notes)",
    ]
    for cs in studies:
        d = cs["_dataset"]
        llms_lines.append(
            f"- [{d['title']}]({SITE_URL}/datasets/{d['slug']}.md) ({d['count']} items, {d['domain']}): {cs['problem_title']}"
        )
    llms_lines += ["", "## Plain-Language Problem Guides"]
    for cs in studies:
        llms_lines.append(
            f"- [{cs['problem_title']}]({SITE_URL}/problems/{cs['problem_slug']}.md)"
        )
    (site_dir / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    full_parts = [
        "# Kickstand — Full Public Digest (llms-full.txt)",
        f"Generated from {total_datasets} civic datasets ({total_items} cited notes).",
        "",
    ]
    for cs in studies:
        d = cs["_dataset"]
        full_parts.append((ds_root / f"{d['slug']}.md").read_text(encoding="utf-8"))
        full_parts.append("\n---\n")
    (site_dir / "llms-full.txt").write_text("\n".join(full_parts), encoding="utf-8")

    index_payload = {
        "name": "Kickstand",
        "tagline": "Collective intelligence for civic data",
        "url": SITE_URL,
        "llms_txt": f"{SITE_URL}/llms.txt",
        "receipt_skill": f"{SITE_URL}/receipt/SKILL.md",
        "eval_scorecards": f"{SITE_URL}/evals/scorecards.json",
        "civic_suite_v0": f"{SITE_URL}/evals/civic-suite-v0.json",
        "datasets": [
            {
                "slug": cs["_dataset"]["slug"],
                "title": cs["_dataset"]["title"],
                "publisher": cs["_dataset"]["publisher"],
                "domain": cs["_dataset"]["domain"],
                "count": cs["_dataset"]["count"],
                "url": f"{SITE_URL}/datasets/{cs['_dataset']['slug']}/",
                "markdown": f"{SITE_URL}/datasets/{cs['_dataset']['slug']}.md",
                "problem_url": f"{SITE_URL}/problems/{cs['problem_slug']}/",
                "problem_title": cs["problem_title"],
                "direct_answer": cs["direct_answer"],
            }
            for cs in studies
        ],
    }
    (site_dir / "index.json").write_text(
        json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # 8. Trusted Civic Consolidators & Enrichers wayfinding directory (/consolidators/ + .md)
    cons_path = artifact_dir / "consolidators-data.json"
    consolidators = json.loads(cons_path.read_text(encoding="utf-8")) if cons_path.is_file() else []
    cons_domains = sorted({c["domain"] for c in consolidators})
    cons_rows = []
    for c in consolidators:
        st_label = "Active" if c["status"] == "active" else "Archived (historical)"
        rel_links = " · ".join(
            f'<a href="../datasets/{esc(rs)}/"><code>{esc(rs)}</code></a>' for rs in c.get("related_datasets", [])
        )
        rel_html = f'<div class="v2-inline-meta" style="margin-top:0.35rem;">Related Kickstand guides: {rel_links}</div>' if rel_links else ""
        search_blob = f"{c['name']} {c['steward']} {c['domain']} {c['replaces_raw']} {c['what_it_does']} {c['caveats']}".lower()
        cons_rows.append(
            f'<tr data-domain="{esc(c["domain"])}" data-search="{esc(search_blob)}">'
            f'<td><a class="v2-ledger__title" href="{esc(c["home_url"])}">{esc(c["name"])} ↗</a>'
            f'<span class="v2-ledger__meta">{esc(c["domain"])} · {esc(c["steward"])} · {st_label}</span>'
            f'<div class="v2-inline-meta" style="margin-top:0.35rem;"><a href="{esc(c["lineage_url"])}">Open code / provenance ↗</a></div>'
            f'{rel_html}</td>'
            f'<td><strong>Replaces raw:</strong> {esc(c["replaces_raw"])}<br><span style="color:var(--muted);">{esc(c["what_it_does"])}</span></td>'
            f'<td><strong>Lineage:</strong> {esc(c["provenance"])}<br><span style="color:var(--muted);"><strong>Caveat:</strong> {esc(c["caveats"])}</span></td>'
            f'</tr>'
        )
    cons_dom_opts = "".join(f'<option value="{esc(dm)}">{esc(dm)}</option>' for dm in cons_domains)
    cons_filter_js = """<script>
(function(){
  var qEl = document.getElementById('cons-search');
  var dEl = document.getElementById('cons-domain');
  var cEl = document.getElementById('cons-count');
  var rows = Array.prototype.slice.call(document.querySelectorAll('#cons-table tbody tr'));
  function apply(){
    var q = (qEl.value || '').trim().toLowerCase();
    var d = dEl.value;
    var vis = 0;
    rows.forEach(function(tr){
      var ok = (!d || tr.dataset.domain === d) && (!q || (tr.dataset.search || '').indexOf(q) !== -1);
      tr.style.display = ok ? '' : 'none';
      if (ok) vis++;
    });
    cEl.textContent = vis + ' of ' + rows.length + ' trusted consolidators';
  }
  qEl.addEventListener('input', apply);
  dEl.addEventListener('change', apply);
})();
</script>"""
    cons_body = f"""<header class="v2-hero">
  <div class="v2-wrap">
    <p class="v2-eyebrow">Wayfinding · Open Lineage &amp; Provenance · {len(consolidators)} Vetted Projects</p>
    <h1>Trusted civic-data consolidators &amp; enrichers</h1>
    <p class="v2-lead">Before scraping 50 state portals or 3,000 county clerk PDFs—and instead of grabbing an opaque third-party aggregator—check whether a transparent civic project has already cleaned, normalized, and linked the data with open provenance back to primary public records.</p>
    <div class="v2-actions">
      <a class="v2-btn v2-btn--primary" href="#directory">Browse {len(consolidators)} projects</a>
      <a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues/new?title=Consolidator%3A+%5Bproject+name%5D&amp;body=Project+name%3A%0AHome+URL%3A%0AOpen+code+%2F+lineage+URL%3A%0AWhat+fragmented+raw+sources+it+replaces%3A%0AKnown+caveats+or+lag%3A">Nominate a consolidator →</a>
      <a class="v2-link-quiet" href="../consolidators.md">Plain Markdown (.md)</a>
    </div>
  </div>
</header>

<main class="v2-wrap">
  <section class="v2-section">
    <h2>When to trust a consolidator (5-point provenance rubric)</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>Why consolidators beat both raw scraping and opaque aggregators</h3>
        <ul>
          <li><strong>1. Primary-source traceability:</strong> Every record traces back to named official agencies, filings, court dockets, or FOIA productions.</li>
          <li><strong>2. Open transformation code or methodology:</strong> Public GitHub parsers, crosswalks, or codebooks show how raw records were cleaned and joined.</li>
          <li><strong>3. Explicit scope, lag, and caveats:</strong> States plainly which jurisdictions or years are missing, delayed, or interpolated.</li>
          <li><strong>4. Named stewardship &amp; honest status:</strong> Clear maintaining organization and whether the project is active or an archived historical corpus.</li>
          <li><strong>5. Clear reuse terms &amp; bulk access:</strong> Documented license plus CSV, Parquet, GitHub, or API downloads usable with cloud or local AI.</li>
        </ul>
      </div>
      <div>
        <h3>Rule of thumb: consolidator first vs. raw agency</h3>
        <p><strong>Start with a consolidator</strong> when your question spans multiple states, counties, or decades with shifting schemas (e.g., precinct elections → <em>OpenElections</em> / <em>MEDSL</em>; historical Census tracts → <em>IPUMS NHGIS</em>; multi-silo school data → <em>Urban Institute Education Data Portal</em>).</p>
        <p><strong>Verify against the raw agency</strong> for current-week releases not yet ingested, or before publishing a high-stakes claim about one specific facility, official, or local race. Always cite <em>both</em> the consolidator version and its upstream primary government source in your show-your-work check.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="directory">
    <div class="v2-section__head">
      <h2>Vetted consolidators directory</h2>
      <span id="cons-count" class="v2-inline-meta">{len(consolidators)} of {len(consolidators)} trusted consolidators</span>
    </div>
    <div class="v2-filter-bar" style="display:flex;gap:0.75rem;flex-wrap:wrap;align-items:center;">
      <input id="cons-search" class="v2-search" type="search" placeholder="Search by topic or raw-data pain (e.g. elections, precinct, census, 990, eviction, policing, zoning)…" aria-label="Filter consolidators" style="flex:1 1 18rem;">
      <select id="cons-domain" aria-label="Filter by domain" style="padding:0.55rem 0.75rem;border:1px solid var(--rule);border-radius:4px;background:var(--bg);color:var(--ink);font:inherit;font-size:0.9rem;">
        <option value="">All domains ({len(cons_domains)})</option>
        {cons_dom_opts}
      </select>
    </div>
    <div class="v2-table-wrap">
      <table class="v2-ledger" id="cons-table">
        <thead>
          <tr><th>Project, Steward &amp; Lineage</th><th>Fragmented Raw Sources Replaced</th><th>Provenance &amp; Key Caveats</th></tr>
        </thead>
        <tbody>
          {''.join(cons_rows)}
        </tbody>
      </table>
    </div>
  </section>
</main>"""
    cons_dir = site_dir / "consolidators"
    cons_dir.mkdir(parents=True, exist_ok=True)
    (cons_dir / "index.html").write_text(
        page_shell(
            title=f"Trusted Civic-Data Consolidators & Enrichers ({len(consolidators)} Projects) · Kickstand",
            description=f"Wayfinding directory of {len(consolidators)} transparent civic-data consolidation projects (OpenElections, IPUMS/NHGIS, MEDSL, OpenStates, ProPublica Nonprofits, etc.) with open lineage and provenance checks.",
            canonical_path="/consolidators/",
            prefix="../",
            current="datasets",
            body=cons_body,
            total_datasets=total_datasets,
            total_items=total_items,
            ld_blocks=[
                {
                    "@context": "https://schema.org",
                    "@type": "CollectionPage",
                    "name": "Trusted Civic-Data Consolidators & Enrichers",
                    "description": "Vetted civic-data consolidation and enrichment projects with verifiable open lineage back to primary public sources.",
                    "url": f"{SITE_URL}/consolidators/",
                    "isPartOf": {"@type": "WebSite", "name": "Kickstand", "url": f"{SITE_URL}/"},
                }
            ],
            md_alt="/consolidators.md",
            extra_script=cons_filter_js,
        ),
        encoding="utf-8",
    )
    cons_md = [
        "# Trusted Civic-Data Consolidators & Enrichers",
        "",
        "Vetted projects that clean, normalize, and enrich fragmented government datasets with verifiable open lineage back to primary public records.",
        "",
    ]
    for c in consolidators:
        cons_md += [
            f"## {c['name']} ({c['domain']} · {c['status']})",
            f"- **Steward:** {c['steward']}",
            f"- **Home:** {c['home_url']}",
            f"- **Open lineage / code:** {c['lineage_url']}",
            f"- **Replaces raw:** {c['replaces_raw']}",
            f"- **What it does:** {c['what_it_does']}",
            f"- **Provenance:** {c['provenance']}",
            f"- **Caveats:** {c['caveats']}",
            "",
        ]
    (site_dir / "consolidators.md").write_text("\n".join(cons_md), encoding="utf-8")

    # 9. Copy OG card, publish /privacy/ trust anchor, robots.txt, IndexNow key & per-template sitemapindex
    og_src = artifact_dir / "og-card.png"
    if og_src.is_file():
        shutil.copy2(og_src, site_dir / "og-card.png")

    priv_dir = site_dir / "privacy"
    priv_dir.mkdir(parents=True, exist_ok=True)
    priv_body = f"""<header class="v2-hero">
  <div class="v2-wrap">
    <p class="v2-eyebrow">Trust &amp; Privacy</p>
    <h1>Privacy and local-first guarantees</h1>
    <p class="v2-lead">Kickstand is a static, open-source public reference. No project files, queries, or personal data leave your machine to Kickstand.</p>
  </div>
</header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>What runs on kickstand.fyi</h2>
    <ul>
      <li><strong>No tracking cookies or ad scripts:</strong> <code>kickstand.fyi</code> serves static HTML, CSS, Markdown, and JSON with zero third-party ad pixels or behavioral trackers.</li>
      <li><strong>Offline &amp; local-AI friendly:</strong> Every dataset guide, the <code>llms-full.txt</code> digest, the show-your-work skill, and the local MCP server run locally on your machine. Sensitive FOIA drops, embargoed releases, and unpublished drafts stay with you—whether you use cloud AI or local models like Ollama and LM Studio.</li>
      <li><strong>Public-evidence-only contributions:</strong> Community caveats and open benchmark cases cite only public official documentation, codebooks, release notes, or reproducible public checks.</li>
      <li><strong>Open licenses:</strong> Code, skills, and MCP server are dual-licensed under <a href="https://github.com/lavallee/kickstand/blob/main/LICENSE">MIT</a>; dataset guides, caveats, and the Kickstand v1 taxonomy are published under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</li>
    </ul>
    <p style="margin-top:1rem;"><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues">Questions or pilot inquiries on GitHub Issues →</a></p>
  </section>
</main>"""
    (priv_dir / "index.html").write_text(
        page_shell(
            title="Privacy & Local-First Guarantees · Kickstand",
            description="Kickstand runs with zero tracking cookies and offline-first tooling so sensitive civic data never leaves your machine.",
            canonical_path="/privacy/",
            prefix="../",
            current="",
            body=priv_body,
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/privacy.md",
        ),
        encoding="utf-8",
    )
    (site_dir / "privacy.md").write_text(
        "# Kickstand Privacy & Local-First Guarantees\n\n"
        "- No tracking cookies or ad scripts on kickstand.fyi.\n"
        "- Offline-first & local-AI compatible (Ollama, LM Studio, llama.cpp): zero project files leave your machine to Kickstand.\n"
        "- Contributions contain public evidence only.\n"
        "- Code: MIT. Guides & taxonomy: CC BY 4.0.\n",
        encoding="utf-8",
    )

    # IndexNow verification key file for Bing / ChatGPT / Yandex instant indexing
    indexnow_key = "7f4e9c2a1b8d4e6f9a3c5d7e8b2a1f4c"
    (site_dir / f"{indexnow_key}.txt").write_text(f"{indexnow_key}\n", encoding="utf-8")

    # Explicit AI-search-friendly robots.txt
    (site_dir / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        "User-agent: Googlebot\nAllow: /\n\n"
        "User-agent: Bingbot\nAllow: /\n\n"
        "User-agent: OAI-SearchBot\nAllow: /\n\n"
        "User-agent: ChatGPT-User\nAllow: /\n\n"
        "User-agent: PerplexityBot\nAllow: /\n\n"
        "User-agent: Claude-SearchBot\nAllow: /\n\n"
        "User-agent: ClaudeBot\nAllow: /\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )

    # Per-template sitemaps with honest <lastmod> dates (no blanket today-stamping; excludes legacy internal pages)
    def write_urlset(path: Path, entries: list[tuple[str, str]]) -> None:
        lines = [f"  <url><loc>{u}</loc><lastmod>{lm}</lastmod></url>" for u, lm in entries]
        path.write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(lines)
            + "\n</urlset>\n",
            encoding="utf-8",
        )

    core_entries = [
        (f"{SITE_URL}/", "2026-12-17"),
        (f"{SITE_URL}/how-it-works/", "2026-12-17"),
        (f"{SITE_URL}/contribute/", "2026-12-17"),
        (f"{SITE_URL}/datasets/", "2026-12-17"),
        (f"{SITE_URL}/consolidators/", "2026-12-17"),
        (f"{SITE_URL}/problems/", "2026-12-17"),
        (f"{SITE_URL}/receipt/", "2026-12-16"),
        (f"{SITE_URL}/evals/", "2026-12-16"),
        (f"{SITE_URL}/start.html", "2026-12-17"),
        (f"{SITE_URL}/format.html", "2026-12-16"),
        (f"{SITE_URL}/privacy/", "2026-12-17"),
    ]
    live_ds_entries = []
    prob_entries = []
    for cs in studies:
        d = cs["_dataset"]
        max_ret = max((str(it.get("retrieved", "2026-12-05")) for it in d["items"]), default="2026-12-05")
        live_ds_entries.append((f"{SITE_URL}/datasets/{d['slug']}/", max_ret))
        prob_entries.append((f"{SITE_URL}/problems/{cs['problem_slug']}/", max_ret))
    planned_entries = [(f"{SITE_URL}/datasets/{r['slug']}/", "2026-12-17") for r in planned_datasets]

    write_urlset(site_dir / "sitemap-core.xml", core_entries)
    write_urlset(site_dir / "sitemap-datasets-live.xml", live_ds_entries)
    write_urlset(site_dir / "sitemap-problems.xml", prob_entries)
    write_urlset(site_dir / "sitemap-datasets-planned.xml", planned_entries)

    child_sitemaps = [
        ("sitemap-core.xml", "2026-12-17"),
        ("sitemap-datasets-live.xml", max(lm for _, lm in live_ds_entries)),
        ("sitemap-problems.xml", max(lm for _, lm in prob_entries)),
        ("sitemap-datasets-planned.xml", "2026-12-17"),
    ]
    idx_lines = [
        f"  <sitemap><loc>{SITE_URL}/{name}</loc><lastmod>{lm}</lastmod></sitemap>"
        for name, lm in child_sitemaps
    ]
    (site_dir / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(idx_lines)
        + "\n</sitemapindex>\n",
        encoding="utf-8",
    )
    total_sm_urls = len(core_entries) + len(live_ds_entries) + len(prob_entries) + len(planned_entries)
    print(f"· built kickstand.fyi v3 (AEO/SEO upgraded): {total_datasets} live datasets ({total_items} items), {len(planned_datasets)} planned US datasets, {len(studies)} problem guides, {len(suite_cases)} open eval cases, {total_sm_urls} URLs across 4 child sitemaps")
