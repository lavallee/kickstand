# SBA 7(a)/504 & Paycheck Protection Program (PPP) FOIA Loan Data (`sba-loans-ppp`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Small Business Administration (SBA) (https://data.sba.gov/dataset/7-a-504-foia)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** facility / quarterly
- **Anticipated v1 issue families:** missing-and-suppression, rows-and-duplicates, source-and-scope

## Initial caveat lead (unverified)
PPP 'JobsReported' is self-reported and often capped or blank, demographic fields are missing for the vast majority of borrowers, and approved loan amounts differ from disbursed or forgiven amounts.

## Civic questions this dataset answers
- **Journalist:** Which local companies received millions in forgiven PPP loans despite later laying off staff or facing fraud charges?
- **Policy / Nonprofit:** Are minority-owned and rural small businesses receiving a proportional share of SBA 7(a) capital in our state?
- **Everyday / AI User:** Which businesses in my town received SBA loans and from which lenders?

## Contribute
Run `python3 scripts/workflow.py prompt sba-loans-ppp` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
