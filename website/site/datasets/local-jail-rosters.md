# State & County Jail Rosters [Local Archetype] (`local-jail-rosters`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** County Sheriffs / NYU Public Safety Lab Jail Data Initiative (https://jaildatainitiative.org/)
- **Domain:** Crime, Policing & Courts
- **Geography / Cadence:** Facility / county jail / Daily (scraped snapshots)
- **Anticipated v1 issue families:** rows-and-duplicates, parsing-and-types, time-and-releases

## Initial caveat lead (unverified)
Daily roster scrapes capture point-in-time stock rather than flow, missing rapid same-day bookings and conflating multiple charges per person into separate rows without a stable person ID.

## Civic questions this dataset answers
- **Journalist:** What share of people in our county jail are held pretrial on cash bail under $5,000?
- **Policy / Nonprofit:** How do average lengths of stay and charge compositions differ between rural and urban county jails?
- **Everyday / AI User:** How many people are held in my county jail today, and what are the most common booking charges?

## Contribute
Run `python3 scripts/workflow.py prompt local-jail-rosters` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
