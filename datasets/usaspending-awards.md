# USAspending.gov Federal Awards & Contracts (`usaspending-awards`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** U.S. Department of the Treasury, Bureau of the Fiscal Service (https://www.usaspending.gov/download_center/award_data_archive)
- **Domain:** Government Spending & Operations
- **Geography / Cadence:** Recipient and place-of-performance ZIP, county, congressional district, state / Daily / monthly agency DATA Act submissions
- **Anticipated v1 issue families:** rows-and-duplicates, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
Transaction rows include negative de-obligations and modifications, prime-award dollars appear at state-capital pass-through offices rather than final subrecipient locations, and award ceilings differ from actual outlays.

## Civic questions this dataset answers
- **Journalist:** Which private contractors received the largest no-bid federal contract modifications in our state this year?
- **Policy / Nonprofit:** How much federal grant funding reached rural counties versus urban counties under recent infrastructure laws?
- **Everyday / AI User:** How much federal contract and grant money flowed into my county or congressional district last year?

## Contribute
Run `python3 scripts/workflow.py prompt usaspending-awards` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
