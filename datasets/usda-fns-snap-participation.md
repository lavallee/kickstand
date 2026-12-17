# USDA FNS SNAP Participation & Benefits Data (`usda-fns-snap-participation`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of Agriculture Food and Nutrition Service (USDA FNS) (https://www.fns.usda.gov/pd/supplemental-nutrition-assistance-program-snap)
- **Domain:** Safety Net & Nonprofits
- **Geography / Cadence:** National, state (monthly); county (bi-annual Jan/Jul) / Monthly (state/national); semi-annual (county)
- **Anticipated v1 issue families:** parsing-and-types, time-and-releases, source-and-scope

## Initial caveat lead (unverified)
Files are published as multi-header Excel workbooks with footnotes embedded in data rows, preliminary recent months are routinely revised, and disaster SNAP (D-SNAP) spikes distort single-month trends.

## Civic questions this dataset answers
- **Journalist:** How steeply did average monthly SNAP benefits drop in each state after pandemic emergency allotments ended?
- **Policy / Nonprofit:** Which counties have the largest gap between eligible low-income households and actual SNAP enrollment?
- **Everyday / AI User:** How many people in my state and county receive SNAP food assistance and what is the average monthly benefit?

## Contribute
Run `python3 scripts/workflow.py prompt usda-fns-snap-participation` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
