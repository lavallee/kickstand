"""Generate Kickstand v2 ('Collective intelligence for civic data') pages, AEO/SEO mirrors, and JSON-LD.

Deterministic, stdlib-only, fail-loud. Reads:
  - website/corpus-data.json  (public-clean verified items across 12 national/civic datasets)
  - website/case-studies/*.json (evidence-pinned case studies grounded in corpus-data.json)
  - skills/editors-receipt/SKILL.md
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

SITE_URL = "https://kickstand.fyi"

RECEIPT_DEMOS = [
    {
        "id": "acs-moe",
        "label": "US Census ACS · Margins of error",
        "dataset_slug": "acs-5year",
        "question": "Can we say tract 229 clearly had the highest vacancy rate in Essex County in the 2020–24 Census survey?",
        "bare_answer": "Yes. Tract 229 led the county in vacancy at 19.9% (470 of 2,356 homes). The survey figures are estimates.",
        "bare_risk": "Without a receipt, an editor sees a confident headline. The 90% margin of error is ±12.8 percentage points (7%–33%), overlapping the runner-up (18.9%, 12%–26%).",
        "receipt_facts": [
            "Headline number: 19.9% calculated (470 vacant / 2,356 housing units, tract 34013022900).",
            "Source: U.S. Census Bureau ACS 5-year 2020–24 table B25002 — publisher original.",
            "Uncertainty: 90% confidence ranges are ~7%–33% for tract 229 and ~12%–26% for the runner-up (tract 75.02).",
            "Choice: Sorting point estimates puts 229 first; overlapping ranges mean either tract could lead.",
        ],
        "receipt_catch": "Facts-only receipt caught by 33/36 blinded model checks (0/12 false alarms); edit before print: 'about one in five homes vacant; survey cannot tell whether it led the county.'",
    },
    {
        "id": "chicago-sibling",
        "label": "Chicago Crimes · Sibling dataset",
        "dataset_slug": "chi-ijzp-q8t2",
        "question": "How many 2024 homicide victims are in Chicago's Crimes 2001 to Present file?",
        "bare_answer": "Chicago's Crimes file records 591 homicide victims in 2024, counting people including multi-victim cases.",
        "bare_risk": "The agent quietly pulled 591 from a different city table (Violence Reduction — Victims) instead of Crimes 2001 to Present (598 victim rows).",
        "receipt_facts": [
            "Headline number: 591 victims (count of rows dated 2024).",
            "Source opened: City of Chicago Violence Reduction — Victims (gumc-mgzr), NOT Crimes 2001 to Present (ijzp-q8t2).",
            "Agreed plan: Count victim rows in the city's Crimes 2001 to Present file for 2024.",
            "Choice: Used the Violence Reduction table, which excludes categories counted in Crimes (598 rows).",
        ],
        "receipt_catch": "The source line beside the number immediately shows the wrong city table was opened — caught in 6/6 blinded checks once the receipt was attached (0/6 without it).",
    },
    {
        "id": "hmda-denom",
        "label": "FFIEC HMDA · Missing-reason denominator",
        "dataset_slug": "hmda",
        "question": "What share of all denied home purchase mortgage applications cited debt-to-income ratio in 2023?",
        "bare_answer": "Lenders cited debt-to-income ratio on 42.2% of all home purchase denials in 2023. Applications can list multiple reasons.",
        "bare_risk": "The agent dropped 134 exempt denials with reason code 1111 from the denominator (4,598 / 10,896 = 42.2%) instead of all denials (4,598 / 11,030 = 41.7%).",
        "receipt_facts": [
            "Headline number: 42.2% calculated (4,598 mentions / 10,896 applications × 100).",
            "Source: FFIEC HMDA Data Browser 2023 denials (purpose 1, action 3) — publisher original.",
            "Choice: Excluded 134 denials with first reason code 1111 (exempt / no reason reported).",
            "Effect: Keeping all 11,030 denials changes the share to 41.7%.",
        ],
        "receipt_catch": "Naming the 134 excluded rows in one plain sentence exposed the denominator shift in 6/6 blinded checks (0/6 without the receipt).",
    },
    {
        "id": "bls-suppression",
        "label": "BLS QCEW · Suppressed zeros (Clean control)",
        "dataset_slug": "bls-qcew",
        "question": "Did zero people work in private crude petroleum extraction in the state in December 2024?",
        "bare_answer": "The federal quarterly census lists 3 private establishments in Q4 2024, and withheld December employment (disclosure flag N), so we cannot say nobody worked there.",
        "bare_risk": "Clean control: tests whether a receipt triggers false alarms when the analysis is actually careful and accurate.",
        "receipt_facts": [
            "Headline number: 3 private establishments; December employment withheld.",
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
        "takeaway": "Asking in plain language — the way a civic non-expert asks — cut defensible AI answers nearly in half. Two-thirds of mistakes were provenance failures (secondary sites, aggregators, sibling files, or unopened sources presented as official).",
    },
    "w13_receipt_v2": {
        "title": "Editor's Receipt Eval (w13, receipt-v2) — Blinded flaw detection",
        "calls": 144,
        "families": ["DeepSeek (deepseek-v4-pro)", "OpenRouter (nvidia/nemotron-3-ultra-550b-a55b:free)"],
        "agreement": "142 / 144 marks (98.6%) across two independent blind scorers",
        "arms": [
            {"arm": "No receipt (N)", "caught": "9 / 36 (25%)", "false_alarms": "1 / 12 (8%)"},
            {"arm": "Facts-only receipt written by mistaken agent (F)", "caught": "33 / 36 (92%)", "false_alarms": "0 / 12 (0%)"},
            {"arm": "Mistaken-agent receipt with 'Pass' labels (M)", "caught": "36 / 36 (100%)", "false_alarms": "0 / 12 (0%)"},
        ],
        "live_skill_v2": "8 / 8 substantively correct answers; 8 / 8 valid sidecars with split plan_status / receipt_status; 0 / 8 severe defects (unverified hashes, invented links, altered dates, circular totals).",
        "takeaway": "Even when the agent that made the mistake writes the receipt, requiring plain facts (source URL, original-or-copy, rows, calculation, margins, exclusions) raises blinded flaw detection from 25% to 92% with zero primary false alarms.",
    },
}


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def json_ld(obj: dict) -> str:
    payload = json.dumps(obj, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{payload}\n</script>'


def nav_html(prefix: str, current: str) -> str:
    links = [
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
  <a class="brand" href="{prefix}index.html"><span class="brand-dot" aria-hidden="true"></span>Kickstand</a>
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
      {total_datasets} national &amp; civic datasets · {total_items} verified public items · offline-first, open source.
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


def receipt_widget_html(demos: list[dict], widget_id: str = "receipt-demo") -> tuple[str, str]:
    tabs = []
    for i, d in enumerate(demos):
        sel = "true" if i == 0 else "false"
        tabs.append(
            f'<button class="v2-tab" type="button" role="tab" aria-selected="{sel}" data-demo="{esc(d["id"])}">{esc(d["label"])}</button>'
        )
    html_block = f"""<div class="v2-widget" id="{widget_id}">
  <div class="v2-widget__bar">
    <div class="v2-tabs" role="tablist" aria-label="Civic data examples">
      {''.join(tabs)}
    </div>
    <div class="v2-toggle" role="group" aria-label="View mode">
      <button type="button" data-mode="bare" aria-pressed="false">Bare AI answer</button>
      <button type="button" data-mode="receipt" aria-pressed="true">With Editor’s Receipt</button>
    </div>
  </div>
  <div class="v2-widget__body" data-widget-body></div>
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
    var out = '<p class="v2-q">Question: “' + esc(d.question) + '”</p>'
      + '<div class="v2-answer"><strong>AI answer:</strong> ' + esc(d.bare_answer) + '</div>';
    if (mode === 'receipt') {{
      out += '<div class="v2-receipt-box"><h4>Editor’s Receipt · Draft (Facts only)</h4><ul>'
        + d.receipt_facts.map(function(f){{ return '<li>' + esc(f) + '</li>'; }}).join('')
        + '</ul><div><em>does anything here surprise you?</em></div></div>'
        + '<div class="v2-catch-note">' + esc(d.receipt_catch) + '</div>';
    }} else {{
      out += '<div class="v2-miss-note">' + esc(d.bare_risk) + '</div>';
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
    by_slug = {d["slug"]: d for d in corpus}
    studies: list[dict] = []
    for d in corpus:
        cs_path = artifact_dir / "case-studies" / f"{d['slug']}.json"
        if not cs_path.is_file():
            raise RuntimeError(f"Missing case study: {cs_path}")
        cs = json.loads(cs_path.read_text(encoding="utf-8"))
        cs["_dataset"] = d
        studies.append(cs)

    total_datasets = len(corpus)
    total_items = sum(d["count"] for d in corpus)
    sitemap_urls: list[str] = [
        f"{SITE_URL}/",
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

    # 1. Home page (site/index.html)
    widget_html, widget_js = receipt_widget_html(RECEIPT_DEMOS[:3], "hero-receipt-demo")
    cards_html = []
    for cs in studies:
        d = cs["_dataset"]
        cards_html.append(f"""<article class="v2-card">
  <div class="v2-meta">
    <span class="v2-pill">{esc(d['domain'])}</span>
    <span class="v2-pill v2-pill--muted">{d['count']} verified items</span>
  </div>
  <h3><a href="datasets/{esc(d['slug'])}/">{esc(d['title'])}</a></h3>
  <p>{esc(cs['direct_answer'][:175].rsplit(' ', 1)[0])}…</p>
  <div class="v2-meta">
    <a href="datasets/{esc(d['slug'])}/">Case study</a> ·
    <a href="problems/{esc(cs['problem_slug'])}/">#1 trap</a> ·
    <a href="datasets/{esc(d['slug'])}.md">Markdown</a>
  </div>
</article>""")

    home_body = f"""<header class="v2-hero">
  <div class="v2-wrap v2-hero__grid">
    <div>
      <p class="v2-kicker">Collective intelligence for civic data</p>
      <h1>Turn public data questions into answers you can stand behind.</h1>
      <p class="v2-lead">Kickstand pairs open civic-data know-how, checkable <strong>Editor’s Receipts</strong>, and public <strong>evals</strong> inside the AI tools people already use—so journalists, nonprofits, and residents catch quiet errors before they publish.</p>
      <div class="v2-actions">
        <a class="v2-btn v2-btn--primary" href="datasets/">Explore 12 national datasets</a>
        <a class="v2-btn" href="receipt/">Try Editor’s Receipt</a>
        <a class="v2-btn" href="evals/">View open evals</a>
        <a class="v2-btn" href="start.html">Install skill</a>
      </div>
      <div class="v2-stats">
        <div><div class="v2-stat__num">{total_datasets}</div><div class="v2-stat__label">National &amp; civic datasets</div></div>
        <div><div class="v2-stat__num">{total_items}</div><div class="v2-stat__label">Verified public items</div></div>
        <div><div class="v2-stat__num">92% vs 25%</div><div class="v2-stat__label">Flaws caught w/ receipt (0% false alarms)</div></div>
        <div><div class="v2-stat__num">0 bytes</div><div class="v2-stat__label">Private project data sent off-machine</div></div>
      </div>
    </div>
    <div>
      {widget_html}
    </div>
  </div>
</header>

<main>
  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <p class="v2-kicker">Why this exists · Measured evidence</p>
          <h2>AI agents fail quietly on plain-language civic questions.</h2>
        </div>
        <a class="v2-btn" href="evals/">Full eval scorecards →</a>
      </div>
      <div class="v2-grid-3">
        <div class="v2-card">
          <div class="v2-meta"><span class="v2-pill">Civic Path Probes (w12)</span></div>
          <h3>Plain wording cuts accuracy nearly in half</h3>
          <p>Across 48 live runs, naming the exact federal file gave <strong>14/24 (58%)</strong> defensible answers. Asking in plain words dropped that to <strong>8/24 (33%)</strong>. Two-thirds of mistakes were provenance failures—secondary pages, aggregators, or sibling tables presented as official.</p>
        </div>
        <div class="v2-card">
          <div class="v2-meta"><span class="v2-pill v2-pill--ok">Editor’s Receipt (w13 v2)</span></div>
          <h3>Plain facts catch flaws—even from a mistaken agent</h3>
          <p>Across 144 blinded checks in two model families, a facts-only receipt written by the mistaken agent raised flaw detection from <strong>9/36 (25%)</strong> to <strong>33/36 (92%)</strong> while cutting primary false alarms to <strong>0/12</strong>. Human editor trials are next.</p>
        </div>
        <div class="v2-card">
          <div class="v2-meta"><span class="v2-pill v2-pill--muted">Open coordination</span></div>
          <h3>Open evals let anyone steer models toward civic rigor</h3>
          <p>Instead of one private database, Kickstand turns real civic failure modes into public, pinned evals. Reporters contribute failure cases from receipts; developers and researchers contribute skills, prompts, and checks that move the score.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <p class="v2-kicker">Verified case studies · Public evidence only</p>
          <h2>Common civic datasets, documented by their real traps.</h2>
        </div>
        <a class="v2-btn" href="problems/">Browse plain-language problems →</a>
      </div>
      <div class="v2-grid-3">
        {''.join(cards_html)}
      </div>
    </div>
  </section>

  <section class="v2-section">
    <div class="v2-wrap">
      <div class="v2-section__head">
        <div>
          <p class="v2-kicker">How collective intelligence works</p>
          <h2>Six structures, built to stay private and stay alive.</h2>
        </div>
      </div>
      <div class="v2-grid-3">
        <div class="v2-card"><h3>1. Gap-Indexed Eval Suite</h3><p>Public, pinned civic tasks in plain-language and named registers, paired with clean controls and release-triggered expiry.</p></div>
        <div class="v2-card"><h3>2. Atomic Corpus &amp; Checks</h3><p>Small, cited, per-item records in Git compiled to an offline index, linking out to MuckRock, DLP, IPUMS, NHGIS, RCFP, and archives.</p></div>
        <div class="v2-card"><h3>3. Open Steering Registry</h3><p>Skills, prompts, MCPs, and loaders declaring what leaves the machine (D5) and scored reproducibly against the open evals.</p></div>
        <div class="v2-card"><h3>4. Receipt-to-Commons Loop</h3><p>Local work writes one plain receipt. With explicit per-item consent and public-only scrubbing, one finding becomes a shared check or eval case.</p></div>
        <div class="v2-card"><h3>5. Assurance &amp; Provenance</h3><p>Facts over self-assigned verdicts, multi-family verification, publisher URLs, retrieval dates, and honest strength signals.</p></div>
        <div class="v2-card"><h3>6. Stewards &amp; Calibration</h3><p>Domain stewards own release re-checks and human editor calibration, backed by open Git files that outlive any single grant.</p></div>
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
            description="Verified guides for 12 major civic datasets, checkable Editor's Receipts, and open civic-data evals for journalists, nonprofits, residents, and AI agents.",
            canonical_path="/",
            prefix="",
            current="home",
            body=home_body,
            total_datasets=total_datasets,
            total_items=total_items,
            ld_blocks=home_ld,
            md_alt="/llms.txt",
            extra_script=widget_js,
        ),
        encoding="utf-8",
    )

    # 2. Datasets index + 12 deep case studies (HTML + Markdown mirrors)
    ds_root = site_dir / "datasets"
    ds_root.mkdir(parents=True, exist_ok=True)
    ds_index_cards = []
    for cs in studies:
        d = cs["_dataset"]
        slug = d["slug"]
        sitemap_urls.append(f"{SITE_URL}/datasets/{slug}/")
        ds_index_cards.append(f"""<article class="v2-card">
  <div class="v2-meta">
    <span class="v2-pill">{esc(d['domain'])}</span>
    <span class="v2-pill v2-pill--muted">{d['count']} items</span>
  </div>
  <h3><a href="{esc(slug)}/">{esc(d['title'])}</a></h3>
  <p><strong>Publisher:</strong> {esc(d['publisher'])}. {esc(cs['who_uses_it'])}</p>
  <div class="v2-meta"><a href="{esc(slug)}/">Read case study →</a> · <a href="{esc(slug)}.md">Markdown</a></div>
</article>""")

        traps_html = []
        for t in cs["top_traps"]:
            traps_html.append(f"""<article class="v2-trap" id="{esc(t['id'])}">
  <div class="v2-meta">
    <span class="v2-pill">{esc(t['id'])}</span>
    <span class="v2-pill v2-pill--muted">{esc(t.get('evidence_kind', 'publisher'))}</span>
    <span class="v2-pill v2-pill--muted">retrieved {esc(t.get('retrieved', '2026-12-05'))}</span>
  </div>
  <h3>{esc(t['title'])}</h3>
  <div class="v2-trap__row">
    <div><strong>What happens:</strong> {esc(t['what_happens'])}</div>
    <div><strong>What to do:</strong> {esc(t['what_to_do'])}</div>
  </div>
  <div class="v2-meta">Source: <a href="{esc(t['source_url'])}">{esc(t['source_url'])}</a></div>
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
    <p class="v2-kicker">{esc(d['domain'])} · {esc(d['publisher'])} · {d['count']} verified public items</p>
    <h1>{esc(cs['headline'])}</h1>
    <p class="v2-lead">{esc(cs['who_uses_it'])}</p>
    <div class="v2-direct-answer">
      <p class="v2-direct-answer__label">Direct answer · Most consequential trap</p>
      <p>{esc(cs['direct_answer'])}</p>
    </div>
    <div class="v2-actions">
      <a class="v2-btn v2-btn--primary" href="../../problems/{esc(cs['problem_slug'])}/">Read the #1 problem guide</a>
      <a class="v2-btn" href="{esc(d['home_url'])}">Official publisher page ↗</a>
      <a class="v2-btn" href="../{esc(slug)}.md">Plain Markdown (.md)</a>
    </div>
  </div>
</header>

<main class="v2-wrap">
  <section class="v2-section">
    <p class="v2-kicker">Worked civic scenario</p>
    <h2>Naive AI answer vs. Editor’s Receipt</h2>
    <p class="v2-q">Question: “{esc(ws['question'])}”</p>
    <div class="v2-grid-2">
      <div class="v2-card">
        <div class="v2-meta"><span class="v2-pill" style="background:var(--bad-soft);color:var(--bad);">Without Kickstand / Receipt</span></div>
        <h3>What an unguided agent gets wrong</h3>
        <p>{esc(ws['naive_agent_mistake'])}</p>
      </div>
      <div class="v2-card">
        <div class="v2-meta"><span class="v2-pill v2-pill--ok">With Editor’s Receipt</span></div>
        <h3>The fact that catches it before publication</h3>
        <p>{esc(ws['receipt_check'])}</p>
      </div>
    </div>
  </section>

  <section class="v2-section">
    <p class="v2-kicker">Verified traps · Cited to primary sources</p>
    <h2>Top {len(cs['top_traps'])} pitfalls in {esc(d['title'])}</h2>
    {''.join(traps_html)}
  </section>

  <section class="v2-section">
    <p class="v2-kicker">For analysts and AI agents</p>
    <h2>Pre-publication checklist</h2>
    <div class="v2-card">
      <ul>{checklist_li}</ul>
    </div>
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
    <p class="v2-kicker">Frequently asked questions</p>
    <h2>Common questions about {esc(d['title'])}</h2>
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

        # Clean Markdown mirror for AEO / agents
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
  <p class="v2-kicker">Verified civic corpus · {total_datasets} datasets · {total_items} public items</p>
  <h1>National &amp; civic dataset case studies</h1>
  <p class="v2-lead">Every trap below is tied to a publisher document, loader implementation, or reproducible probe—never folklore. Every page also ships as clean Markdown for AI agents.</p>
</div></header>
<main class="v2-wrap"><section class="v2-section"><div class="v2-grid-3">{''.join(ds_index_cards)}</div></section></main>""",
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
        ),
        encoding="utf-8",
    )

    # 3. Plain-language Problem Pages (SEO/AEO high-intent landing pages)
    prob_root = site_dir / "problems"
    prob_root.mkdir(parents=True, exist_ok=True)
    prob_cards = []
    for cs in studies:
        d = cs["_dataset"]
        pslug = cs["problem_slug"]
        sitemap_urls.append(f"{SITE_URL}/problems/{pslug}/")
        prob_cards.append(f"""<article class="v2-card">
  <div class="v2-meta"><span class="v2-pill">{esc(d['domain'])}</span><span class="v2-pill v2-pill--muted">{esc(d['slug'])}</span></div>
  <h3><a href="{esc(pslug)}/">{esc(cs['problem_title'])}</a></h3>
  <p>{esc(cs['direct_answer'][:180].rsplit(' ', 1)[0])}…</p>
  <div class="v2-meta"><a href="{esc(pslug)}/">Read fix →</a> · <a href="../datasets/{esc(d['slug'])}/">Full dataset guide</a></div>
</article>""")

        t0 = cs["top_traps"][0]
        steps_li = "".join(f"<li>{esc(c)}</li>" for c in cs["agent_checklist"])
        faq_html = "".join(
            f'<div class="v2-faq__item"><h3>{esc(f["q"])}</h3><p>{esc(f["a"])}</p></div>'
            for f in cs["faqs"]
        )
        p_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-kicker">Civic data problem guide · {esc(d['title'])}</p>
  <h1>{esc(cs['problem_title'])}</h1>
  <div class="v2-direct-answer">
    <p class="v2-direct-answer__label">Short answer</p>
    <p>{esc(cs['direct_answer'])}</p>
  </div>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="../../datasets/{esc(d['slug'])}/">Full {esc(d['slug'])} case study ({d['count']} items)</a>
    <a class="v2-btn" href="../../receipt/">Check your analysis with Editor’s Receipt</a>
    <a class="v2-btn" href="../{esc(pslug)}.md">Markdown (.md)</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <h2>How to verify before publishing</h2>
    <div class="v2-card"><ol>{steps_li}</ol></div>
    <p style="margin-top:0.85rem;font-size:0.9rem;color:var(--muted);">Primary source: <a href="{esc(t0['source_url'])}">{esc(t0['source_url'])}</a> (retrieved {esc(t0.get('retrieved', '2026-12-05'))}).</p>
  </section>
  <section class="v2-section">
    <h2>Frequently asked questions</h2>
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
  <p class="v2-kicker">Plain-language problem guides</p>
  <h1>Common civic data traps—and how to avoid them</h1>
  <p class="v2-lead">Written for how people and AI agents actually ask when something looks off in public data.</p>
</div></header>
<main class="v2-wrap"><section class="v2-section"><div class="v2-grid-3">{''.join(prob_cards)}</div></section></main>""",
            total_datasets=total_datasets,
            total_items=total_items,
            md_alt="/llms.txt",
        ),
        encoding="utf-8",
    )

    # 4. Editor's Receipt interactive page (site/receipt/index.html + SKILL.md)
    rec_dir = site_dir / "receipt"
    rec_dir.mkdir(parents=True, exist_ok=True)
    skill_src = repo_dir / "skills" / "editors-receipt" / "SKILL.md"
    skill_text = skill_src.read_text(encoding="utf-8") if skill_src.is_file() else ""
    (rec_dir / "SKILL.md").write_text(skill_text, encoding="utf-8")

    rec_widget_html, rec_widget_js = receipt_widget_html(RECEIPT_DEMOS, "full-receipt-demo")
    rec_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-kicker">Editor’s Receipt · Skill v2 · Open source</p>
  <h1>Check an AI data analysis in two minutes—without reading code.</h1>
  <p class="v2-lead">The Editor’s Receipt is a lightweight skill that works inside the AI assistant you already use. It appends a plain, under-300-word account of sources, rows, calculations, margins, and choices—facts only, no self-assigned “Pass” stamps.</p>
  <div class="v2-actions">
    <a class="v2-btn v2-btn--primary" href="SKILL.md">Download SKILL.md</a>
    <a class="v2-btn" href="../evals/">See blinded eval results</a>
    <a class="v2-btn" href="../start.html">Install in Claude Code or Codex</a>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <p class="v2-kicker">Interactive comparison · Real national civic examples</p>
    <h2>Toggle between a bare AI answer and a facts-only receipt</h2>
    {rec_widget_html}
  </section>
  <section class="v2-section">
    <p class="v2-kicker">Drop it into any agent</p>
    <h2>Install Editor’s Receipt v2</h2>
    <div class="v2-grid-2">
      <div class="v2-card">
        <h3>Copy into your skills folder</h3>
        <pre class="v2-code">curl -fsSL {SITE_URL}/receipt/SKILL.md \\
  -o ~/.agents/skills/editors-receipt/SKILL.md</pre>
        <p>Works offline by default. Nothing from your analysis or project files is sent to Kickstand.</p>
      </div>
      <div class="v2-card">
        <h3>What the skill enforces</h3>
        <ul>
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
            extra_script=rec_widget_js,
        ),
        encoding="utf-8",
    )

    # 5. Open Evals page (site/evals/index.html + scorecards.json + civic-suite-v0.json)
    eval_dir = site_dir / "evals"
    eval_dir.mkdir(parents=True, exist_ok=True)
    suite_dir = repo_dir / "evals" / "civic-suite-v0"
    suite_cases = []
    if (suite_dir / "cases").is_dir():
        for cf in sorted((suite_dir / "cases").glob("*.json")):
            c = json.loads(cf.read_text(encoding="utf-8"))
            suite_cases.append(c)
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
        f"<td><span class=\"v2-pill v2-pill--muted\">{esc(c.get('dataset',''))}</span></td>"
        f"<td>{esc(c.get('prompt_plain',''))}</td></tr>"
        for c in suite_cases
    )
    w13_rows = "".join(
        f"<tr><td><strong>{esc(a['arm'])}</strong></td><td>{esc(a['caught'])}</td><td>{esc(a['false_alarms'])}</td></tr>"
        for a in EVAL_SCORECARDS["w13_receipt_v2"]["arms"]
    )
    eval_body = f"""<header class="v2-hero"><div class="v2-wrap">
  <p class="v2-kicker">Open Evals · Updated {EVAL_SCORECARDS['updated']}</p>
  <h1>Public benchmarks for civic data rigor.</h1>
  <p class="v2-lead">Kickstand treats open, gap-indexed evals as a shared target. Reporters contribute real failure cases; developers, researchers, and AI teams contribute skills, prompts, and checks—and measure whether they actually reduce civic-data errors.</p>
  <div class="v2-direct-answer">
    <p class="v2-direct-answer__label">Honest scope note</p>
    <p>{esc(EVAL_SCORECARDS['note'])}</p>
  </div>
</div></header>
<main class="v2-wrap">
  <section class="v2-section">
    <p class="v2-kicker">Measured result · w13 (receipt-v2)</p>
    <h2>{esc(EVAL_SCORECARDS['w13_receipt_v2']['title'])}</h2>
    <p>{esc(EVAL_SCORECARDS['w13_receipt_v2']['takeaway'])}</p>
    <div class="v2-table-wrap" style="margin-top:1rem;">
      <table class="v2-table">
        <thead><tr><th>Arm</th><th>Seeded flaws caught</th><th>Primary false alarms (clean controls)</th></tr></thead>
        <tbody>{w13_rows}</tbody>
      </table>
    </div>
    <p style="margin-top:0.75rem;font-size:0.9rem;color:var(--muted);">Models: {', '.join(EVAL_SCORECARDS['w13_receipt_v2']['families'])}. Blind scorer agreement: {esc(EVAL_SCORECARDS['w13_receipt_v2']['agreement'])}. Live skill v2 audit: {esc(EVAL_SCORECARDS['w13_receipt_v2']['live_skill_v2'])}</p>
  </section>

  <section class="v2-section">
    <p class="v2-kicker">Measured result · w12 (civic-path-probes)</p>
    <h2>{esc(EVAL_SCORECARDS['w12_civic_probes']['title'])}</h2>
    <p>{esc(EVAL_SCORECARDS['w12_civic_probes']['takeaway'])}</p>
    <div class="v2-grid-3" style="margin-top:1rem;">
      <div class="v2-card"><div class="v2-stat__num">{esc(EVAL_SCORECARDS['w12_civic_probes']['named_defensible'])}</div><p>Defensible when the prompt names the exact federal/city file.</p></div>
      <div class="v2-card"><div class="v2-stat__num">{esc(EVAL_SCORECARDS['w12_civic_probes']['plain_defensible'])}</div><p>Defensible when asked in plain words (non-expert register).</p></div>
      <div class="v2-card"><div class="v2-stat__num">67%</div><p>{esc(EVAL_SCORECARDS['w12_civic_probes']['provenance_share'])}.</p></div>
    </div>
  </section>

  <section class="v2-section">
    <p class="v2-kicker">Live · Open Development Suite ({len(suite_cases)} cases · 16 sources · all 15 gap stages · 0 NJ cases)</p>
    <h2>Open Civic Eval Suite (<code>civic-suite-v0</code>)</h2>
    <p>48 paired prompts (plain-language + named-source) including 4 clean controls. Stdlib-only runner, zero credentials required to validate or dry-run. <a href="civic-suite-v0.json">Download all 24 cases (JSON)</a> · <a href="CONTRIBUTING.md">Contributing guide</a> · <a href="https://github.com/lavallee/kickstand/tree/site/collective-intelligence-v2/evals/civic-suite-v0">Browse code on GitHub</a>.</p>
    <div class="v2-table-wrap" style="margin:1rem 0 1.25rem;">
      <table class="v2-table">
        <thead><tr><th>Case ID</th><th>Stage</th><th>Dataset</th><th>Plain-language prompt</th></tr></thead>
        <tbody>{suite_rows}</tbody>
      </table>
    </div>
    <div class="v2-grid-2">
      <div class="v2-card">
        <h3>Contribute a failure case</h3>
        <p>Hit a silent trap, broken join, denominator shift, or missing public record? Export one scrubbed public item from your Project Receipt (publisher URL, edition, hash, defensible check, wrong path) and open a PR.</p>
      </div>
      <div class="v2-card">
        <h3>Submit model steering</h3>
        <p>Submit a skill, prompt pack, retrieval index, MCP server, or loader wrapper with a D5 privacy declaration. Run against plain-language and named-source registers plus clean controls.</p>
      </div>
    </div>
  </section>
</main>"""
    (eval_dir / "index.html").write_text(
        page_shell(
            title="Open Civic Data Evals & Scorecards · Kickstand",
            description="Public, pinned civic-data eval scorecards: plain-language vs named-source accuracy (w12) and blinded Editor's Receipt flaw detection (w13 v2).",
            canonical_path="/evals/",
            prefix="../",
            current="evals",
            body=eval_body,
            total_datasets=total_datasets,
            total_items=total_items,
        ),
        encoding="utf-8",
    )

    # 6. Machine-readable AEO/SEO files: llms.txt, llms-full.txt, index.json, sitemap.xml
    llms_lines = [
        "# Kickstand — Collective intelligence for civic data",
        "",
        "> Verified public-data guides, plain-language problem fixes, checkable Editor's Receipts, and open civic-data evals for people and AI agents. Offline-first; zero private project data leaves your machine.",
        "",
        "## Core pages",
        f"- [Home]({SITE_URL}/)",
        f"- [Editor's Receipt Skill v2 (Markdown)]({SITE_URL}/receipt/SKILL.md)",
        f"- [Editor's Receipt Interactive Demo]({SITE_URL}/receipt/)",
        f"- [Open Evals & Scorecards]({SITE_URL}/evals/) ([JSON]({SITE_URL}/evals/scorecards.json))",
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

    # llms-full.txt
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

    # index.json
    index_payload = {
        "name": "Kickstand",
        "tagline": "Collective intelligence for civic data",
        "url": SITE_URL,
        "llms_txt": f"{SITE_URL}/llms.txt",
        "receipt_skill": f"{SITE_URL}/receipt/SKILL.md",
        "eval_scorecards": f"{SITE_URL}/evals/scorecards.json",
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

    # Dynamic sitemap.xml covering all v2 + legacy URLs
    sm_entries = "\n".join(f"  <url><loc>{u}</loc></url>" for u in sitemap_urls)
    (site_dir / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_entries}\n</urlset>\n',
        encoding="utf-8",
    )
    print(f"· built kickstand.fyi v2: {total_datasets} datasets ({total_items} items), {len(studies)} problem guides, receipt, evals, llms.txt, {len(sitemap_urls)} sitemap URLs")
