# EPA Enforcement and Compliance History Online (ECHO) (`epa-echo`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Environmental Protection Agency (https://echo.epa.gov/tools/data-downloads)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Facility point (FRS Registry ID, county, state) / Weekly refresh
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, source-and-scope

## Initial caveat lead (unverified)
A single physical plant frequently holds separate program IDs across CAA, CWA, and RCRA that must be reconciled through the Facility Registry Service (FRS) without double-counting inspections or penalties.

## Civic questions this dataset answers
- **Journalist:** Which repeat Clean Air Act or Clean Water Act violators in our metro area have gone years without formal EPA penalties?
- **Policy / Nonprofit:** Do state environmental agencies inspect facilities at lower rates in underserved counties compared to state averages?
- **Everyday / AI User:** Does this manufacturing plant have any active environmental violations or recent inspections?

## Contribute
Run `python3 scripts/workflow.py prompt epa-echo` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
