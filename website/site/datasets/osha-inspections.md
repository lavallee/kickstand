# OSHA Enforcement Inspections & Citations Data (`osha-inspections`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Occupational Safety and Health Administration (OSHA) (https://enforcedata.dol.gov/views/data_catalogs.php)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** facility / rolling
- **Anticipated v1 issue families:** rows-and-duplicates, source-and-scope, time-and-releases

## Initial caveat lead (unverified)
One inspection (`activity_nr`) joins 1-to-many with violation rows—inflating inspection counts if joined naively—initial penalties are frequently negotiated down later, and 22+ State Plan states have differing reporting completeness.

## Civic questions this dataset answers
- **Journalist:** Which warehouses or meatpacking plants in our state accumulated repeat willful safety violations with reduced penalties?
- **Policy / Nonprofit:** How often does OSHA inspect high-hazard construction sites in our metro, and what are the most cited standards?
- **Everyday / AI User:** Has this employer or factory ever been cited by OSHA for workplace safety violations?

## Contribute
Run `python3 scripts/workflow.py prompt osha-inspections` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
