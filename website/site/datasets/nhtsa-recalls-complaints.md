# NHTSA Vehicle Recalls, Complaints & Investigations (`nhtsa-recalls-complaints`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** National Highway Traffic Safety Administration (U.S. DOT) (https://www.nhtsa.gov/nhtsa-datasets-and-apis)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** National / vehicle make-model-year (city/state on consumer complaints) / Daily / weekly rolling updates
- **Anticipated v1 issue families:** rows-and-duplicates, source-and-scope, parsing-and-types

## Initial caveat lead (unverified)
A single recall campaign generates separate rows for every affected make-model-year combination—so summing potential units across rows massively overcounts affected vehicles—while complaints are unverified self-reports.

## Civic questions this dataset answers
- **Journalist:** How many consumer fire or brake-failure complaints piled up before an automaker finally issued a safety recall?
- **Policy / Nonprofit:** Which automakers have the highest rate of repeat safety recalls per million vehicles sold?
- **Everyday / AI User:** Are there open safety recalls or common defect complaints for my car's make, model, and year?

## Contribute
Run `python3 scripts/workflow.py prompt nhtsa-recalls-complaints` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
