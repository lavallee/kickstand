# FHWA Highway Performance Monitoring System (HPMS) (`fhwa-hpms`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Federal Highway Administration (U.S. DOT) (https://www.fhwa.dot.gov/policyinformation/hpms.cfm)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Roadway linear-referenced segment (state, county, urban area) / Annual
- **Anticipated v1 issue families:** geography-and-joins, statistics-and-safety, missing-and-suppression

## Initial caveat lead (unverified)
HPMS combines full-extent data for major arterials with a weighted statistical sample for lower-class roads, so computing unweighted averages or ignoring expansion factors biases pavement and congestion metrics.

## Civic questions this dataset answers
- **Journalist:** Which interstate and state highway corridors have the worst pavement roughness and highest truck traffic growth?
- **Policy / Nonprofit:** How do vehicle miles traveled (VMT) and lane-mile expansions compare across metropolitan regions?
- **Everyday / AI User:** What is the average daily traffic volume on this stretch of highway?

## Contribute
Run `python3 scripts/workflow.py prompt fhwa-hpms` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
