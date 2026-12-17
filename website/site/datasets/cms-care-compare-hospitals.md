# CMS Hospital Compare / Care Compare (`cms-care-compare-hospitals`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** Centers for Medicare & Medicaid Services (CMS) (https://data.cms.gov/provider-data/topics/hospitals)
- **Domain:** Health & Healthcare
- **Geography / Cadence:** Facility (hospital CCN), ZIP, county, state / Quarterly (with annual star-rating updates)
- **Anticipated v1 issue families:** missing-and-suppression, rows-and-duplicates, time-and-releases

## Initial caveat lead (unverified)
Many small or specialty hospitals show 'Not Available' strings in numeric score columns, and different quality measures within the same release snapshot span non-overlapping measurement windows.

## Civic questions this dataset answers
- **Journalist:** Which local hospitals have persistently high readmission rates, bloodstream infections, or emergency department wait times?
- **Policy / Nonprofit:** How do safety-net and rural hospitals compare to suburban systems on CMS Overall Star Ratings and patient experience scores?
- **Everyday / AI User:** How does my nearest hospital rate on complications, infections, and patient satisfaction?

## Contribute
Run `python3 scripts/workflow.py prompt cms-care-compare-hospitals` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
