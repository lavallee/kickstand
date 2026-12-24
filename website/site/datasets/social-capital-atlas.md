# Social Capital Atlas: Six Data Traps in Opportunity Insights ZIP-Level Measures

- **Dataset:** Social Capital Atlas (Opportunity Insights) (`social-capital-atlas`)
- **Publisher:** Opportunity Insights (https://socialcapital.org/)
- **Domain:** Economic Mobility
- **Cited notes:** 9 (1 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/social-capital-atlas/

## Direct answer

In the Social Capital Atlas published by Opportunity Insights, the economic connectedness measure ec_zip averages twice the high-SES friend share across low-SES people in a ZIP area, rather than an unscaled 0–1 proportion. Reading ec_zip as a raw share doubles the implied percentage. Keep ec_zip on its published scale when comparing ZIP areas or pairing it with the published standard error ec_se_zip. If you express the underlying friend share on a 0–1 scale, divide ec_zip by two and retain the privacy-noise caveat.

## Worked scenario

- **Question:** What share of friends of low-SES residents in a ZIP area are high-SES, and how does economic connectedness compare across neighboring ZIP areas?
- **Naive agent mistake:** Reads ec_zip directly as a 0–1 proportion, doubling the implied high-SES friend share (social-capital-atlas/ec-scale), while joining unpadded ZIP codes that drop areas with leading zeros (social-capital-atlas/zcta-key) and describing the result as all residents rather than the May 28, 2022 Facebook user sample (social-capital-atlas/analysis-population).
- **Editor's Receipt check:** Editor's Receipt confirms ec_zip is either kept on its published 2x scale alongside ec_se_zip or divided by two with the privacy-noise caveat noted, reports five-character text ZIP/ZCTA join coverage, and states the May 28, 2022 Facebook user sample eligibility.

## Top caveats

### Economic connectedness (ec_zip) is scaled to twice the underlying friend share (`social-capital-atlas/ec-scale`)
- **What happens:** ec_zip averages twice the high-SES friend share across low-SES people in a ZIP area. Reading the published value as an unscaled 0–1 proportion doubles the implied share.
- **What to do:** Use the published scale for comparisons and when pairing with ec_se_zip. Divide by two if expressing the underlying share on a 0–1 scale, and retain the privacy-noise caveat.
- **Source:** https://data.humdata.org/dataset/85ee8e10-0c66-4635-b997-79b6fad44c71/resource/fbe5b0b9-e81c-41c7-a9f2-3ebf8212cf64/download/data_release_readme_31_07_2022_nomatrix.pdf (publisher, retrieved 2026-12-05)

### Primary sample covers active Facebook users aged 25–44, not all residents (`social-capital-atlas/analysis-population`)
- **What happens:** The primary sample includes active U.S. Facebook users aged 25–44 with at least 100 U.S.-based Facebook friends and a residential ZIP as of May 28, 2022. Omitting this eligibility makes estimates read as if they represent all ages and social networks.
- **What to do:** Explicitly describe the sample eligibility criteria and May 28, 2022 reference date whenever generalizing about local residents.
- **Source:** https://data.humdata.org/dataset/85ee8e10-0c66-4635-b997-79b6fad44c71/resource/fbe5b0b9-e81c-41c7-a9f2-3ebf8212cf64/download/data_release_readme_31_07_2022_nomatrix.pdf (publisher, retrieved 2026-12-05)

### ZIP identifiers shorter than five characters silently drop from joins (`social-capital-atlas/zcta-key`)
- **What happens:** The 2022 Atlas ZIP CSV includes identifiers shorter than five characters. Joining unpadded keys or parsing them as integers can silently drop areas from maps and tables.
- **What to do:** Read the ZIP identifier as text, restore it to five characters with leading zeros, and use a ZCTA-compatible join key.
- **Source:** https://socialcapital.org/ (probe, retrieved 2026-12-05)

### Privacy suppression thresholds differ by metric and must not be filled with zero (`social-capital-atlas/thresholds-connectedness`)
- **What happens:** Economic connectedness, exposure, and friending bias are released only for cells with at least 100 low-SES and at least 100 high-SES Facebook users. Filling missing values with zero produces spurious low-connectedness areas.
- **What to do:** Keep missing measures separate from zero and check privacy release rules before comparing geographic coverage across measures.
- **Source:** https://data.humdata.org/dataset/85ee8e10-0c66-4635-b997-79b6fad44c71/resource/fbe5b0b9-e81c-41c7-a9f2-3ebf8212cf64/download/data_release_readme_31_07_2022_nomatrix.pdf (publisher, retrieved 2026-12-05)

### Crosswalk vintage year can overwrite the 2022 Atlas measure year (`social-capital-atlas/crosswalk-date-is-not-measure-date`)
- **What happens:** Urban Institute issue 363 documented a join that replaced the Atlas metric year 2022 with the crosswalk year 2020, turning a geography vintage into a false observation year in a longitudinal file.
- **What to do:** Keep the Atlas measure year and the crosswalk vintage year in distinct fields and verify the output year after joining.
- **Source:** https://api.github.com/repos/UI-Research/mobility-from-poverty/issues/363 (issue, retrieved 2026-12-05)

### Mismatched ZCTA or postal ZIP crosswalks shift or drop city estimates (`social-capital-atlas/city-crosswalk-vintage`)
- **What happens:** The Urban Institute city workflow maps Atlas ZIP measures using a crosswalk from 2010 ZCTAs to 2021 Census Places. Substituting a newer ZCTA vintage or a postal ZIP crosswalk can shift or drop observations.
- **What to do:** Match the crosswalk to both geography vintages before deriving city estimates and measure join coverage explicitly.
- **Source:** https://socialcapital.org/ (code, retrieved 2026-12-05)

## Agent & analyst checklist

- Keep ec_zip on its published scale for comparisons and with ec_se_zip, or divide by two when expressing the underlying high-SES friend share on a 0–1 scale while retaining the privacy-noise caveat.
- Read ZIP, county, and state identifiers as text, pad ZIP keys shorter than five characters to five digits, and verify join coverage against a 2010 ZCTA-compatible crosswalk.
- Preserve suppressed cells as missing rather than zero, and check availability separately for connectedness metrics (at least 100 low-SES and 100 high-SES users) versus volunteering and cohesion metrics (at least 100 users).
- Keep the 2022 Atlas measure year separate from any crosswalk vintage year and verify the output year after every geographic join.
- State the primary sample definition (active U.S. Facebook users aged 25–44 with at least 100 U.S.-based friends and a residential ZIP as of May 28, 2022) when generalizing about residents.

## FAQs

**Q: Why is economic connectedness (ec_zip) in the Social Capital Atlas twice the raw friend share?**
A: Opportunity Insights defines ec_zip as the average of twice the high-SES friend share across low-SES people in a ZIP area. Keep the published scale for comparisons and when using ec_se_zip, or divide by two to report the underlying 0–1 share while retaining the privacy-noise caveat.

**Q: Who is included in the Social Capital Atlas primary sample?**
A: The primary sample consists of active U.S. Facebook users aged 25–44 with at least 100 U.S.-based Facebook friends and a residential ZIP as of May 28, 2022. Reports should state this eligibility rather than describing estimates as representing all ages and social networks.

**Q: Why do some ZIP areas disappear or show missing values when mapping the Social Capital Atlas?**
A: Two issues cause gaps: the 2022 Atlas ZIP CSV includes identifiers shorter than five characters that fail to join unless read as text and padded to five characters, and privacy thresholds withhold connectedness metrics below 100 low-SES and 100 high-SES users (and volunteering, clustering, and support ratios below 100 users). Keep missing cells separate from zero.
