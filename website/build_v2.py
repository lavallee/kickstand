"""Generate Kickstand ('Collective intelligence for civic data') editorial reference site, AEO/SEO mirrors, and JSON-LD.

Deslopped visual grammar (Saul TASTE.md compliant): pure white paper / crisp ink, 1px hairline rules,
zero drop-shadow cards, zero pill-badge soup, zero redundant kickers, real proportional data bars,
live-filterable dataset ledger, and typeset press-check Editor's Receipt slip.

Deterministic, stdlib-only, fail-loud.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

from diagrams import diagram_flywheel, diagram_session_flow, diagram_three_gaps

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
        "title": "Civic Path Probes (w12) — Named source vs. plain language",
        "runs": 48,
        "model": "gpt-6.1-sol (arm A, no Kickstand)",
        "named_defensible": "14 / 24 (58%)",
        "plain_defensible": "8 / 24 (33%)",
        "provenance_share": "16 / 24 wrong turns (67%) were provenance failures",
        "visible_clues": "24 / 24 wrong turns left a plain-language clue in the answer",
        "takeaway": "Asking in plain language cut defensible AI answers nearly in half. Two-thirds of mistakes were provenance failures: secondary sites, aggregators, sibling tables, or unopened sources presented as official.",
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
        "takeaway": "On a frontier model, Kickstand raised plain-language defensible answers from 50% to 75% (+25 pp) — closing the plain-language gap — and named-source from 75% to 88% (+13 pp), with zero control false alarms and negligible latency overhead on clean controls.",
    },
    "w13_receipt_v2": {
        "title": "Editor's Receipt Eval (w13, receipt-v2) — Blinded flaw detection",
        "calls": 144,
        "families": ["DeepSeek (deepseek-v4-pro)", "OpenRouter (nvidia/nemotron-3-ultra-550b-a55b:free)"],
        "agreement": "142 / 144 marks (98.6%) across two independent blind scorers",
        "arms": [
            {"arm": "No receipt (N)", "caught": "9 / 36 (25%)", "false_alarms": "1 / 12 (8%)"},
            {"arm": "Facts-only receipt from mistaken agent (F)", "caught": "33 / 36 (92%)", "false_alarms": "0 / 12 (0%)"},
            {"arm": "Mistaken-agent receipt with 'Pass' labels (M)", "caught": "36 / 36 (100%)", "false_alarms": "0 / 12 (0%)"},
        ],
        "live_skill_v2": "8 / 8 substantively correct answers; 8 / 8 valid sidecars with split plan_status / receipt_status; 0 / 8 severe defects.",
        "takeaway": "Even when the mistaken agent writes the receipt, requiring plain facts raises blinded flaw detection from 25% to 92% with zero primary false alarms.",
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
        ("problems", f"{prefix}problems/", "Problems"),
        ("receipt", f"{prefix}receipt/", "Editor’s Receipt"),
        ("evals", f"{prefix}evals/", "Open Evals"),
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
      <strong>Kickstand</strong> · Open-source civic data caveats &amp; verification for AI tools.
      Initiated by <a href="https://github.com/lavallee">Marc Lavallee</a> · {total_datasets} US &amp; global datasets · {total_items} cited methodology notes.
    </div>
    <div>
      <a href="{prefix}how-it-works/">How it works</a> ·
      <a href="{prefix}llms.txt">llms.txt</a> ·
      <a href="{prefix}index.json">index.json</a> ·
      <a href="{prefix}format.html">Format spec</a> ·
      <a href="https://github.com/lavallee/kickstand/discussions">Pilots &amp; Contact</a> ·
      <a href="https://github.com/lavallee/kickstand">GitHub</a>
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
    lds = "\n".join(json_ld(b) for b in (ld_blocks or []))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canon}">{alt_tag}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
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
      + '<div class="v2-ba-label v2-ba-label--ok">With Kickstand · Caveats + Verification Slip</div>'
      + '<div>' + esc(d.kickstand_answer) + '</div>'
      + '<div class="v2-ba-note"><strong>Attached slip:</strong> ' + esc(d.receipt_facts[1]) + ' · ' + esc(d.receipt_facts[2]) + '</div>'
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
    sitemap_urls: list[str] = [
        f"{SITE_URL}/",
        f"{SITE_URL}/how-it-works/",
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
        search_blob = f"{d['title']} {d['slug']} {d['domain']} {d['publisher']} {cs['problem_title']}".lower()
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
    var promptText = "After answering this public-data question, attach a one-page Editor's Receipt (facts only — no Pass/Fail stamps):\\n1. Headline number & exact formula (numerator / denominator).\\n2. Exact official publisher URL, table ID, and release edition opened.\\n3. Any rows excluded, suppressed cells, or margin-of-error / uncertainty ranges.\\n4. Any choice that could change the conclusion (e.g., sibling table, year window, geography).\\n5. End with: Does anything here surprise you?";
    copyBtn.addEventListener('click', function(){
      navigator.clipboard.writeText(promptText).then(function(){
        var orig = copyBtn.textContent;
        copyBtn.textContent = 'Copied verification prompt ✓';
        setTimeout(function(){ copyBtn.textContent = orig; }, 2200);
      });
    });
  }
})();
</script>"""

    home_body = f"""<header class="v2-hero">
  <div class="v2-wrap v2-hero__grid">
    <div>
      <p class="v2-eyebrow">Open-source civic data layer for AI tools</p>
      <h1>Stop AI tools from misreading public data.</h1>
      <p class="v2-lead">An offline library of cited dataset caveats, plain-English verification slips, and open benchmarks—built for <strong>journalists, policy analysts, and civic developers</strong> working with public data in Claude Code, Codex, Claude, or ChatGPT.</p>
      <div class="v2-actions">
        <a class="v2-btn v2-btn--primary" href="#use">Use it in your AI tool</a>
        <a class="v2-link-quiet" href="#ledger">Browse {total_datasets} dataset guides</a>
        <a class="v2-link-quiet" href="evals/">Open benchmarks ({len(suite_cases)} cases)</a>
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
          <h2>What Kickstand is — and how to use it</h2>
          <p style="margin:0.45rem 0 0;max-width:46rem;color:var(--muted);line-height:1.55;">Public datasets are full of quiet methodology pitfalls—suppressed zeros, overlapping survey windows, shifting county boundaries, and sibling city tables. Kickstand puts those cited caveats and a one-page verification slip (our <a href="receipt/">Editor’s Receipt</a> format) inside the AI tools people already use for reporting, policy analysis, and civic software. <em>It is a toolkit for data builders and analysts, not a consumer Q&amp;A site.</em></p>
        </div>
        <a class="v2-link-quiet" href="how-it-works/">How it works &amp; diagrams →</a>
      </div>
      <div class="v2-workflow-grid">
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Terminal &amp; coding agents</div>
          <h3>Claude Code, Codex, Cursor</h3>
          <p>Install the verification-slip skill locally and download the offline dataset digest (<code>llms-full.txt</code>). No account or cloud upload required.</p>
          <code class="v2-cmd">curl -fsSL --create-dirs https://kickstand.fyi/receipt/SKILL.md \
  -o ~/.agents/skills/editors-receipt/SKILL.md</code>
          <a class="v2-link-quiet" href="start.html">Full setup (Claude Code, Codex &amp; digest) →</a>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Browser &amp; desktop AI</div>
          <h3>Claude, ChatGPT, R / Excel workflows</h3>
          <p>No terminal needed. Copy the verification-slip prompt into your chat alongside any of the {total_datasets} dataset guides.</p>
          <button type="button" class="v2-copy-btn" id="copy-browser-prompt">Copy verification-slip prompt</button>
          <p><a class="v2-link-quiet" href="#ledger">Pick a dataset guide</a> · <a class="v2-link-quiet" href="receipt/">See full example slip</a></p>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Developers &amp; eval contributors</div>
          <h3>Test skills, prompts &amp; MCP loaders</h3>
          <p>Clone the repository, run the {len(suite_cases)}-case open civic benchmark locally, and submit a cited dataset caveat or agent improvement via pull request.</p>
          <code class="v2-cmd">git clone https://github.com/lavallee/kickstand.git
python3 kickstand/evals/civic-suite-v0/runner.py --help</code>
          <a class="v2-link-quiet" href="evals/">Open benchmark &amp; scorecards →</a>
        </div>
      </div>
    </div>
  </section>

  <section class="v2-section" id="ledger">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <h2>{total_datasets} US &amp; global public dataset guides</h2>
          <p style="margin:0.35rem 0 0;color:var(--muted);font-size:0.92rem;">Every caveat links back to an official publisher page, codebook, or release note. Also available as <a href="llms.txt">llms.txt</a> and <a href="index.json">index.json</a>.</p>
        </div>
        <a class="v2-link-quiet" href="problems/">All {total_datasets} problem guides →</a>
      </div>
      <div class="v2-filter-bar">
        <input id="dataset-filter" class="v2-search" type="search" placeholder="Filter by dataset, publisher, or caveat (e.g. ACS, FEC, HMDA, ZIP)…" aria-label="Filter datasets">
        <span id="dataset-count" class="v2-inline-meta">{total_datasets} of {total_datasets} datasets · {total_items} cited notes</span>
      </div>
      <table class="v2-ledger" id="dataset-ledger">
        <thead>
          <tr><th>Dataset &amp; Publisher</th><th>Most consequential caveat</th><th style="text-align:right;">Notes</th></tr>
        </thead>
        <tbody>
          {''.join(ledger_rows)}
        </tbody>
      </table>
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
          <p>96 arm-blinded runs across 24 public civic test cases (OpenAI Codex CLI, <code>gpt-6.1-sol</code>*). Tested two ways: asking in plain English vs. naming the exact dataset. <strong>0/8 false alarms</strong> on clean controls in both arms.</p>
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
          <h3>Verification slips expose flaws without crying wolf</h3>
          <p>144 automated blinded checks across two model families (<code>deepseek-v4-pro</code> + <code>nemotron-3-ultra-550b</code>; 36 flawed drafts + 12 clean controls per mode × 3 modes). We ship facts-only slips over self-stamped “Pass” slips so reviewers check facts rather than trusting an agent’s self-grade.</p>
          <div class="v2-bar-row">
            <span>No slip · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--muted" style="width:25%"></div></div>
            <span class="v2-bar-val">9/36 · 25%</span>
          </div>
          <div class="v2-bar-row">
            <span>Facts-only slip · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:92%"></div></div>
            <span class="v2-bar-val">33/36 · 92%</span>
          </div>
          <div class="v2-bar-row">
            <span>Self-stamped slip · flaws caught</span>
            <div class="v2-bar-track"><div class="v2-bar-fill" style="width:100%"></div></div>
            <span class="v2-bar-val">36/36 · 100%</span>
          </div>
          <div class="v2-bar-row">
            <span>Facts-only slip · false alarms</span>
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
        <h2>How it works in one session</h2>
        <a class="v2-link-quiet" href="how-it-works/">Full architecture &amp; flywheel →</a>
      </div>
      {diagram_session_flow()}
    </div>
  </section>

  <section class="v2-section" id="about">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>Built in the open · Get involved</h2>
      </div>
      <div class="v2-workflow-grid">
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Stewardship</div>
          <h3>Who is behind Kickstand</h3>
          <p>Kickstand is an open-source civic data project initiated and maintained by <strong>Marc Lavallee</strong> (<a href="https://github.com/lavallee">github.com/lavallee</a>). Every dataset guide, verification format, and benchmark case lives in public Git.</p>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Newsrooms &amp; partners</div>
          <h3>Run a low-lift desk pilot</h3>
          <p>Share 1–2 upcoming public-data stories or datasets; we test Kickstand’s caveats and verification slips alongside your team’s normal fact-check and log what it catches or misses.</p>
          <p><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/discussions">Start a pilot thread on GitHub →</a></p>
        </div>
        <div class="v2-workflow-col">
          <div class="v2-orient-role">Contributors</div>
          <h3>Add a caveat or benchmark</h3>
          <p>Got burned by an official release break, sentinel value, or denominator quirk? Submit one small, cited public note or test case so the next team avoids it.</p>
          <p><a class="v2-link-quiet" href="https://github.com/lavallee/kickstand/issues">Submit a dataset caveat or PR →</a></p>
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
            "description": "Collective intelligence for civic data: verified dataset guides, checkable Editor's Receipts, and open civic-data evals for people and AI agents.",
        },
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "Kickstand & Editor's Receipt",
            "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Cross-platform",
            "url": f"{SITE_URL}/",
            "license": "https://github.com/lavallee/kickstand/blob/main/LICENSE",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        },
    ]
    (site_dir / "index.html").write_text(
        page_shell(
            title="Kickstand · Collective intelligence for civic data",
            description="Verified guides for 18 major national and global civic datasets, checkable Editor's Receipts, and open civic-data evals for journalists, nonprofits, residents, and AI agents.",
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
            all_rows.append(
                f"<tr><td><code>{esc(it['id'])}</code></td><td>{esc(it['kind'])}</td>"
                f"<td>{esc(it['observation'])}</td><td>{esc(it['action'])}</td>"
                f"<td><a href=\"{esc(it['source_url'])}\">{esc(it['evidence_kind'] or 'source')}</a> ({esc(it['retrieved'])})</td></tr>"
            )

        ws = cs["worked_scenario"]
        checklist_li = "".join(f"<li>{esc(c)}</li>" for c in cs["agent_checklist"])
        faq_html = "".join(
            f'<div class="v2-faq__item"><h3>{esc(f["q"])}</h3><p>{esc(f["a"])}</p></div>'
            for f in cs["faqs"]
        )

        ds_body = f"""<header class="v2-hero">
  <div class="v2-wrap">
    <p class="v2-eyebrow">{esc(d['domain'])} · {esc(d['publisher'])} · {d['count']} verified items</p>
    <h1>{esc(cs['headline'])}</h1>
    <p class="v2-lead">{esc(cs['who_uses_it'])}</p>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Direct answer</p>
      <p>{esc(cs['direct_answer'])}</p>
    </div>
    <div class="v2-actions">
      <a class="v2-btn v2-btn--primary" href="../../problems/{esc(cs['problem_slug'])}/">#1 problem guide</a>
      <a class="v2-link-quiet" href="{esc(d['home_url'])}">Official publisher page ↗</a>
      <a class="v2-link-quiet" href="../{esc(slug)}.md">Plain Markdown (.md)</a>
    </div>
  </div>
</header>

<main class="v2-wrap">
  <section class="v2-section">
    <h2>Worked civic scenario</h2>
    <p class="v2-q" style="margin-top:0.5rem;">“{esc(ws['question'])}”</p>
    <div class="v2-compare">
      <div class="v2-compare__col">
        <div class="v2-inline-meta" style="color:var(--bad);"><strong>Without Kickstand / Receipt</strong></div>
        <h3>What an unguided agent gets wrong</h3>
        <p>{esc(ws['naive_agent_mistake'])}</p>
      </div>
      <div class="v2-compare__col">
        <div class="v2-inline-meta" style="color:var(--ok);"><strong>With Editor’s Receipt</strong></div>
        <h3>The fact that catches it before publication</h3>
        <p>{esc(ws['receipt_check'])}</p>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <h2>Top {len(cs['top_traps'])} verified pitfalls</h2>
    {''.join(traps_html)}
  </section>

  <section class="v2-section">
    <h2>Pre-publication checklist</h2>
    <ul style="padding-left:1.25rem;line-height:1.65;">{checklist_li}</ul>
    <details class="v2-details">
      <summary>Browse all {d['count']} verified public items for {esc(slug)}</summary>
      <div class="v2-table-wrap" style="margin-top:0.85rem;">
        <table class="v2-table">
          <thead><tr><th>ID</th><th>Kind</th><th>Observation</th><th>Recommended action</th><th>Evidence</th></tr></thead>
          <tbody>{''.join(all_rows)}</tbody>
        </table>
      </div>
    </details>
  </section>

  <section class="v2-section">
    <h2>Common questions</h2>
    <div class="v2-faq">{faq_html}</div>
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
        ]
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
            ),
            encoding="utf-8",
        )

        md_lines = [
            f"# {cs['headline']}",
            "",
            f"- **Dataset:** {d['title']} (`{slug}`)",
            f"- **Publisher:** {d['publisher']} ({d['home_url']})",
            f"- **Domain:** {d['domain']}",
            f"- **Verified public items:** {d['count']}",
            f"- **Canonical URL:** {SITE_URL}/datasets/{slug}/",
            "",
            "## Direct answer",
            "",
            cs["direct_answer"],
            "",
            "## Worked scenario",
            "",
            f"- **Question:** {ws['question']}",
            f"- **Naive agent mistake:** {ws['naive_agent_mistake']}",
            f"- **Editor's Receipt check:** {ws['receipt_check']}",
            "",
            "## Top verified traps",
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

    (ds_root / "index.html").write_text(
        page_shell(
            title="Civic Dataset Case Studies · Kickstand",
            description=f"Evidence-pinned guides and traps across {total_datasets} major national and civic datasets ({total_items} verified public items).",
            canonical_path="/datasets/",
            prefix="../",
            current="datasets",
            body=f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">{total_datasets} datasets · {total_items} verified public items</p>
  <h1>National &amp; civic dataset case studies</h1>
  <p class="v2-lead">Every trap below is tied to a publisher document, loader implementation, or reproducible probe. Every page also ships as clean Markdown for AI agents.</p>
</div></header>
<main class="v2-wrap"><section class="v2-section">
  <table class="v2-ledger">
    <thead><tr><th>Dataset &amp; Publisher</th><th>Direct summary</th><th style="text-align:right;">Items</th></tr></thead>
    <tbody>{''.join(ds_index_rows)}</tbody>
  </table>
</section></main>""",
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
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

    # 4. Editor's Receipt page
    rec_dir = site_dir / "receipt"
    rec_dir.mkdir(parents=True, exist_ok=True)
    skill_src = repo_dir / "skills" / "editors-receipt" / "SKILL.md"
    skill_text = skill_src.read_text(encoding="utf-8") if skill_src.is_file() else ""
    (rec_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")

    rec_slip_html, rec_slip_js = receipt_slip_html(RECEIPT_DEMOS, "full-receipt-demo")
    rec_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-eyebrow">Editor’s Receipt · Skill v2 · Open source</p>
  <h1>Check an AI data analysis in two minutes—without reading code.</h1>
  <p class="v2-lead">Drop this skill into the AI assistant you already use. It appends a plain, under-300-word account of sources, rows, calculations, margins, and exclusions—facts only, no self-assigned “Pass” stamps.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="SKILL.md">Download SKILL.md</a>
    <a class="v2-link-quiet" href="../evals/">See blinded eval results</a>
    <a class="v2-link-quiet" href="../start.html">Install guide</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>Interactive press-check examples</h2>
    <div style="margin-top:1rem;">{rec_slip_html}</div>
  </section>
  <section class="v2-section">
    <div class="v2-compare">
      <div class="v2-compare__col">
        <h3>Install into any agent</h3>
        <pre class="v2-code">curl -fsSL {SITE_URL}/receipt/SKILL.md \\
  -o ~/.agents/skills/editors-receipt/SKILL.md</pre>
        <p>Works offline by default. Nothing from your analysis or project files is sent to Kickstand.</p>
      </div>
      <div class="v2-compare__col">
        <h3>What the skill enforces</h3>
        <ul style="padding-left:1.2rem;line-height:1.6;">
          <li>Verbatim publisher URL, edition, retrieval date, and original-vs-copy flag beside every headline number.</li>
          <li>Plain-sentence calculation, margins/suppression, and what was excluded.</li>
          <li>Split <code>plan_status</code> and <code>receipt_status</code> in a structured JSON sidecar.</li>
          <li>Ends with one question for the human editor: <em>“does anything here surprise you?”</em></li>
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
    suite_rows = "".join(
        f"<tr><td><code>{esc(c['id'])}</code></td><td>{esc(str(c.get('stage','')))}</td>"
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
      <span class="v2-inline-meta">{len(suite_cases)} cases · 16 sources · all 15 gap stages · 0 NJ cases</span>
    </div>
    <p style="margin:0 0 0.85rem;color:var(--muted);"><strong>Frontier A/B on <code>gpt-6.1-sol</code> (96 arm-blinded runs, 0 failures):</strong> {EVAL_SCORECARDS['w14_frontier_codex']['takeaway']}</p>
    <div class="v2-table-wrap" style="margin-bottom:0.85rem;">
      <table class="v2-table">
        <thead><tr><th>Arm</th><th>Plain defensible</th><th>Named defensible</th><th>Total defensible</th><th>Control false alarms</th></tr></thead>
        <tbody>
          <tr><td><strong>Arm A · Frontier baseline (no Kickstand)</strong></td><td>12 / 24 (50%)</td><td>18 / 24 (75%)</td><td>30 / 48 (63%)</td><td>0 / 8 (0%)</td></tr>
          <tr><td><strong>Arm B · Kickstand-steered (corpus + receipt v2)</strong></td><td><strong>18 / 24 (75%)</strong></td><td><strong>21 / 24 (88%)</strong></td><td><strong>39 / 48 (81%)</strong></td><td>0 / 8 (0%)</td></tr>
        </tbody>
      </table>
    </div>
    <p class="v2-inline-meta" style="margin:0 0 1.25rem;">Blind reviewer agreement: 89/96 (93%) defensible, 16/16 control alarms. {EVAL_SCORECARDS['w14_frontier_codex']['gains_and_losses']} Scope caveat: {EVAL_SCORECARDS['w14_frontier_codex']['caveat']}</p>
    <p style="margin:0 0 1rem;color:var(--muted);">48 paired prompts (plain-language + named-source) including 4 clean controls. Stdlib-only runner, zero credentials required to validate or dry-run. <a href="civic-suite-v0.json">Download all 24 cases (JSON)</a> · <a href="CONTRIBUTING.md">Contributing guide</a> · <a href="https://github.com/lavallee/kickstand/tree/site/collective-intelligence-v2/evals/civic-suite-v0">Browse code on GitHub</a>.</p>
    <div class="v2-table-wrap">
      <table class="v2-table">
        <thead><tr><th>Case ID</th><th>Stage</th><th>Dataset</th><th>Plain-language prompt</th></tr></thead>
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
        <p>Contains all {total_datasets} verified civic dataset case studies ({total_items} public items) in one readable file. Drop it into any project workspace or agent context.</p>
      </div>
      <div class="v2-compare__col">
        <h3>Claude Code / Codex plugin</h3>
        <pre class="v2-code">/plugin marketplace add lyra-forge/marketplace
/plugin install kickstand</pre>
        <p>Machine-readable JSON catalog also available at <a href="index.json"><code>index.json</code></a> and <a href="llms.txt"><code>llms.txt</code></a>.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="sharing">
    <h2>3. Sharing and privacy (D5 boundary)</h2>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Default guarantee</p>
      <p><strong>Zero bytes of your project data leave your machine to Kickstand.</strong> All skills and the offline digest run locally. Your AI provider sees only what you send to your own agent.</p>
    </div>
    <p style="color:var(--muted);line-height:1.6;">When you uncover a new public-data trap, denominator shift, or records-request outcome you want the next reporter or resident to know, you contribute <strong>one small public item</strong> (publisher URL, edition, hash, and plain finding) via a pull request—with unpublished reporting, tips, and personal records left behind. See <a href="evals/CONTRIBUTING.md">how to contribute a failure case or steering skill</a>.</p>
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
  <p class="v2-eyebrow">How it works · Architecture &amp; scope</p>
  <h1>Why an open caveat library for AI civic-data work?</h1>
  <p class="v2-lead">Between a public-data question and a publishable answer sit methodology caveats, verification gaps, and human-only steps that a bare chatbot misses. Kickstand puts cited dataset knowledge, one-page verification slips, and open benchmarks inside the AI tools journalists, analysts, and civic developers already use.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../start.html">Setup &amp; install</a>
    <a class="v2-link-quiet" href="../datasets/">Browse {total_datasets} datasets</a>
    <a class="v2-link-quiet" href="../evals/">Open benchmarks ({len(suite_cases)} cases)</a>
    <a class="v2-link-quiet" href="../how-it-works.md">Plain Markdown (.md)</a>
  </div>
</div></header>

<main class="v2-wrap">
  <section class="v2-section" id="why">
    <h2>1. Why does Kickstand exist?</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>Official caveats rarely live next to the download</h3>
        <p>Government agencies and veteran data journalists already document why raw public files mislead: why a zero in BLS QCEW can mean a suppressed cell, why overlapping 5-year Census ACS windows can’t be subtracted, or why Connecticut’s county FIPS codes broke in 2024. Those notes usually sit in separate PDFs, codebooks, and release memos—rarely attached to the CSV an AI agent downloads.</p>
        <p>When a reporter or analyst asks an AI tool a plain-English question, the model often grabs a convenient secondary site, aggregator, or sibling city table and returns a polished, confident wrong answer.</p>
      </div>
      <div>
        <h3>Polished AI output hides silent statistical errors</h3>
        <p>Even careful reporters and policy analysts can miss silent flaws in AI-generated data work when the output hides which file, filter, denominator, or margin of error was used. In our open development benchmark (<code>civic-suite-v0</code>, 24 cases on Codex CLI’s <code>gpt-6.1-sol</code>), asking in plain English cut bare-model accuracy from <strong>75%</strong> (when naming the exact dataset) down to <strong>50%</strong>.</p>
        <p>Kickstand puts the documented caveats and a plain-English source-and-math check directly into the workflow—so teams spend their time verifying findings instead of hunting for hidden pitfalls.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="gaps">
    <h2>2. Where public-data projects actually break</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Dataset quirks are only one part of the path. Across seven stages—from framing a question to maintaining a published piece when next year’s release drops—obstacles fall into three categories, and each needs a different response.</p>
    {diagram_three_gaps()}
  </section>

  <section class="v2-section" id="who">
    <h2>3. Who is it for?</h2>
    <div class="v2-orient-grid" style="margin-top:1rem;">
      <div class="v2-orient-col">
        <div class="v2-orient-role">Reporters &amp; editors</div>
        <h3>Faster pre-publication checks</h3>
        <p>Attach a one-page verification slip (our Editor’s Receipt format) to every AI-assisted analysis so reporters and editors can check the exact source URL, row counts, exclusions, and margins of error before print—without uploading unpublished reporting.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Policy analysts &amp; nonprofits</div>
        <h3>Official caveats in browser or desktop workflows</h3>
        <p>Copy any of the {total_datasets} plain-Markdown dataset guides or the verification prompt straight into Claude, ChatGPT, or an R/Excel workflow—no terminal required.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Developers &amp; AI researchers</div>
        <h3>A shared, pinned civic benchmark</h3>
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
    <h2>4. How one session works</h2>
    {diagram_session_flow()}
  </section>

  <section class="v2-section" id="flywheel">
    <h2>5. How the open library grows—and stays current</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Shared data wikis stall when a grant ends with no owner or when contributors are asked to document an entire dataset at once. Kickstand is built around small, cited per-caveat records in Git, tested against open benchmarks, and re-checked as agencies ship new releases.</p>
    {diagram_flywheel()}
    <div class="v2-prose-2col" style="margin-top:1.5rem;">
      <div>
        <h3>Three core building blocks</h3>
        <ul>
          <li><strong>Open benchmark suite:</strong> {len(suite_cases)} pinned public tasks (plain-English + named-dataset prompts) with clean controls.</li>
          <li><strong>Cited caveat library:</strong> {total_items} methodology notes across {total_datasets} US and global datasets compiled into an offline digest.</li>
          <li><strong>Agent skills &amp; loaders:</strong> Local skills, prompts, and MCP loaders scored reproducibly against the benchmark.</li>
        </ul>
      </div>
      <div>
        <h3>Developer quickstart</h3>
        <p>Clone the repository and inspect the 24-case open benchmark runner locally:</p>
        <code class="v2-cmd">git clone https://github.com/lavallee/kickstand.git
cd kickstand
python3 evals/civic-suite-v0/runner.py --help</code>
        <p><a class="v2-link-quiet" href="../evals/">Read full benchmark &amp; scoring docs →</a></p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="boundaries">
    <h2>6. What Kickstand is — and what it is not</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>What Kickstand is</h3>
        <ul>
          <li><strong>An offline library of dataset caveats</strong> and an agent skill that runs inside the AI tools you already use.</li>
          <li><strong>A plain-English verification slip format</strong> (Editor’s Receipt) for checking AI data work before publication.</li>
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
            title="How Kickstand Works · Why It Exists, Who It’s For & Diagrams",
            description="How Kickstand connects cited public-data caveats, plain-English verification slips, and open benchmarks inside the AI tools journalists, analysts, and civic developers already use.",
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
        f"""# How Kickstand Works — Open civic-data caveats & verification for AI tools

Canonical URL: {SITE_URL}/how-it-works/
Maintainer: Marc Lavallee (https://github.com/lavallee/kickstand)

## Why this exists
Official agencies publish dataset caveats (suppressed zeros, overlapping survey windows, shifting county codes, sibling tables) in separate PDFs and release notes—rarely next to the raw CSV download. When reporters, policy analysts, or civic developers ask AI tools plain-English questions, bare-model accuracy drops from 75% to 50% on our 24-case open benchmark (civic-suite-v0, Codex CLI gpt-6.1-sol), and polished answers hide which file, filter, or margin of error was used.

## Seven stages, three categories of obstacle
1. **Shared dataset knowledge:** official file locations, methodology caveats, join pitfalls, suppression/MOE rules, release breaks. Addressed by Kickstand's offline caveat library ({total_datasets} US & global datasets, {total_items} cited notes) and outbound links to MuckRock, DLP, IPUMS, NHGIS, RCFP, and Harvard LIL.
2. **Verification & judgement:** defining denominators up front, checking AI output against the source file, surfacing exclusions and uncertainty. Addressed by the one-page verification slip (Editor's Receipt) and open benchmarks.
3. **Human-only steps:** certifying/filing public-records requests, negotiating fees, calling agency clerks, editorial sign-off. The tool prepares a clean handoff and leaves accountability with people.

## Who it is for
- **Reporters & editors:** pre-publication checks on AI-assisted analyses without uploading unpublished reporting.
- **Policy analysts & nonprofits:** plain-Markdown dataset guides and verification prompts usable in browser Claude/ChatGPT or R/Excel workflows.
- **Developers & AI researchers:** {len(suite_cases)}-case open benchmark for testing skills, prompts, MCP servers, and data loaders.
- **Data stewards & civic orgs:** small, cited per-caveat notes in Git that stay linked to official releases.

## Privacy by default
Runs locally; no project files leave your machine to Kickstand. Contributions are explicit opt-in pull requests containing public methodology evidence only.
""",
        encoding="utf-8",
    )

    # 6. Machine-readable AEO/SEO files
    llms_lines = [
        "# Kickstand — Collective intelligence for civic data",
        "",
        "> Verified public-data guides, plain-language problem fixes, checkable Editor's Receipts, and open civic-data evals for people and AI agents. Offline-first; zero private project data leaves your machine.",
        "",
        "## Core pages",
        f"- [Home]({SITE_URL}/)",
        f"- [How Kickstand Works (Architecture & Diagrams)]({SITE_URL}/how-it-works.md)",
        f"- [Editor's Receipt Skill v2 (Markdown)]({SITE_URL}/receipt/SKILL.md)",
        f"- [Editor's Receipt Interactive Demo]({SITE_URL}/receipt/)",
        f"- [Open Evals & Scorecards]({SITE_URL}/evals/) ([JSON]({SITE_URL}/evals/scorecards.json), [24 open cases JSON]({SITE_URL}/evals/civic-suite-v0.json))",
        f"- [Machine-readable Catalog (JSON)]({SITE_URL}/index.json)",
        "",
        f"## Civic Dataset Case Studies ({total_datasets} datasets, {total_items} verified items)",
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
        f"Generated from {total_datasets} verified civic datasets ({total_items} public items).",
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

    sm_entries = "\n".join(f"  <url><loc>{u}</loc></url>" for u in sitemap_urls)
    (site_dir / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_entries}\n</urlset>\n',
        encoding="utf-8",
    )
    print(f"· built kickstand.fyi v3 (deslopped): {total_datasets} datasets ({total_items} items), {len(studies)} problem guides, {len(suite_cases)} open eval cases, llms.txt, {len(sitemap_urls)} sitemap URLs")
