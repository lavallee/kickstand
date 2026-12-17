# NRC Daily Power Reactor Status Reports (`nrc-reactor-status`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** U.S. Nuclear Regulatory Commission (https://www.nrc.gov/reading-rm/doc-collections/event-status/reactor-status/)
- **Domain:** Energy, Utilities & Agriculture
- **Geography / Cadence:** Nuclear reactor unit (plant name, NRC region, state) / Daily (published each morning for ~4 a.m. Eastern status)
- **Anticipated v1 issue families:** parsing-and-types, time-and-releases, source-and-scope

## Initial caveat lead (unverified)
Raw NRC status files are pipe-delimited text snapshots with free-text outage comments and occasional missing days or unit-naming shifts, and reported percentages reflect thermal power at one morning timestamp rather than daily MWh output.

## Civic questions this dataset answers
- **Journalist:** How often did our state's nuclear reactors experience unplanned scrams or forced power reductions this year?
- **Policy / Nonprofit:** How do seasonal refueling outage windows affect baseload nuclear availability across U.S. grid regions?
- **Everyday / AI User:** Is the nuclear power plant nearest to me running at 100% power today?

## Contribute
Run `python3 scripts/workflow.py prompt nrc-reactor-status` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
