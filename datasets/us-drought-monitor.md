# U.S. Drought Monitor (USDM) (`us-drought-monitor`) — Planned

- **Status:** Planned (High Value (P2))
- **Publisher:** National Drought Mitigation Center (University of Nebraska-Lincoln), USDA, and NOAA (https://droughtmonitor.unl.edu/DmData/DataDownload.aspx)
- **Domain:** Environment & Pollution
- **Geography / Cadence:** Vector polygons, county, HUC watershed, state, and tribal area / Weekly (every Thursday for Tuesday 8 a.m. EDT cutoff)
- **Anticipated v1 issue families:** statistics-and-safety, geography-and-joins, time-and-releases

## Initial caveat lead (unverified)
USDM county statistics are published in both cumulative (D0+ includes D1–D4) and categorical (non-overlapping) tables, so summing cumulative percentage columns produces totals far above 100%.

## Civic questions this dataset answers
- **Journalist:** How many consecutive weeks has our agricultural county spent in Severe or Extreme Drought (D2–D4)?
- **Policy / Nonprofit:** What share of U.S. winter wheat acreage experienced D3+ drought during the current growing season?
- **Everyday / AI User:** Is my county currently in a drought, and how severe is it compared to last summer?

## Contribute
Run `python3 scripts/workflow.py prompt us-drought-monitor` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
