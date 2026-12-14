# How Kickstand Works — Open civic-data caveats & verification for AI tools

Canonical URL: https://kickstand.fyi/how-it-works/
Maintainer: Marc Lavallee (https://github.com/lavallee/kickstand)

## Why this exists
Official agencies publish dataset caveats (suppressed zeros, overlapping survey windows, shifting county codes, sibling tables) in separate PDFs and release notes—rarely next to the raw CSV download. When reporters, policy analysts, or civic developers ask AI tools plain-English questions, bare-model accuracy drops from 75% to 50% on our 24-case open benchmark (civic-suite-v0, Codex CLI gpt-6.1-sol), and polished answers hide which file, filter, or margin of error was used.

## Seven stages, three categories of obstacle
1. **Shared dataset knowledge:** official file locations, methodology caveats, join pitfalls, suppression/MOE rules, release breaks. Addressed by Kickstand's offline caveat library (18 US & global datasets, 397 cited notes) and outbound links to MuckRock, DLP, IPUMS, NHGIS, RCFP, and Harvard LIL.
2. **Verification & judgement:** defining denominators up front, checking AI output against the source file, surfacing exclusions and uncertainty. Addressed by the one-page verification slip (Editor's Receipt) and open benchmarks.
3. **Human-only steps:** certifying/filing public-records requests, negotiating fees, calling agency clerks, editorial sign-off. The tool prepares a clean handoff and leaves accountability with people.

## Who it is for
- **Reporters & editors:** pre-publication checks on AI-assisted analyses without uploading unpublished reporting.
- **Policy analysts & nonprofits:** plain-Markdown dataset guides and verification prompts usable in browser Claude/ChatGPT or R/Excel workflows.
- **Developers & AI researchers:** 24-case open benchmark for testing skills, prompts, MCP servers, and data loaders.
- **Data stewards & civic orgs:** small, cited per-caveat notes in Git that stay linked to official releases.

## Privacy by default
Runs locally; no project files leave your machine to Kickstand. Contributions are explicit opt-in pull requests containing public methodology evidence only.
