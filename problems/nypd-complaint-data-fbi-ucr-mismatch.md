# Why NYPD Complaint Data Totals Do Not Match FBI UCR Crime Statistics

NYPD Complaint Data Historic totals do not match FBI UCR reported crime because the New York City Police Department publishes its complaint categories under New York State Penal Law definitions rather than federal UCR definitions. Comparing the two series directly causes definition differences across sources to be mistaken for real shifts in crime rates. Before comparing NYPD complaint totals against UCR figures or other agencies, use a documented crosswalk or switch to a crime series built on matched definitions.

## Checklist

- Verify you are not comparing NYPD Penal Law complaint categories directly to FBI UCR totals without a documented crosswalk.
- Separate report date from occurrence date, and verify actual report-date coverage in your extract rather than relying on stale dataset descriptions.
- Inspect detailed offense classifications for attempted murder under felony assault and note that multi-offense complaints record only the most serious offense.
- Aggregate rape, sex-crime, and uncoded complaints at the precinct level so station-house coordinate substitutions are not mapped as incident hotspots.
- Order paged API pulls by an explicit unique row key, reconcile any overlap with year-to-date feeds by complaint ID, and record the extract snapshot date.

Full dataset guide: https://kickstand.fyi/datasets/nyc-qgea-i56i/
