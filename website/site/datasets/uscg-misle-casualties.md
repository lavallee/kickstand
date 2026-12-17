# USCG Marine Casualty & Pollution Data (MISLE) (`uscg-misle-casualties`) — Planned

- **Status:** Planned (Long Tail (P3))
- **Publisher:** U.S. Coast Guard (U.S. Department of Homeland Security) (https://homeport.uscg.mil/missions/investigations/marine-casualty-pollution-investigations)
- **Domain:** Transport, Transit & Safety
- **Geography / Cadence:** Incident lat/lon, Captain of the Port zone, and waterway / Periodic multi-year researcher releases (rolling internal database)
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, parsing-and-types

## Initial caveat lead (unverified)
MISLE exports are split across deeply normalized relational tables (cases, vessels, injuries, pollution) with long investigative closeout lags and occasional coordinate sign or datum errors.

## Civic questions this dataset answers
- **Journalist:** How many commercial vessel collisions, allisions, or oil spills have occurred in our port channel over the past decade?
- **Policy / Nonprofit:** What vessel types and human factors drive the highest fatality rates in U.S. commercial fishing?
- **Everyday / AI User:** Have there been major marine oil spills or commercial boating accidents near my local harbor?

## Contribute
Run `python3 scripts/workflow.py prompt uscg-misle-casualties` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
