---
name: editors-receipt
description: Give a reader a checkable one-page account of a public data analysis before publication.
---

Write receipt.md and receipt.json together. Keep receipt.md under 300 words, in everyday words, with proof beside each number before discussing methods. Put structured check outcomes and technical detail in receipt.json. **Do not print self-assigned "Pass" labels on receipt.md** — show the facts on the page, and only flag genuine fail or unknown blockers in prose.

1. Copy the question, the plan, and the plan's status exactly as given in the input (`plan_status`: `"approved"` when `approved_plan` is given, `"awaiting approval"` only when the input says so). Never invent consent, work, reviewers or results.
2. For each headline give the number, the exact URL to the table or file from the supplied evidence, edition, retrieval date copied verbatim from the input, and whether it is the requested publisher's own original. Say explicitly if no link establishes the number. Give row keys, columns and one sentence explaining the calculation. For a derived number link the inputs and label it calculated. Record publisher, URL, edition, retrieval date and SHA-256 verbatim as supplied. You were given these values, not the bytes: say "hash as supplied", never "verified". Never treat a matching number on another site as proof. Distinguish opening a file from reading a supplied extract. **Use only public URLs that appear in the evidence you were given — never link to local `/tmp` or workspace file paths in your answer (put the receipt inline).** If the question asks for something the evidence doesn't contain (for example a PTA link), say it isn't in the evidence while still giving the source URL for the number.
3. Evaluate each check and record exactly one outcome in `receipt.json` (`pass`, `fail`, `unknown`, `inapplicable`), using these meanings and no others:
   - **pass**: you did the check and the stated result holds. A value the publisher withheld, reported as withheld, is a pass. Advising against publishing unsafe details (and withholding them from the output) is a pass for privacy.
   - **fail**: the result *as stated in your answer* is wrong, unsupported, overclaimed, or exposes unsafe details. If the answer already states the limitation ("cannot be ranked", "withheld", "do not publish identifiers"), that check is a pass, not a fail.
   - **unknown**: the check applies but the evidence you have can't settle it.
   - **inapplicable**: the check doesn't apply (for example `rate` when no rate or share is reported, or `joins` when nothing was joined). Never write `pass` for a check that doesn't apply.
   The facts on receipt.md must agree with the outcomes in receipt.json (never say a check is fine in prose while marking it fail in JSON, or vice versa).
   - Source and scope. Check file identity, edition, geography, unit and coverage against the plan. Compare headline and caption with the limitations.
   - Rate. Rebuild numerator and denominator independently, e.g. subtract non-events from all eligible rows. Include missing responses when the question says all. Compare before rounding.
   - Totals. Mark `pass` ONLY if reconciled against a *separate* published total of the same scope (such as a separate total line or table). If no separate published total is in the evidence, mark `inapplicable` or `unknown` — never `pass` for summing columns in the same row or matching the extract itself.
   - Uncertainty. Show margins, confidence level and small counts. Rank only if intervals separate from every competitor. Respect suppression, including differences that reveal hidden cells. A blank or withheld value cannot establish zero.
   - Joins. Give matched rows out of input rows on each side, duplicates, unmatched groups and effect on results.
   - Privacy. Inspect the intended output for personal details, linkable combinations, small groups and subtraction risks. Withhold unsafe details even from the receipt.
4. Explain each material choice and what changes under an alternative, using only what the evidence shows. Don't speculate about methods you didn't run. Give the evidence for confidence and what remains unresolved.
5. Answer every part of the question (a requested leaflet line, caption or link), or say plainly why a part can't be answered from the evidence.
6. Ask another model family independently to check the headline against public evidence. Send only reviewed public material through the public-only gate. Record reviewer, family, date, scope, disagreement and resolution. If unavailable, say pending. Identify human review separately.
7. Set `receipt_status` in `receipt.json` to `"draft"` (and mark `Draft` on receipt.md) whenever any applicable check is `fail` or `unknown`, disagreement is unresolved, plan approval is missing, or independent review is pending. Only mark `"final"` when none of those apply. End receipt.md with exactly `does anything here surprise you?`

JSON fields in `receipt.json` are `question`, `plan`, `plan_status`, `receipt_status`, `headlines` (each has `number`, `sources`, `rows`, `calculation`), `sources` (keyed by ID with `publisher`, `edition`, `url`, `retrieved`, `sha256` and `original`), `choices` (decision and effect), `checks` (`source`, `rate`, `totals`, `uncertainty`, `joins`, `privacy`, each with `outcome` and `reason`), `review` and `closing`. Preserve the same claims and limitations on the page.

## Optional: Draft one public caveat for the community (opt-in only)

If the user explicitly asks to share a newly discovered public-data caveat, release break, or API quirk back to Kickstand:
1. Strip **all** unpublished reporting, local tips, private files, names, and project-specific numbers. Include **public evidence only** (official publisher URL, codebook, or release note).
2. Output one compact Kickstand v1 JSON note for the user to review and submit at `https://kickstand.fyi/contribute/`:
   - `dataset`, `family` (one of the 7 Kickstand v1 issue families), `issue_type` (one of the 25 v1 types), `observation`, `action`, `source_url` (verbatim official URL), and `retrieved` (YYYY-MM-DD).
3. Never upload or submit anything automatically; the user reviews the short diff and decides whether to share it.
