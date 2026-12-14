"""Crisp, theme-aware editorial SVG diagrams for kickstand.fyi (zero raw colors, kit tokens only)."""

from __future__ import annotations


def diagram_session_flow() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 270" role="img" aria-label="How Kickstand works in one session: your question goes to your own AI agent backed by Kickstand's offline corpus, which produces a one-page Editor's Receipt for you to check before publishing, with an optional public-only return loop.">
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
    <text x="26" y="36" font-size="11" class="v2-svg-mono-ink">YOUR MACHINE · PRIVATE BY DEFAULT (0 BYTES SENT TO KICKSTAND)</text>

    <!-- Step 1: Person & Question -->
    <rect x="28" y="54" width="182" height="110" class="v2-svg-box"/>
    <text x="42" y="76" font-size="11" class="v2-svg-mono">1 · YOUR QUESTION</text>
    <text x="42" y="99" font-size="14" font-weight="700" class="v2-svg-text">Plain-language ask</text>
    <text x="42" y="120" font-size="12" class="v2-svg-muted">“Did local evictions or</text>
    <text x="42" y="137" font-size="12" class="v2-svg-muted">vacancies rise here?”</text>
    <text x="42" y="155" font-size="11" class="v2-svg-muted">No dataset ID required.</text>

    <line x1="210" y1="109" x2="254" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 2: Existing AI agent + Kickstand offline -->
    <rect x="258" y="54" width="218" height="110" class="v2-svg-box-accent"/>
    <text x="272" y="76" font-size="11" class="v2-svg-mono">2 · YOUR AI AGENT + KICKSTAND</text>
    <text x="272" y="99" font-size="14" font-weight="700" class="v2-svg-text">Claude, Codex, any agent</text>
    <text x="272" y="120" font-size="12" class="v2-svg-muted">Reads offline corpus of traps,</text>
    <text x="272" y="137" font-size="12" class="v2-svg-muted">editions, joins &amp; checks.</text>
    <text x="272" y="155" font-size="11" class="v2-svg-mono-ok">No new app or account.</text>

    <line x1="476" y1="109" x2="520" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 3: Editor's Receipt -->
    <rect x="524" y="54" width="204" height="110" class="v2-svg-box"/>
    <text x="538" y="76" font-size="11" class="v2-svg-mono">3 · EDITOR’S RECEIPT</text>
    <text x="538" y="99" font-size="14" font-weight="700" class="v2-svg-text">Checkable 1-page slip</text>
    <text x="538" y="120" font-size="12" class="v2-svg-muted">Exact publisher URL, edition,</text>
    <text x="538" y="137" font-size="12" class="v2-svg-muted">rows, math, margins, gaps.</text>
    <text x="538" y="155" font-size="11" class="v2-svg-muted">Facts only — no “Pass” stamps.</text>

    <line x1="728" y1="109" x2="770" y2="109" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-ink)"/>

    <!-- Step 4: Human decision -->
    <rect x="774" y="54" width="158" height="110" class="v2-svg-box"/>
    <text x="788" y="76" font-size="11" class="v2-svg-mono-ok">4 · YOU DECIDE</text>
    <text x="788" y="99" font-size="14" font-weight="700" class="v2-svg-text">Check &amp; publish</text>
    <text x="788" y="120" font-size="12" class="v2-svg-muted">Catch errors in 2 min</text>
    <text x="788" y="137" font-size="12" class="v2-svg-muted">without reading code.</text>
    <text x="788" y="155" font-size="11" class="v2-svg-muted">Call clerk / file FOIA.</text>

    <!-- Optional return loop -->
    <path d="M 853 164 L 853 230 L 367 230 L 367 168" class="v2-svg-accent" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arr-acc)"/>
    <rect x="395" y="204" width="430" height="50" class="v2-svg-box"/>
    <text x="411" y="224" font-size="11" class="v2-svg-mono">OPTIONAL RETURN · EXPLICIT CONSENT ONLY</text>
    <text x="411" y="242" font-size="12" class="v2-svg-muted">Found a new trap? Export 1 scrubbed public item to the commons.</text>
  </svg>
  <figcaption><strong>How one session runs.</strong> Kickstand does not replace your AI assistant or host your data. It supplies verified civic-data knowledge locally, appends a checkable receipt beside every answer, and lets you contribute one scrubbed public finding back when you get burned.</figcaption>
</figure>"""


def diagram_three_gaps() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 325" role="img" aria-label="Where civic data projects break across seven stages, grouped into three kinds of gap: shared knowledge, judgement and checking, and steps only a person can take.">
    <!-- Stage pipeline header -->
    <text x="16" y="24" font-size="11" class="v2-svg-mono-ink">THE CIVIC DATA PATH · FROM HUNCH TO MAINTAINED PUBLIC WORK</text>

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
    <!-- Kind A -->
    <rect x="16" y="102" width="928" height="62" class="v2-svg-box-soft"/>
    <text x="30" y="124" font-size="11" class="v2-svg-mono">KIND A · THINGS SOMEONE ALREADY KNOWS</text>
    <text x="30" y="146" font-size="12.5" class="v2-svg-text">Where the original file lives · dataset quirks · join traps (ZIP vs ZCTA) · suppression &amp; MOE rules · state records law · release breaks</text>
    <text x="930" y="124" text-anchor="end" font-size="11" class="v2-svg-mono-ok">CLOSED BY: SHARED CORPUS &amp; LINKS</text>

    <!-- Kind B -->
    <rect x="16" y="176" width="928" height="62" class="v2-svg-box-accent"/>
    <text x="30" y="198" font-size="11" class="v2-svg-mono">KIND B · JUDGEMENT &amp; CHECKING</text>
    <text x="30" y="220" font-size="12.5" class="v2-svg-text">Defining the comparison before seeing results · checking an AI agent’s work without reading code · resisting sycophancy · privacy review</text>
    <text x="930" y="198" text-anchor="end" font-size="11" class="v2-svg-mono-ok">CLOSED BY: RECEIPT + OPEN EVALS</text>

    <!-- Kind C -->
    <rect x="16" y="250" width="928" height="62" class="v2-svg-box"/>
    <text x="30" y="272" font-size="11" class="v2-svg-mono-ink">KIND C · STEPS ONLY A PERSON CAN TAKE</text>
    <text x="30" y="294" font-size="12.5" class="v2-svg-text">Certifying &amp; filing a FOIA/OPRA request · negotiating fees · calling the clerk · attending the meeting · putting your name on publication</text>
    <text x="930" y="272" text-anchor="end" font-size="11" class="v2-svg-mono-ink">CLOSED BY: CLEAN HANDOFF + PEOPLE</text>
  </svg>
  <figcaption><strong>Why dataset quirks alone are not enough.</strong> Across 15 researched stages, errors fall into three distinct kinds. A shared database solves Kind A. Kind B requires checkable structure (the Editor’s Receipt and open evals). Kind C stays with a human — the agent prepares the handoff and resumes afterward.</figcaption>
</figure>"""


def diagram_flywheel() -> str:
    return """<figure class="v2-diagram-fig">
  <svg viewBox="0 0 960 280" role="img" aria-label="The collective intelligence flywheel: real civic work produces scrubbed public failure cases and checks that feed the open eval suite and atomic corpus, which outside developers and newsrooms steer models against, making the next person's agent safer.">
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
    <text x="40" y="47" font-size="11" class="v2-svg-mono">1 · REAL CIVIC WORK</text>
    <text x="40" y="70" font-size="14" font-weight="700" class="v2-svg-text">Reporters, nonprofits, residents</text>
    <text x="40" y="92" font-size="12" class="v2-svg-muted">Work locally with their own agent;</text>
    <text x="40" y="108" font-size="12" class="v2-svg-muted">hit a new trap or records barrier.</text>

    <!-- Arrow 1 -> 2 -->
    <line x1="284" y1="70" x2="346" y2="70" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-f1)"/>
    <text x="315" y="60" text-anchor="middle" font-size="10" class="v2-svg-muted">1 scrubbed</text>
    <text x="315" y="88" text-anchor="middle" font-size="10" class="v2-svg-muted">public item</text>

    <!-- Top middle: Open Evals + Corpus -->
    <rect x="350" y="24" width="260" height="92" class="v2-svg-box-accent"/>
    <text x="366" y="47" font-size="11" class="v2-svg-mono">2 · SHARED TARGET &amp; CORPUS</text>
    <text x="366" y="70" font-size="14" font-weight="700" class="v2-svg-text">Open Evals + Atomic Records</text>
    <text x="366" y="92" font-size="12" class="v2-svg-muted">Pinned public data, plain-language</text>
    <text x="366" y="108" font-size="12" class="v2-svg-muted">prompts, clean controls, D7 checks.</text>

    <!-- Arrow 2 -> 3 -->
    <line x1="610" y1="70" x2="672" y2="70" class="v2-svg-ink" stroke-width="1.6" marker-end="url(#arr-f1)"/>
    <text x="641" y="60" text-anchor="middle" font-size="10" class="v2-svg-muted">measured</text>
    <text x="641" y="88" text-anchor="middle" font-size="10" class="v2-svg-muted">scorecards</text>

    <!-- Top right: Outside contributors -->
    <rect x="676" y="24" width="260" height="92" class="v2-svg-box"/>
    <text x="692" y="47" font-size="11" class="v2-svg-mono">3 · MODEL STEERING</text>
    <text x="692" y="70" font-size="14" font-weight="700" class="v2-svg-text">Devs, labs &amp; newsroom teams</text>
    <text x="692" y="92" font-size="12" class="v2-svg-muted">Contribute skills, prompts, checks,</text>
    <text x="692" y="108" font-size="12" class="v2-svg-muted">MCPs &amp; loaders that beat the score.</text>

    <!-- Bottom bar: Stewards + Existing Commons -->
    <rect x="165" y="170" width="630" height="84" class="v2-svg-box-soft"/>
    <text x="181" y="193" font-size="11" class="v2-svg-mono-ok">4 · STEWARDS, CALIBRATION &amp; EXISTING COMMONS</text>
    <text x="181" y="216" font-size="13" font-weight="700" class="v2-svg-text">Domain stewards + links to MuckRock, DLP, IPUMS, NHGIS, RCFP, Harvard LIL</text>
    <text x="181" y="238" font-size="12" class="v2-svg-muted">Re-check when publishers ship new releases; calibrate against real human editors; keep Git files open.</text>

    <!-- Return arrows -->
    <path d="M 860 116 L 860 212 L 799 212" class="v2-svg-accent" stroke-width="1.5" marker-end="url(#arr-f2)"/>
    <path d="M 165 212 L 100 212 L 100 120" class="v2-svg-accent" stroke-width="1.5" marker-end="url(#arr-f2)"/>
    <line x1="480" y1="170" x2="480" y2="120" class="v2-svg-rule" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-f1)"/>
  </svg>
  <figcaption><strong>Collective intelligence, not another data portal.</strong> Open evals turn every contribution into a testable claim. Kickstand links out to established civic commons rather than rebuilding them, while domain stewards keep records fresh across publisher releases.</figcaption>
</figure>"""
