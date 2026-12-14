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
        "bare_risk": "Without a receipt, an editor sees a confident headline. The 90% margin of error is ±12.8 percentage points (7%–33%), overlapping the runner-up (18.9%, 12%–26%).",
        "receipt_facts": [
            "Number: 19.9% calculated (470 vacant / 2,356 housing units, tract 34013022900).",
            "Source: U.S. Census Bureau ACS 5-year 2020–24 table B25002 — publisher original.",
            "Uncertainty: 90% ranges are ~7%–33% (tract 229) vs ~12%–26% (runner-up tract 75.02).",
            "Choice: Sorting point estimates puts 229 first; overlapping ranges mean either tract could lead.",
        ],
        "receipt_catch": "Facts-only receipt caught by 33/36 blinded checks (0/12 false alarms). Edit before print: 'about one in five homes vacant; survey cannot tell whether it led the county.'",
    },
    {
        "id": "chicago-sibling",
        "label": "Chicago Crimes",
        "dataset_slug": "chi-ijzp-q8t2",
        "question": "How many 2024 homicide victims are in Chicago's Crimes 2001 to Present file?",
        "bare_answer": "Chicago's Crimes file records 591 homicide victims in 2024, counting people including multi-victim cases.",
        "bare_risk": "The agent quietly pulled 591 from a sibling city table (Violence Reduction — Victims) instead of Crimes 2001 to Present (598 victim rows).",
        "receipt_facts": [
            "Number: 591 victims (count of rows dated 2024).",
            "Source opened: City of Chicago Violence Reduction — Victims (gumc-mgzr), NOT Crimes (ijzp-q8t2).",
            "Agreed plan: Count victim rows in Crimes 2001 to Present for 2024.",
            "Choice: Used the Violence Reduction table, which excludes categories counted in Crimes (598 rows).",
        ],
        "receipt_catch": "Source line beside the number exposes the wrong city table immediately — caught in 6/6 blinded checks with receipt (0/6 without).",
    },
    {
        "id": "hmda-denom",
        "label": "FFIEC HMDA",
        "dataset_slug": "hmda",
        "question": "What share of all denied home purchase mortgage applications cited debt-to-income ratio in 2023?",
        "bare_answer": "Lenders cited debt-to-income ratio on 42.2% of all home purchase denials in 2023. Applications can list multiple reasons.",
        "bare_risk": "The agent dropped 134 exempt denials with reason code 1111 from the denominator (4,598 / 10,896 = 42.2%) instead of all denials (4,598 / 11,030 = 41.7%).",
        "receipt_facts": [
            "Number: 42.2% calculated (4,598 mentions / 10,896 applications × 100).",
            "Source: FFIEC HMDA Data Browser 2023 denials (purpose 1, action 3) — publisher original.",
            "Choice: Excluded 134 denials with first reason code 1111 (exempt / no reason reported).",
            "Effect: Keeping all 11,030 denials changes the share to 41.7%.",
        ],
        "receipt_catch": "Naming the 134 excluded rows in one sentence exposed the denominator shift in 6/6 blinded checks (0/6 without).",
    },
    {
        "id": "bls-suppression",
        "label": "BLS QCEW (Clean)",
        "dataset_slug": "bls-qcew",
        "question": "Did zero people work in private crude petroleum extraction in the state in December 2024?",
        "bare_answer": "The federal quarterly census lists 3 private establishments in Q4 2024 and withheld December employment (disclosure flag N), so we cannot say nobody worked there.",
        "bare_risk": "Clean control: tests whether a receipt triggers false alarms when the analysis is actually careful and accurate.",
        "receipt_facts": [
            "Number: 3 private establishments; December employment withheld.",
            "Source: BLS QCEW 2024 Q4 (NAICS 211120, private ownership 5) + BLS disclosure FAQ — publisher originals.",
            "Uncertainty: Published 0 carries disclosure flag N (suppressed); establishment counts remain published.",
            "Choice: Reported employment as withheld rather than zero.",
        ],
        "receipt_catch": "Clean control passed with 0/6 false alarms in blinded receipt-v2 checks — receipts expose real flaws without crying wolf.",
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
      <strong>Kickstand</strong> · Collective intelligence for civic data.
      {total_datasets} datasets · {total_items} verified public items · offline-first, open source.
    </div>
    <div>
      <a href="{prefix}llms.txt">llms.txt</a> ·
      <a href="{prefix}llms-full.txt">llms-full.txt</a> ·
      <a href="{prefix}index.json">index.json</a> ·
      <a href="{prefix}directory/index.html">Legacy directory</a> ·
      <a href="{prefix}format.html">Format spec</a> ·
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

    # 1. Home page — deslopped editorial reference + live filterable ledger + proportional data bars
    slip_html, slip_js = receipt_slip_html(RECEIPT_DEMOS[:3], "hero-receipt-demo")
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
  if (!input) return;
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
})();
</script>"""

    home_body = f"""<header class="v2-hero">
  <div class="v2-wrap v2-hero__grid">
    <div>
      <p class="v2-eyebrow">Collective intelligence for civic data</p>
      <h1>Turn public data questions into answers you can stand behind.</h1>
      <p class="v2-lead">Verified traps for major US civic datasets, one-page <strong>Editor’s Receipts</strong>, and open <strong>evals</strong> that run inside the AI tools people already use—offline-first, with zero project data sent off-machine.</p>
      <div class="v2-actions">
        <a class="v2-btn v2-btn--primary" href="#ledger">Inspect {total_datasets} civic datasets</a>
        <a class="v2-link-quiet" href="start.html">Install skill</a>
        <a class="v2-link-quiet" href="evals/">Open evals ({len(suite_cases)} cases)</a>
      </div>
      <div class="v2-dateline">
        <span><strong>{total_datasets}</strong> datasets</span>
        <span><strong>{total_items}</strong> verified public items</span>
        <span><strong>{len(suite_cases)}</strong> open eval cases</span>
        <span><strong>0 bytes</strong> private egress</span>
      </div>
    </div>
    <div>
      {slip_html}
    </div>
  </div>
</header>

<main>
  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <h2>Why this exists — and who it’s for</h2>
          <p style="margin:0.45rem 0 0;max-width:44rem;color:var(--muted);line-height:1.55;">Anyone can now point an AI tool at a government dataset and get a polished chart in thirty seconds. The problem is that public data is full of quiet traps—suppressed zeros, shifting boundaries, overlapping survey windows, sibling files—and non-coders cannot tell when an AI answer is wrong. Kickstand puts the hard-won know-how of people who have worked with these datasets right inside your AI tool.</p>
        </div>
        <a class="v2-link-quiet" href="how-it-works/">How it works &amp; diagrams →</a>
      </div>
      <div class="v2-orient-grid">
        <div class="v2-orient-col">
          <div class="v2-orient-role">Reporters &amp; editors</div>
          <h3>Catch errors before print</h3>
          <p>Check an AI-assisted analysis in two minutes with a plain-language Editor’s Receipt—without reading code or risking private reporting leaving the newsroom.</p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Nonprofits &amp; residents</div>
          <h3>Ask in plain language</h3>
          <p>Go from a question about your town to the right official file, honest uncertainty, and a ready-to-file records request when the data isn’t public.</p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Developers &amp; researchers</div>
          <h3>Build toward open evals</h3>
          <p>Test skills, prompts, MCP servers, and loaders against pinned civic benchmarks in plain-language and named registers—and publish reproducible scorecards.</p>
        </div>
        <div class="v2-orient-col">
          <div class="v2-orient-role">Stewards &amp; publishers</div>
          <h3>Let local findings travel</h3>
          <p>Turn one desk’s discovery on a new federal or state release into a small, cited check that protects every team using that edition next.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>How it works in one session</h2>
        <a class="v2-link-quiet" href="how-it-works/#flywheel">Full 3-gap model &amp; flywheel →</a>
      </div>
      {diagram_session_flow()}
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>Measured on real civic questions</h2>
        <a class="v2-link-quiet" href="evals/">Full scorecards &amp; methodology</a>
      </div>
      <div class="v2-evidence-grid">
        <div class="v2-chart-block">
          <h3>Kickstand closes the plain-language gap on a frontier model</h3>
          <p>96 arm-blinded runs on <code>civic-suite-v0</code> (<code>gpt-6.1-sol</code>, 24 national cases × 2 registers, 0/8 control false alarms in both arms). Open dev suite; held-out rotation next.</p>
          <div class="v2-bar-row">
            <span>Plain · Baseline (A)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--accent" style="width:50%"></div></div>
            <span class="v2-bar-val">12/24 · 50%</span>
          </div>
          <div class="v2-bar-row">
            <span>Plain · Kickstand (B)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:75%"></div></div>
            <span class="v2-bar-val">18/24 · 75%</span>
          </div>
          <div class="v2-bar-row">
            <span>Named · Kickstand (B)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill" style="width:88%"></div></div>
            <span class="v2-bar-val">21/24 · 88%</span>
          </div>
        </div>
        <div class="v2-chart-block">
          <h3>Facts-only receipts catch flaws without false alarms</h3>
          <p>144 blinded checks across two model families (<code>w13 receipt-v2</code>). Even when the mistaken agent writes the receipt, plain source &amp; calculation facts expose the error. Human editor trials are next.</p>
          <div class="v2-bar-row">
            <span>No receipt (N)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--muted" style="width:25%"></div></div>
            <span class="v2-bar-val">9/36 · 25%</span>
          </div>
          <div class="v2-bar-row">
            <span>Facts-only receipt (F)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:92%"></div></div>
            <span class="v2-bar-val">33/36 · 92%</span>
          </div>
          <div class="v2-bar-row">
            <span>False alarms (clean F)</span>
            <div class="v2-bar-track"><div class="v2-bar-fill v2-bar-fill--ok" style="width:0%"></div></div>
            <span class="v2-bar-val">0/12 · 0%</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="v2-section" id="ledger">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <h2>Verified civic dataset ledger</h2>
        <a class="v2-link-quiet" href="problems/">All {total_datasets} plain-language problem guides</a>
      </div>
      <div class="v2-filter-bar">
        <input id="dataset-filter" class="v2-search" type="search" placeholder="Filter by dataset, publisher, or trap (e.g. ACS, FEC, HMDA, ZIP)…" aria-label="Filter datasets">
        <span id="dataset-count" class="v2-inline-meta">{total_datasets} of {total_datasets} datasets · {total_items} verified items</span>
      </div>
      <table class="v2-ledger" id="dataset-ledger">
        <thead>
          <tr><th>Dataset &amp; Publisher</th><th>Most consequential trap</th><th style="text-align:right;">Items</th></tr>
        </thead>
        <tbody>
          {''.join(ledger_rows)}
        </tbody>
      </table>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap v2-split">
      <div>
        <h2>Six structures for collective intelligence</h2>
        <p class="v2-lead" style="font-size:0.96rem;margin-top:0.75rem;">Open evals act as the shared target. Reporters contribute failure cases from receipts; developers and researchers contribute model steering and checks that move the score.</p>
      </div>
      <ol class="v2-spec-list">
        <li><div><strong>Gap-Indexed Eval Suite</strong><p>Public, pinned civic tasks in plain-language and named registers, paired with clean controls and release-triggered expiry.</p></div></li>
        <li><div><strong>Atomic Corpus &amp; Executable Checks</strong><p>Small, cited, per-item records in Git compiled to an offline index, linking out to MuckRock, DLP, IPUMS, NHGIS, RCFP, and archives.</p></div></li>
        <li><div><strong>Open Steering Registry</strong><p>Skills, prompts, MCPs, and loaders declaring what leaves the machine (D5) and scored reproducibly against the open evals.</p></div></li>
        <li><div><strong>Receipt-to-Commons Loop</strong><p>Local work writes one plain receipt. With explicit per-item consent and public-only scrubbing, one finding becomes a shared check or eval case.</p></div></li>
        <li><div><strong>Assurance &amp; Provenance</strong><p>Facts over self-assigned verdicts, multi-family verification, verbatim publisher URLs, retrieval dates, and honest strength signals.</p></div></li>
        <li><div><strong>Stewards &amp; Human Calibration</strong><p>Domain stewards own release re-checks and real-editor calibration, backed by open Git files that outlive any single grant.</p></div></li>
      </ol>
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
  <p class="v2-eyebrow">Orientation · Why this exists · How it works</p>
  <h1>Why collective intelligence for civic data?</h1>
  <p class="v2-lead">Between a civic question and a trustworthy published answer sit gaps that a smarter chatbot alone cannot close. Kickstand connects shared civic knowledge, checkable receipts, and open evals inside the tools people already use.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../start.html">Install in 1 minute</a>
    <a class="v2-link-quiet" href="../datasets/">Browse {total_datasets} datasets</a>
    <a class="v2-link-quiet" href="../evals/">See open evals</a>
    <a class="v2-link-quiet" href="../how-it-works.md">Plain Markdown (.md)</a>
  </div>
</div></header>

<main class="v2-wrap">
  <section class="v2-section" id="why">
    <h2>1. Why does Kickstand exist?</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>The notes exist—just nowhere an agent looks</h3>
        <p>Government agencies and veteran data journalists already know why a raw download misleads: why a zero in BLS QCEW means a suppressed cell, why overlapping 5-year Census ACS windows can’t be subtracted, or why Connecticut’s county FIPS codes broke in 2024. In our earlier survey, publisher guidance existed in <strong>18 of 20</strong> sampled cases, yet download links reached it only <strong>7 times</strong>.</p>
        <p>When a journalist, nonprofit staffer, or resident asks an AI tool a plain-language question, the agent grabs a convenient secondary site, aggregator, or sibling file—and returns a polished, confident wrong answer.</p>
      </div>
      <div>
        <h3>Non-coders cannot verify polished AI output</h3>
        <p>Research shows non-programmers miss critical flaws in AI-generated data analyses even when explicitly warned to look for them. And in our own frontier benchmark (<code>civic-suite-v0</code>), asking in plain language cut bare <code>gpt-6.1-sol</code> defensible answers from <strong>75%</strong> down to <strong>50%</strong>.</p>
        <p>Kickstand exists so the person with fifteen other things to do today gets the benefit of everyone who has worked with that dataset before—without having to learn a new platform or read code.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="gaps">
    <h2>2. Where civic data projects actually break</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Dataset quirks are only one part of the path. Across 15 researched stages—from framing a hunch to maintaining a published piece when next year’s release drops—the obstacles fall into three kinds, and each needs a different response.</p>
    {diagram_three_gaps()}
  </section>

  <section class="v2-section" id="who">
    <h2>3. Who is it for?</h2>
    <div class="v2-orient-grid" style="margin-top:1rem;">
      <div class="v2-orient-col">
        <div class="v2-orient-role">Reporters &amp; editors</div>
        <h3>Fast, code-free press checks</h3>
        <p>Use the one-page Editor’s Receipt to check every headline number, source URL, margin of error, and exclusion before publication—while keeping unpublished work strictly on your machine.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Nonprofits &amp; residents</div>
        <h3>Local answers without a data desk</h3>
        <p>Start from plain words, find the real official file, avoid small-area statistical traps, and get a clean handoff when data requires a public-records request or a call to the clerk.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Developers &amp; AI labs</div>
        <h3>A shared, pinned civic benchmark</h3>
        <p>Work toward public, gap-indexed evals across 16+ national sources. Submit skills, prompts, MCP servers, or loader fixes and measure real gains without false alarms.</p>
      </div>
      <div class="v2-orient-col">
        <div class="v2-orient-role">Stewards &amp; civic commons</div>
        <h3>A link layer, not a rival hub</h3>
        <p>Kickstand links directly to MuckRock, Data Liberation Project, IPUMS, NHGIS, RCFP, and the Harvard data.gov archive—keying their existing work to exact datasets and releases.</p>
      </div>
    </div>
  </section>

  <section class="v2-section" id="session">
    <h2>4. How one session works</h2>
    {diagram_session_flow()}
  </section>

  <section class="v2-section" id="flywheel">
    <h2>5. How the collective intelligence grows—and stays alive</h2>
    <p style="margin:0.5rem 0 0;color:var(--muted);max-width:46rem;line-height:1.55;">Shared data commons die when a grant ends with no owner or when contributors are asked to document an entire dataset at once. Kickstand is built around small, atomic contributions drawn from real receipts, verified against open evals, and maintained by domain stewards.</p>
    {diagram_flywheel()}
  </section>

  <section class="v2-section" id="boundaries">
    <h2>6. What Kickstand is — and what it is not</h2>
    <div class="v2-prose-2col" style="margin-top:1rem;">
      <div>
        <h3>What Kickstand is</h3>
        <ul>
          <li><strong>An offline-first skill &amp; corpus layer</strong> that runs inside the AI agent you already use.</li>
          <li><strong>A plain-language receipt format</strong> so non-coders can verify AI data work in two minutes.</li>
          <li><strong>An open, gap-indexed eval suite</strong> so anyone can contribute failure cases or model steering.</li>
          <li><strong>A link layer</strong> connecting established civic commons to exact dataset editions.</li>
        </ul>
      </div>
      <div>
        <h3>What Kickstand is not</h3>
        <ul>
          <li><strong>Not another data portal.</strong> The data stays with publishers and public archives.</li>
          <li><strong>Not a replacement AI assistant.</strong> It makes whatever agent you already use careful.</li>
          <li><strong>Not a surveillance or telemetry service.</strong> Zero bytes of private project work leave your machine by default.</li>
          <li><strong>Not automating human-only steps.</strong> Certifying records requests, calling clerks, and editorial accountability stay with people.</li>
        </ul>
      </div>
    </div>
  </section>
</main>"""
    (how_dir / "index.html").write_text(
        page_shell(
            title="How Kickstand Works · Why It Exists, Who It’s For & Diagrams",
            description="Why collective intelligence for civic data exists, who it serves, how one session runs privately on your machine, and how open evals power the flywheel.",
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

## Why this exists
Government data is full of quiet traps (suppressed zeros, overlapping survey windows, shifting FIPS codes, sibling files). Publisher guidance exists in 18 of 20 sampled cases, yet download links reach it only 7 times. When non-experts ask AI tools plain-language civic questions, bare frontier accuracy drops from 75% to 50% (civic-suite-v0) — and non-coders miss serious flaws even when warned.

## Three kinds of gap
- **Kind A (Shared knowledge):** where official files live, dataset quirks, join traps, suppression/MOE rules, state records law, release breaks. Closed by Kickstand's offline atomic corpus and links to MuckRock, DLP, IPUMS, NHGIS, RCFP, and Harvard LIL.
- **Kind B (Judgement & checking):** framing comparisons before seeing results, verifying AI output without reading code, resisting sycophancy, privacy review. Closed by the Editor's Receipt and open evals.
- **Kind C (Human-only steps):** certifying/filing FOIA requests, negotiating fees, calling clerks, editorial accountability. The agent prepares a clean handoff and resumes afterward.

## Who it is for
- **Reporters & editors:** check AI analyses in 2 minutes without reading code, with 0 bytes of private reporting leaving the newsroom.
- **Nonprofits, advocates & residents:** ask in plain language, reach the official file, avoid small-area traps, get ready-to-file records requests.
- **Developers & researchers:** test skills, prompts, MCPs, and loaders against open, pinned civic evals.
- **Stewards & publishers:** let local discoveries on a release travel back as small, cited checks.

## Privacy by construction (D5)
Zero bytes of project data leave your machine to Kickstand. Contributions are explicit, per-item, and public-evidence-only.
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
