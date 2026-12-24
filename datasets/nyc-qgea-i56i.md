# NYPD Complaint Data Historic: Six Traps That Distort Crime Totals, Maps, and Trends

- **Dataset:** NYPD Complaint Data Historic (`nyc-qgea-i56i`)
- **Publisher:** New York City Police Department (https://data.cityofnewyork.us/Public-Safety/NYPD-Complaint-Data-Historic/qgea-i56i)
- **Domain:** Crime & Policing
- **Cited notes:** 20 (1 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/nyc-qgea-i56i/

## Direct answer

NYPD Complaint Data Historic totals do not match FBI UCR reported crime because the New York City Police Department publishes its complaint categories under New York State Penal Law definitions rather than federal UCR definitions. Comparing the two series directly causes definition differences across sources to be mistaken for real shifts in crime rates. Before comparing NYPD complaint totals against UCR figures or other agencies, use a documented crosswalk or switch to a crime series built on matched definitions.

## Worked scenario

- **Question:** How many crimes occurred in New York City during a specific calendar year according to NYPD Complaint Data Historic?
- **Naive agent mistake:** The agent filters rows by report date and presents the total as crimes that occurred that year (nyc-qgea-i56i-report-cutoff), sweeping in incidents that happened years earlier and were only reported during that window.
- **Editor's Receipt check:** Date-field audit: series filtered on occurrence date rather than report date, with a check documenting how late-reported complaints revise earlier occurrence years.

## Top caveats

### Penal Law categories are not comparable to FBI UCR crime totals (`nyc-qgea-i56i-ucr-definitions`)
- **What happens:** Published NYC complaint categories follow New York State Penal Law definitions, which the NYPD states are not comparable to FBI UCR reported crime; comparing them directly makes definition differences look like changes in crime rates.
- **What to do:** Use a documented crosswalk or a crime series with matched definitions before comparing NYPD complaint totals to UCR figures.
- **Source:** https://data.cityofnewyork.us/api/views/qgea-i56i/files/b21ec89f-4d7b-494e-b2e9-f69ae7f4c228 (publisher, retrieved 2026-12-05)

### Rows are released by report date, not occurrence date (`nyc-qgea-i56i-report-cutoff`)
- **What happens:** NYPD releases complaint records by report date, so a complaint can appear years after the incident occurred; filtering on report date can mislabel complaints filed in a year as crimes that occurred that year.
- **What to do:** Use report date only for reporting volume, and use occurrence fields for occurrence trends while checking how later reports alter earlier years.
- **Source:** https://data.cityofnewyork.us/api/views/qgea-i56i/files/b21ec89f-4d7b-494e-b2e9-f69ae7f4c228 (publisher, retrieved 2026-12-05)

### Attempted murder is classified under felony assault (`nyc-qgea-i56i-attempted-murder`)
- **What happens:** NYPD classifies attempted murder as felony assault in this dataset, so a murder-category query omits attempted murders while felony assault totals include them.
- **What to do:** Inspect the detailed offense classification and explicitly document how attempted murder is handled in any murder or assault totals.
- **Source:** https://data.cityofnewyork.us/api/views/qgea-i56i/files/b21ec89f-4d7b-494e-b2e9-f69ae7f4c228 (publisher, retrieved 2026-12-05)

### Rape and sex-crime coordinates are placed at precinct station houses (`nyc-qgea-i56i-sex-crime-location`)
- **What happens:** NYPD assigns rape and sex-crime complaints to the precinct station-house location, causing point maps to display artificial clusters around police stations unrelated to where offenses happened.
- **What to do:** Aggregate rape and sex-crime counts at the precinct level and label any displayed coordinates as location substitutions.
- **Source:** https://data.cityofnewyork.us/api/views/qgea-i56i/files/b21ec89f-4d7b-494e-b2e9-f69ae7f4c228 (publisher, retrieved 2026-12-05)

### Combining historic and year-to-date feeds can double-count complaints (`nyc-qgea-i56i-historic-ytd-overlap`)
- **What happens:** When historic and current complaint feeds overlap in the same year, summing both sources without reconciliation counts some complaints twice.
- **What to do:** Check product coverage and complaint ID overlap before combining feeds, and either pick one preferred source per year or reconcile individual complaint records before counting.
- **Source:** https://crimepulse.ca/new-york/about/ (community, retrieved 2026-12-05)

### Unordered API pagination can duplicate and drop rows silently (`nyc-qgea-i56i-page-order`)
- **What happens:** Unordered paged API requests can return overlapping pages, leaving a pipeline with the expected total row count while quietly containing both duplicated and missing complaints.
- **What to do:** Sort by an explicit unique row key when paginating and verify completeness against a single stable snapshot.
- **Source:** https://github.com/afeld/sodapy/issues/85 (issue, retrieved 2026-12-05)

## Agent & analyst checklist

- Verify you are not comparing NYPD Penal Law complaint categories directly to FBI UCR totals without a documented crosswalk.
- Separate report date from occurrence date, and verify actual report-date coverage in your extract rather than relying on stale dataset descriptions.
- Inspect detailed offense classifications for attempted murder under felony assault and note that multi-offense complaints record only the most serious offense.
- Aggregate rape, sex-crime, and uncoded complaints at the precinct level so station-house coordinate substitutions are not mapped as incident hotspots.
- Order paged API pulls by an explicit unique row key, reconcile any overlap with year-to-date feeds by complaint ID, and record the extract snapshot date.

## FAQs

**Q: Why do NYPD Complaint Data Historic totals differ from FBI UCR crime numbers?**
A: The New York City Police Department publishes complaint categories based on New York State Penal Law definitions, which NYPD notes are not comparable to FBI UCR reported crime. Use a documented crosswalk or a matched-definition series before comparing totals.

**Q: Why do NYPD crime maps show heavy clusters at police precinct station houses?**
A: NYPD assigns rape and sex-crime complaints—as well as many complaints that could not be geocoded—to the precinct station-house location. Use precinct-level groupings instead of treating station-house coordinates as exact incident sites.

**Q: Can historical NYPD complaint counts change between downloads?**
A: Yes. NYPD treats each extract as an approximation of current records because complaints can be revised, and new complaints are released by report date even years after an incident occurred. Always record when and how you pulled your snapshot.
