# OpenFEMA Public Assistance & Individual Assistance Programs (`fema-assistance-grants`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** Federal Emergency Management Agency (FEMA) (https://www.fema.gov/openfema-data-page/public-assistance-funded-projects-details-v1)
- **Domain:** Disasters, Weather & Insurance
- **Geography / Cadence:** ZIP code, county, state, and applicant entity / Weekly to monthly updates
- **Anticipated v1 issue families:** rows-and-duplicates, time-and-releases, missing-and-suppression

## Initial caveat lead (unverified)
Public Assistance tables include negative de-obligation adjustments and multiple project versions per disaster, while Individual Assistance summaries suppress small-count cells and distinguish registrations from verified-loss approvals.

## Civic questions this dataset answers
- **Journalist:** How long do disaster-hit towns wait for FEMA Public Assistance reimbursements, and which applicants had funds de-obligated?
- **Policy / Nonprofit:** Are Individual Assistance approval rates and grant sizes lower for renters and low-income ZIP codes after major floods?
- **Everyday / AI User:** How much federal disaster recovery aid did my county receive after the last hurricane?

## Contribute
Run `python3 scripts/workflow.py prompt fema-assistance-grants` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
