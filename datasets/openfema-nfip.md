# OpenFEMA NFIP: 1,000-row API truncation, rounded coordinates, V2 deprecation, and unpaid claims

- **Dataset:** OpenFEMA NFIP Redacted Claims & Policies (`openfema-nfip`)
- **Publisher:** FEMA (https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3)
- **Domain:** Disasters & Climate
- **Verified public items:** 14
- **Canonical URL:** https://kickstand.fyi/datasets/openfema-nfip/

## Direct answer

OpenFEMA's National Flood Insurance Program (NFIP) claims and policies datasets have four traps that silently break flood analyses: API calls return only 1,000 rows by default unless paginated (and FEMA deprecated V2 endpoints in 2026 in favor of V3); latitude and longitude are rounded to 0.1 degrees (~7 miles) for privacy, placing points in the wrong county or flood zone; claims include closed-without-payment rows alongside both amountPaidOn and netPayment columns; and the policies table holds 80M+ historical transactions where one condo contract can insure many units. Use V3 bulk files, group by explicit county/tract codes, sum net payment fields on paid claims, and sum policyCount on active contracts.

## Worked scenario

- **Question:** A local newsroom asks: 'How many flood claims were paid in our coastal county over the past decade, and what was the average payout outside the 100-year flood zone?'
- **Naive agent mistake:** An unguided agent calls the OpenFEMA API without pagination (getting only 1,000 rows), spatially joins rounded lat/lon coordinates to county polygons, averages `amountPaidOnBuildingClaim` across all rows including closed-without-payment claims, and omits contents and ICC payouts.
- **Editor's Receipt check:** The show-your-work check flags openfema-nfip-03, openfema-nfip-04, openfema-nfip-06, and openfema-nfip-07: pull the V3 bulk file, filter by `countyCode`, sum `netBuildingPaymentAmount + netContentsPaymentAmount + netIccPaymentAmount` across paid claims only, and distinguish `ratedFloodZone` from `floodZoneCurrent`.

## Top verified traps

### OpenFEMA API silently defaults to 1,000 rows (`openfema-nfip-03`)
- **What happens:** API requests return only 1,000 records when $top is omitted (capped at 10,000 per call) and report metadata count as 0 unless $count is requested, silently truncating multi-million-row datasets.
- **What to do:** Request $count and paginate with $top=10000/$skip for small slices, or download OpenFEMA full-dataset bulk files for statewide or multi-year totals.
- **Source:** https://www.fema.gov/about/openfema/api/getting-started (publisher, retrieved 2026-12-17)

### FEMA deprecated V2 NFIP endpoints in favor of V3 (`openfema-nfip-02`)
- **What happens:** FEMA froze NFIP Claims and Policies V2 data on June 1, 2026 and scheduled V2 endpoint removal in October 2026, replacing them with V3 (`NfipClaims`, `NfipPolicies`) and renamed fields like `ratedFloodZone`.
- **What to do:** Use the V3 endpoints and schema, map renamed columns explicitly, and do not splice V2 and V3 extracts into one series.
- **Source:** https://www.fema.gov/about/openfema/changelog (publisher, retrieved 2026-12-17)

### Coordinates are rounded to 0.1 degrees (~7 miles) (`openfema-nfip-04`)
- **What happens:** To protect policyholder privacy, FEMA rounds latitude and longitude to one decimal place, so points routinely land in neighboring counties, states, or wrong flood zones.
- **What to do:** Aggregate by FEMA's explicit state, countyCode, censusTract, or reportedZipCode columns instead of spatially joining coordinates.
- **Source:** https://agents.floodsmart.gov/flood-maps-and-data/faqs-about-nfip-data (publisher, retrieved 2026-12-17)

### Claims include closed-without-payment and error rows (`openfema-nfip-06`)
- **What happens:** Every filed claim appears as a row—including claims below deductible or error-delete codes (98, 99)—so averaging across all rows drags down average payouts.
- **What to do:** Filter to rows with positive combined net payment (building + contents + ICC) for paid-claim counts and averages, and report unpaid claims separately.
- **Source:** https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3 (publisher, retrieved 2026-12-17)

### Policies table holds 80M+ transactions, not one row per active policy (`openfema-nfip-08`)
- **What happens:** Counting raw policy rows double-counts renewals, undercounts multi-unit condo policies (RCBAP), and misreads cancel-and-rewrite code 03 as lost coverage.
- **What to do:** Filter `policyEffectiveDate <= date < policyTerminationDate`, sum `policyCount` for insured units, and exclude code 03 rewrites from policy-drop counts.
- **Source:** https://www.fema.gov/openfema-data-page/nfip-redacted-policies-v3 (publisher, retrieved 2026-12-17)

### Risk Rating 2.0 (April 2023) changed pricing and occupancy codes (`openfema-nfip-10`)
- **What happens:** Risk Rating 2.0 overhauled NFIP pricing and introduced two-digit `occupancyType` codes (11, 14, 16) alongside legacy code 1, so filtering only legacy code 1 drops newer single-family policies.
- **What to do:** Split trend analyses at April 1, 2023 and harmonize legacy and two-digit occupancy codes before tracking residential policy counts.
- **Source:** https://www.fema.gov/flood-insurance/risk-rating (publisher, retrieved 2026-12-17)

## Agent & analyst checklist

- Use OpenFEMA V3 endpoints or full bulk files; never aggregate from an unpaginated API response (which silently caps at 1,000 rows).
- Group by explicit state, countyCode, or censusGeoid (12-char block group FIPS stored as text)—never spatially join 0.1-degree rounded coordinates.
- Sum netBuildingPaymentAmount + netContentsPaymentAmount + netIccPaymentAmount on positive-payout rows for paid averages; never add amountPaidOn fields on top.
- For active policy snapshots, filter policyEffectiveDate <= date < policyTerminationDate, sum policyCount, and exclude cancellation code 03 rewrites.
- Recode elevationDifference = 9999.0 to null, harmonize legacy and two-digit occupancyType codes, and label totals as NFIP-insured only (excluding uninsured and private flood losses).

## FAQs

**Q: Do OpenFEMA NFIP claims measure total flood damage in a county?**
A: No. OpenFEMA covers only National Flood Insurance Program policies and claims (including Write Your Own insurers). Uninsured flood damage and private flood insurance policies are excluded.

**Q: Why are some NFIP claim payment amounts negative?**
A: Negative values in `amountPaidOnBuildingClaim` or `amountPaidOnContentsClaim` can reflect uncashed checks that had to be reissued. Keep the signs when summing payment activity, or use the `net...PaymentAmount` fields for net payouts.

**Q: What is the difference between `ratedFloodZone` and `floodZoneCurrent`?**
A: `ratedFloodZone` records the Flood Insurance Rate Map (FIRM) zone used to rate the policy, whereas `floodZoneCurrent` reflects the current map—which may differ from the map in effect on a historical loss date.
