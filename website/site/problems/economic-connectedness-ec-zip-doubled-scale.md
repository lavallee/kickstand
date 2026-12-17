# Why Social Capital Atlas economic connectedness (ec_zip) is twice the raw friend share

In the Social Capital Atlas published by Opportunity Insights, the economic connectedness measure ec_zip averages twice the high-SES friend share across low-SES people in a ZIP area, rather than an unscaled 0–1 proportion. Reading ec_zip as a raw share doubles the implied percentage. Keep ec_zip on its published scale when comparing ZIP areas or pairing it with the published standard error ec_se_zip. If you express the underlying friend share on a 0–1 scale, divide ec_zip by two and retain the privacy-noise caveat.

## Checklist

- Keep ec_zip on its published scale for comparisons and with ec_se_zip, or divide by two when expressing the underlying high-SES friend share on a 0–1 scale while retaining the privacy-noise caveat.
- Read ZIP, county, and state identifiers as text, pad ZIP keys shorter than five characters to five digits, and verify join coverage against a 2010 ZCTA-compatible crosswalk.
- Preserve suppressed cells as missing rather than zero, and check availability separately for connectedness metrics (at least 100 low-SES and 100 high-SES users) versus volunteering and cohesion metrics (at least 100 users).
- Keep the 2022 Atlas measure year separate from any crosswalk vintage year and verify the output year after every geographic join.
- State the primary sample definition (active U.S. Facebook users aged 25–44 with at least 100 U.S.-based friends and a residential ZIP as of May 28, 2022) when generalizing about residents.

Full dataset guide: https://kickstand.fyi/datasets/social-capital-atlas/
