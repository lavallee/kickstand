# CMS Medicaid State Drug Utilization Data (SDUD) (`cms-medicaid-drug-utilization`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://data.medicaid.gov/)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** National (XX), state / Quarterly (with periodic retroactive revisions)
- **Anticipated v1 issue families:** missing-and-suppression, rows-and-duplicates, parsing-and-types

## Initial caveat lead (unverified)
The file includes a national summary pseudo-state ('XX') alongside individual states—causing double-counting if summed blindly—and cells with fewer than 11 prescriptions are suppressed while reimbursement excludes rebates.

## Civic questions this dataset answers
- **Journalist:** How fast has state Medicaid spending on GLP-1 drugs or specialty biologics surged over the past three years?
- **Policy / Nonprofit:** How do Medicaid prescription utilization rates for behavioral health medications vary across expansion and non-expansion states?
- **Everyday / AI User:** Which prescription drugs cost my state's Medicaid program the most last year?

## Contribute
Run `python3 scripts/workflow.py prompt cms-medicaid-drug-utilization` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
