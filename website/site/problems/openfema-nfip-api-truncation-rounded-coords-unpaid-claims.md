# Why OpenFEMA NFIP queries silently truncate at 1,000 rows, misplace properties across counties, and distort payout averages

OpenFEMA's National Flood Insurance Program (NFIP) claims and policies datasets have four traps that silently break flood analyses: API calls return only 1,000 rows by default unless paginated (and FEMA deprecated V2 endpoints in 2026 in favor of V3); latitude and longitude are rounded to 0.1 degrees (~7 miles) for privacy, placing points in the wrong county or flood zone; claims include closed-without-payment rows alongside both amountPaidOn and netPayment columns; and the policies table holds 80M+ historical transactions where one condo contract can insure many units. Use V3 bulk files, group by explicit county/tract codes, sum net payment fields on paid claims, and sum policyCount on active contracts.

## Checklist

- Use OpenFEMA V3 endpoints or full bulk files; never aggregate from an unpaginated API response (which silently caps at 1,000 rows).
- Group by explicit state, countyCode, or censusGeoid (12-char block group FIPS stored as text)—never spatially join 0.1-degree rounded coordinates.
- Sum netBuildingPaymentAmount + netContentsPaymentAmount + netIccPaymentAmount on positive-payout rows for paid averages; never add amountPaidOn fields on top.
- For active policy snapshots, filter policyEffectiveDate <= date < policyTerminationDate, sum policyCount, and exclude cancellation code 03 rewrites.
- Recode elevationDifference = 9999.0 to null, harmonize legacy and two-digit occupancyType codes, and label totals as NFIP-insured only (excluding uninsured and private flood losses).

Full dataset guide: https://kickstand.fyi/datasets/openfema-nfip/
