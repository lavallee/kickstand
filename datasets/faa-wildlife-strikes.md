# FAA Wildlife Strike Database (`faa-wildlife-strikes`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** Federal Aviation Administration (U.S. DOT) (https://wildlife.faa.gov/)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Airport (ICAO/FAA ID, state) and flight phase / Rolling updates (annual summary report)
- **Anticipated v1 issue families:** source-and-scope, missing-and-suppression, parsing-and-types

## Initial caveat lead (unverified)
Wildlife strike reporting is voluntary for civil aviation (estimated under half of strikes are reported) and cost/damage fields are frequently blank, making raw counts sensitive to airport reporting culture.

## Civic questions this dataset answers
- **Journalist:** Which U.S. airports record the most damaging bird strikes, and which species cause the costliest aircraft repairs?
- **Policy / Nonprofit:** How do seasonal migratory patterns align with wildlife strike risks at coastal airports?
- **Everyday / AI User:** How common are bird strikes at my local airport, and how often do they damage planes?

## Contribute
Run `python3 scripts/workflow.py prompt faa-wildlife-strikes` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
