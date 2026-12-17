"""Crisp, theme-aware editorial SVG diagrams for kickstand.fyi (zero raw colors, kit tokens only)."""

from __future__ import annotations


def diagram_session_flow() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 270" role="img" aria-label="How Kickstand works in one session: your analysis question goes to your AI tool backed by community-verified dataset caveats, which prints a plain show-your-work summary of sources, math, and uncertainty for you to fact-check, with an opt-in loop to share new findings back to the community.">
    <defs>
      <marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="var(--text)"/>
      </marker>
      <marker id="arr-acc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="var(--accent)"/>
      </marker>
    </defs>

    <!-- Local boundary box -->
    <rect x="12" y="16" width="936" height="168" class="v2-svg-box-soft" stroke-dasharray="5 4"/>
    <text x="26" y="36" font-size="11" class="v2-svg-mono-ink">YOUR WORKSPACE · RUNS LOCALLY (NO PROJECT FILES UPLOADED)</text>

    <!-- Step 1: Builder & Question -->
    <rect x="28" y="54" width="182" height="110" class="v2-svg-box"/>
    <text x="42" y="76" font-size="11" class="v2-svg-mono">1 · ANALYSIS TASK</text>
    <text x="42" y="99" font-size="14" font-weight="700" class="v2-svg-text">Reporting or policy ask</text>
    <text x="42" y="120" font-size="12" class="v2-svg-muted">“Compare tract vacancy</text>
    <text x="42" y="137" font-size="12" class="v2-svg-muted">rates or local layoffs.”</text>
    <text x="42" y="155" font-size="11" class="v2-svg-muted">Plain English or table ID.</text>

    <line x1="210" y1="109" x2="254" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 2: Existing AI tool + shared knowledge -->
    <rect x="258" y="54" width="218" height="110" class="v2-svg-box-accent"/>
    <text x="272" y="76" font-size="11" class="v2-svg-mono">2 · YOUR AI + SHARED NOTES</text>
    <text x="272" y="99" font-size="14" font-weight="700" class="v2-svg-text">Claude, Codex, ChatGPT</text>
    <text x="272" y="120" font-size="12" class="v2-svg-muted">Uses community-cited caveats,</text>
    <text x="272" y="137" font-size="12" class="v2-svg-muted">official files, joins &amp; checks.</text>
    <text x="272" y="155" font-size="11" class="v2-svg-mono-ok">No new platform or account.</text>

    <line x1="476" y1="109" x2="520" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 3: Show-your-work summary -->
    <rect x="524" y="54" width="204" height="110" class="v2-svg-box"/>
    <text x="538" y="76" font-size="11" class="v2-svg-mono">3 · SHOW-YOUR-WORK</text>
    <text x="538" y="99" font-size="14" font-weight="700" class="v2-svg-text">Sources, math &amp; gaps</text>
    <text x="538" y="120" font-size="12" class="v2-svg-muted">Exact publisher URL, edition,</text>
    <text x="538" y="137" font-size="12" class="v2-svg-muted">rows, math, margins, exclusions.</text>
    <text x="538" y="155" font-size="11" class="v2-svg-muted">Plain facts — no “Pass” stamps.</text>

    <line x1="728" y1="109" x2="770" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 4: Human decision -->
    <rect x="774" y="54" width="158" height="110" class="v2-svg-box"/>
    <text x="788" y="76" font-size="11" class="v2-svg-mono-ok">4 · YOU FACT-CHECK</text>
    <text x="788" y="99" font-size="14" font-weight="700" class="v2-svg-text">Verify &amp; publish</text>
    <text x="788" y="120" font-size="12" class="v2-svg-muted">Spot wrong tables or</text>
    <text x="788" y="137" font-size="12" class="v2-svg-muted">exclusions before print.</text>
    <text x="788" y="155" font-size="11" class="v2-svg-muted">Call clerk / file FOIA.</text>

    <!-- Community return loop -->
    <path d="M 853 164 L 853 230 L 367 230 L 367 168" class="v2-svg-accent" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arr-acc)"/>
    <rect x="370" y="204" width="480" height="50" class="v2-svg-box"/>
    <text x="386" y="224" font-size="11" class="v2-svg-mono">SHARE BACK WITH THE COMMUNITY · OPT-IN ONLY</text>
    <text x="386" y="242" font-size="12" class="v2-svg-muted">Hit a new dataset quirk? Contribute one cited note so the next team avoids it.</text>
  </svg>
  <figcaption><strong>One team’s catch protects the next team’s AI session.</strong> Kickstand runs locally inside the AI tool you already use, prints a plain show-your-work summary beside every answer, and lets you share one cited public caveat back to the community when you uncover something new.</figcaption>
</figure>"""


def diagram_three_gaps() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 325" role="img" aria-label="Where civic data projects break across seven stages, grouped into three categories: shared dataset knowledge, verification and judgement, and human-only steps.">
    <!-- Stage pipeline header -->
    <text x="16" y="24" font-size="11" class="v2-svg-mono-ink">SEVEN STAGES OF PUBLIC-DATA WORK · FROM QUESTION TO MAINTAINED OUTPUT</text>

    <!-- 7 stage boxes -->
    <g font-size="12" font-weight="700" class="v2-svg-text">
      <rect x="16" y="38" width="122" height="42" class="v2-svg-box"/><text x="77" y="63" text-anchor="middle">1. Frame</text>
      <rect x="150" y="38" width="122" height="42" class="v2-svg-box"/><text x="211" y="63" text-anchor="middle">2. Find</text>
      <rect x="284" y="38" width="122" height="42" class="v2-svg-box"/><text x="345" y="63" text-anchor="middle">3. Get / FOIA</text>
      <rect x="418" y="38" width="122" height="42" class="v2-svg-box"/><text x="479" y="63" text-anchor="middle">4. Interpret</text>
      <rect x="552" y="38" width="122" height="42" class="v2-svg-box"/><text x="613" y="63" text-anchor="middle">5. Check</text>
      <rect x="686" y="38" width="122" height="42" class="v2-svg-box"/><text x="747" y="63" text-anchor="middle">6. Publish</text>
      <rect x="820" y="38" width="124" height="42" class="v2-svg-box"/><text x="882" y="63" text-anchor="middle">7. Maintain</text>
    </g>

    <!-- Three gap bands -->
    <!-- Band 1 -->
    <rect x="16" y="102" width="928" height="62" class="v2-svg-box-soft"/>
    <text x="30" y="124" font-size="11" class="v2-svg-mono">1 · SHARED DATASET KNOWLEDGE</text>
    <text x="30" y="146" font-size="12.5" class="v2-svg-text">Where the official file lives · methodology caveats · join pitfalls (ZIP vs ZCTA) · suppression &amp; MOE rules · release breaks</text>
    <text x="930" y="124" text-anchor="end" font-size="11" class="v2-svg-mono-ok">ADDRESSED BY: COMMUNITY NOTES &amp; LINKS</text>

    <!-- Band 2 -->
    <rect x="16" y="176" width="928" height="62" class="v2-svg-box-accent"/>
    <text x="30" y="198" font-size="11" class="v2-svg-mono">2 · FACT-CHECKING &amp; JUDGEMENT</text>
    <text x="30" y="220" font-size="12.5" class="v2-svg-text">Defining the denominator up front · checking AI output against the source file · surfacing exclusions &amp; uncertainty · privacy review</text>
    <text x="930" y="198" text-anchor="end" font-size="11" class="v2-svg-mono-ok">ADDRESSED BY: SHOW-YOUR-WORK + BENCHMARKS</text>

    <!-- Band 3 -->
    <rect x="16" y="250" width="928" height="62" class="v2-svg-box"/>
    <text x="30" y="272" font-size="11" class="v2-svg-mono-ink">3 · HUMAN-ONLY STEPS</text>
    <text x="30" y="294" font-size="12.5" class="v2-svg-text">Certifying &amp; filing public-records requests · negotiating fees · calling the agency clerk · editorial sign-off on publication</text>
    <text x="930" y="272" text-anchor="end" font-size="11" class="v2-svg-mono-ink">ADDRESSED BY: CLEAN HANDOFF TO PEOPLE</text>
  </svg>
  <figcaption><strong>Why dataset notes alone are not enough.</strong> Across all seven stages of public-data work, failures fall into three categories: shared knowledge a community can pool once, fact-checking steps that require the AI to show its work, and human-only steps that stay with people.</figcaption>
</figure>"""


def diagram_flywheel() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 280" role="img" aria-label="How collective intelligence for civic data compounds: practitioners share cited dataset caveats from real work, which feed open benchmarks and community guides, which developers use to improve AI skills and loaders, maintained by domain stewards.">
    <defs>
      <marker id="arr-f1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="var(--text)"/>
      </marker>
      <marker id="arr-f2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="var(--accent)"/>
      </marker>
    </defs>

    <!-- Top left: Real civic work -->
    <rect x="24" y="24" width="260" height="92" class="v2-svg-box"/>
    <text x="40" y="47" font-size="11" class="v2-svg-mono">1 · PRACTITIONERS SHARE</text>
    <text x="40" y="70" font-size="14" font-weight="700" class="v2-svg-text">Reporters, analysts &amp; builders</text>
    <text x="40" y="92" font-size="12" class="v2-svg-muted">Uncover a dataset caveat, wrong</text>
    <text x="40" y="108" font-size="12" class="v2-svg-muted">join, or release break in real work.</text>

    <!-- Arrow 1 -> 2 -->
    <line x1="284" y1="70" x2="346" y2="70" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-f1)"/>
    <text x="315" y="60" text-anchor="middle" font-size="10" class="v2-svg-muted">1 cited</text>
    <text x="315" y="88" text-anchor="middle" font-size="10" class="v2-svg-muted">public note</text>

    <!-- Top middle: Shared Knowledge + Benchmarks -->
    <rect x="350" y="24" width="260" height="92" class="v2-svg-box-accent"/>
    <text x="366" y="47" font-size="11" class="v2-svg-mono">2 · SHARED KNOWLEDGE &amp; EVALS</text>
    <text x="366" y="70" font-size="14" font-weight="700" class="v2-svg-text">Community Guides + Benchmarks</text>
    <text x="366" y="92" font-size="12" class="v2-svg-muted">Pinned public data, plain-English</text>
    <text x="366" y="108" font-size="12" class="v2-svg-muted">test cases, clean controls, checks.</text>

    <!-- Arrow 2 -> 3 -->
    <line x1="610" y1="70" x2="672" y2="70" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-f1)"/>
    <text x="641" y="60" text-anchor="middle" font-size="10" class="v2-svg-muted">measured</text>
    <text x="641" y="88" text-anchor="middle" font-size="10" class="v2-svg-muted">scorecards</text>

    <!-- Top right: Outside contributors -->
    <rect x="676" y="24" width="260" height="92" class="v2-svg-box"/>
    <text x="692" y="47" font-size="11" class="v2-svg-mono">3 · BETTER AI TOOLS</text>
    <text x="692" y="70" font-size="14" font-weight="700" class="v2-svg-text">Developers &amp; newsroom teams</text>
    <text x="692" y="92" font-size="12" class="v2-svg-muted">Contribute skills, prompts, MCPs,</text>
    <text x="692" y="108" font-size="12" class="v2-svg-muted">and loaders that raise the score.</text>

    <!-- Bottom bar: Stewards + Existing Commons -->
    <rect x="165" y="170" width="630" height="84" class="v2-svg-box-soft"/>
    <text x="181" y="193" font-size="11" class="v2-svg-mono-ok">4 · DOMAIN STEWARDS &amp; EXISTING CIVIC COMMONS</text>
    <text x="181" y="216" font-size="13" font-weight="700" class="v2-svg-text">Dataset stewards + outbound links to MuckRock, DLP, IPUMS, NHGIS, RCFP, Harvard LIL</text>
    <text x="181" y="238" font-size="12" class="v2-svg-muted">Re-check when agencies ship new releases; validate with working editors; keep Git files open.</text>

    <!-- Return arrows -->
    <path d="M 860 116 L 860 212 L 799 212" class="v2-svg-accent" stroke-width="1.5" marker-end="url(#arr-f2)"/>
    <path d="M 165 212 L 100 212 L 100 120" class="v2-svg-accent" stroke-width="1.5" marker-end="url(#arr-f2)"/>
    <line x1="480" y1="170" x2="480" y2="120" class="v2-svg-rule" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-f1)"/>
  </svg>
  <figcaption><strong>Collective intelligence, compounded in public Git.</strong> Every shared caveat becomes a guide and a test case. Kickstand links out to established civic-data organizations rather than rebuilding them, while stewards keep notes fresh across agency releases.</figcaption>
</figure>"""
