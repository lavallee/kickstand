# CDC WONDER Natality (Births) (`cdc-wonder-natality`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Centers for Disease Control and Prevention (CDC) / NCHS (https://wonder.cdc.gov/natality.html)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** National, state, county (population >= 100,000) / Annual
- **Anticipated v1 issue families:** missing-and-suppression, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
Counties with populations under 100,000 are pooled into a single 'Unidentified Counties' bucket per state, and the 2003 birth certificate revision creates multi-year breaks before 2016.

## Civic questions this dataset answers
- **Journalist:** Where are preterm birth and low-birthweight rates rising fastest, and how do they track with maternity ward closures?
- **Policy / Nonprofit:** How does late or no prenatal care vary by maternal education and Medicaid coverage across large counties?
- **Everyday / AI User:** How many births occurred in my county last year and what share were cesarean deliveries?

## Contribute
Run `python3 scripts/workflow.py prompt cdc-wonder-natality` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
