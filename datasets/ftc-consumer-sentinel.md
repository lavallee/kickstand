# FTC Consumer Sentinel Network Fraud & Identity Theft Data (`ftc-consumer-sentinel`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Federal Trade Commission (FTC) (https://www.ftc.gov/enforcement/consumer-sentinel-network/reports)
- **Domain:** Consumer, Finance & Telecom
- **Geography / Cadence:** National, state, MSA / Quarterly (dashboards); annual (Data Book)
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, statistics-and-safety

## Initial caveat lead (unverified)
Sentinel only captures self-reported complaints aggregated from partner agencies—dramatically undercounting actual fraud—and median loss is calculated solely among the subset of reports that specified a non-zero dollar loss.

## Civic questions this dataset answers
- **Journalist:** How much money are older adults losing to cryptocurrency investment scams and government-imposter fraud in our metro area?
- **Policy / Nonprofit:** Which fraud categories and payment methods (wire, gift cards, Zelle/crypto) are growing fastest across states?
- **Everyday / AI User:** What are the top scams and total reported fraud losses in my state this year?

## Contribute
Run `python3 scripts/workflow.py prompt ftc-consumer-sentinel` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
