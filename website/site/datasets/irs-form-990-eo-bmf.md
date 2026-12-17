# IRS Form 990 Exempt Organizations & Business Master File (EO BMF) (`irs-form-990-eo-bmf`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Internal Revenue Service (IRS) (https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** Organization (EIN), street address, ZIP, state / Monthly (EO BMF); monthly/rolling XML batches (Form 990 e-files)
- **Anticipated v1 issue families:** time-and-releases, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
Nonprofits operate on staggered fiscal years with filing extensions and amended returns—producing multiple filings per EIN in a calendar year—while churches and small 990-N filers omit detailed financial statements.

## Civic questions this dataset answers
- **Journalist:** How much do local nonprofit hospital executives earn, and how much of a charity's budget goes to fundraising versus program grants?
- **Policy / Nonprofit:** How large is the nonprofit human-services sector in our county by total revenue, assets, and NTEE activity code?
- **Everyday / AI User:** What is this nonprofit's annual revenue, executive pay, and tax-exempt status?

## Contribute
Run `python3 scripts/workflow.py prompt irs-form-990-eo-bmf` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
