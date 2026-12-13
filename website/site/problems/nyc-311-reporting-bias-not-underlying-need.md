# Why NYC 311 request counts don't measure underlying neighborhood need

NYC 311 Service Requests, published by the City of New York, records agency-directed service requests that residents choose to file, not underlying neighborhood need or all 311 inquiries. Research on heating issues shows that the likelihood of reporting to 311 varies across areas, so raw request volume can differ from underlying need. To avoid misleading neighborhood comparisons, label counts as agency-directed service requests, qualify area comparisons with independently measured reporting propensity where available, and fetch both the live view and the separate 2010–2019 archive for full historical series.

## Checklist

- Label all totals as agency-directed service requests and qualify geographic comparisons for reporting propensity rather than equating request volume with underlying need.
- Fetch both the live view and the separate 2010–2019 archive whenever building a historical series starting in 2010.
- Push time and category filters to the server, paginate past the 1,000-row default limit with explicit ordering by created_date and unique_key, and verify distinct unique_key counts.
- Distinguish administrative workflow timestamps from physical outcomes: label closed_date as agency closure, due_date as an internal SLA update target, and inspect resolution_description for planned future steps.
- Save the query and response hash for reproducibility because the dataset updates daily, and retain unseen categories and missing optional descriptors instead of dropping rows.

Full dataset guide: https://kickstand.fyi/datasets/nyc-311/
