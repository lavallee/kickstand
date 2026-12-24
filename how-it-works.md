# How Kickstand Works — Collective intelligence for civic data

Canonical URL: https://kickstand.fyi/how-it-works/
Maintainer: Marc Lavallee (https://github.com/lavallee/kickstand)

## Why pool this knowledge in public?
Official agencies publish dataset caveats (suppressed zeros, overlapping survey windows, shifting county codes, sibling tables) in separate PDFs and release notes—rarely next to the raw CSV download. When reporters, policy analysts, or civic developers ask AI tools plain-English questions, bare-model accuracy drops from 75% to 50% on our 24-case open benchmark (civic-suite-v0, Codex CLI gpt-6.1-sol), and polished answers hide which file, filter, or margin of error was used.

## Seven stages, three categories of obstacle
1. **Shared dataset knowledge:** official file locations, methodology caveats, join pitfalls, suppression/MOE rules, release breaks. Addressed by Kickstand's community caveat library (44 US & global datasets, 626 cited notes) and outbound links to MuckRock, DLP, IPUMS, NHGIS, RCFP, and Harvard LIL.
2. **Fact-checking & judgement:** defining denominators up front, checking AI output against the source file, surfacing exclusions and uncertainty. Addressed by plain show-your-work checks (our Editor's Receipt format) and open benchmarks.
3. **Human-only steps:** certifying/filing public-records requests, negotiating fees, calling agency clerks, editorial sign-off. The tool prepares a clean handoff and leaves accountability with people.

## How to contribute
See https://kickstand.fyi/contribute/ (or https://kickstand.fyi/contribute.md) for four ways to contribute: share one cited dataset caveat (no code needed), submit a real AI failure case, contribute a skill/prompt/loader, or steward a dataset across releases.
