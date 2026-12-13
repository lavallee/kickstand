# FBI Crime Data (UCR / NIBRS): 2021 coverage breaks, counting rules, and clearance traps

- **Dataset:** FBI Crime Data (UCR / NIBRS) (`fbi-ucr-nibrs`)
- **Publisher:** Federal Bureau of Investigation (https://cde.ucr.cjis.gov/)
- **Domain:** Crime & Policing
- **Verified public items:** 31
- **Canonical URL:** https://kickstand.fyi/datasets/fbi-ucr-nibrs/

## Direct answer

The Federal Bureau of Investigation shifted to NIBRS-only collection for 2021 and deemed 2021 participation inadequate for its traditional nationally representative presentation, before again accepting summary submissions for 2022 from agencies yet to transition. Comparing raw totals across this period confuses agency participation shifts with crime changes. Treat 2021 as a coverage breakpoint, track each agency's reporting system by year, restrict percent changes to common agencies and common reporting months, and use the documented limited release, trend study, or BJS estimation product for population-level comparisons.

## Worked scenario

- **Question:** Did violent crime drop nationwide between 2020 and 2021 according to FBI crime data?
- **Naive agent mistake:** An unguided agent sums the raw agency counts published for 2020 and 2021 and reports a sharp national decline, overlooking fbi-ucr-nibrs-02 (inadequate 2021 participation after the shift to NIBRS-only collection) and fbi-ucr-nibrs-08 (comparing unmatched agencies and reporting months).
- **Editor's Receipt check:** Editor's Receipt flags fbi-ucr-nibrs-02: the FBI shifted to NIBRS-only collection for 2021 and deemed 2021 participation inadequate for its traditional nationally representative presentation, so raw totals confuse participation changes with crime changes—use the documented limited release, trend study, or a matched-agency panel instead.

## Top verified traps

### 2021 participation gap breaks raw national totals (`fbi-ucr-nibrs-02`)
- **What happens:** The FBI deemed 2021 NIBRS participation inadequate for its traditional nationally representative presentation. Treating raw national totals as a continuous series confuses agency participation changes with real crime changes.
- **What to do:** Treat 2021 as a coverage breakpoint and use the FBI's documented limited release and trend study for their intended comparisons rather than comparing raw national totals.
- **Source:** https://cde.ucr.cjis.gov/LATEST/resources/rcn/methodology/cius/CIUS_Methodology.pdf (publisher, retrieved 2026-12-05)

### Hierarchy rule changes multi-offense incident totals (`fbi-ucr-nibrs-04`)
- **What happens:** The traditional hierarchy rule counts only the most serious offense in a multi-offense incident, whereas NIBRS records multiple offenses per incident. Counting all NIBRS offenses produces a differently defined total than traditional summary counts.
- **What to do:** Use SRS-compatible tabulations for traditional summary comparisons, and check both the submission system and the publication counting rule before combining series.
- **Source:** https://cde.ucr.cjis.gov/LATEST/resources/rcn/methodology/cius/CIUS_Methodology.pdf (publisher, retrieved 2026-12-05)

### Unmatched agency panels distort year-over-year trends (`fbi-ucr-nibrs-08`)
- **What happens:** Published percent changes use common agencies and common reporting months across comparison periods. Juxtaposing two independent raw totals mixes agency participation and partial-month coverage effects into the apparent trend.
- **What to do:** Restrict both comparison periods to common reporting agencies and common reporting months, and disclose coverage filters alongside any trend.
- **Source:** https://cde.ucr.cjis.gov/LATEST/resources/rcn/methodology/cius/CIUS_Methodology.pdf (publisher, retrieved 2026-12-05)

### Agency-row sums differ from published national estimates (`fbi-ucr-nibrs-11`)
- **What happens:** National estimate tables include estimates for incomplete reporting rather than only raw submissions. Summing individual agency rows produces totals that can differ from published national estimates.
- **What to do:** Label every total explicitly as estimated or reported, and use the estimation product when answering population-level questions about crime known to police.
- **Source:** https://cde.ucr.cjis.gov/LATEST/resources/rcn/methodology/cius/CIUS_Methodology.pdf (publisher, retrieved 2026-12-05)

### Calendar-year clearances include offenses from prior years (`fbi-ucr-nibrs-24`)
- **What happens:** Calendar-year clearances can include offenses reported in earlier years, so clearances in a period can even exceed that period's offenses. A clearance rate is therefore not a cohort probability for that year's new offenses.
- **What to do:** Describe the exact numerator and denominator when reporting clearance figures and avoid cohort language that implies a share of that year's offenses were solved.
- **Source:** https://cde.ucr.cjis.gov/ (community, retrieved 2026-12-05)

### 2013 revised rape definition breaks long-term series (`fbi-ucr-nibrs-06`)
- **What happens:** The FBI began using a revised rape definition in 2013, and legacy-definition submissions were discontinued beginning in 2017. A multi-year series crossing 2013 spans a definition change rather than one consistent measure.
- **What to do:** Mark the 2013 break explicitly in longitudinal comparisons and verify definition availability for each edition.
- **Source:** https://cde.ucr.cjis.gov/LATEST/resources/rcn/methodology/cius/CIUS_Methodology.pdf (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Verify each agency's reporting system (NIBRS vs. summary) and reporting-month coverage by year before aggregating or comparing periods.
- Restrict year-over-year percent changes to common agencies and common reporting months, and check documented exclusions.
- Match the counting rule to the series: use SRS-compatible tabulations for traditional hierarchy-rule counts and handle arson explicitly.
- Label totals as reported or estimated, and mark the 2013 rape definition break and 2021 NIBRS transition on longitudinal charts.
- Record the publication edition and retrieval date, and avoid describing calendar-year clearance rates as cohort solve rates for that year's offenses.

## FAQs

**Q: Why can't I compare raw 2021 FBI crime totals directly to 2020 or 2022?**
A: The Federal Bureau of Investigation shifted to NIBRS-only collection for 2021 and deemed 2021 participation inadequate for its traditional nationally representative presentation, then accepted summary submissions again in 2022 from agencies yet to transition. Raw totals across those years mix participation shifts with crime changes, so comparisons require the documented limited release, trend study, or a panel restricted to common agencies and common reporting months.

**Q: Why don't agency-level FBI crime counts add up to published national totals?**
A: Published national estimate tables include estimates for incomplete agency reporting—using an agency's own data when it reports 3 to 11 months and similar areas in the state when it reports fewer than 3 months—whereas summing agency rows reflects only reported counts. In addition, the report does not estimate arson because agency reporting varies, so totals should always be labeled as reported or estimated.

**Q: Does an annual FBI clearance rate measure the share of that year's crimes that were solved?**
A: No. Calendar-year clearances can include offenses reported in prior years, which is why clearances in a period can exceed that same period's reported offenses. Always state the numerator and denominator and avoid cohort language that treats a clearance rate as a solve probability for that year's new offenses.
