# Airline on-time data: two similar tables credit flights to different airlines

- **Dataset:** Airline On-Time Performance (`bts-ontime`)
- **Publisher:** Bureau of Transportation Statistics (BTS), US Department of Transportation (https://www.transtats.bts.gov/Tables.asp?QO_VQ=EFD&QO_anzr=Nv4yv0r%FDb0-gvzr%FDcr4s14zn0pr%FDQn6n&QO_fu146_anzr=b0-gvzr)
- **Domain:** aviation
- **Cited notes:** 7 (5 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/bts-ontime/

## Direct answer

For questions about the airline on the ticket, use the marketing-carrier table. The reporting-carrier table credits each flight to the airline that flew it and leaves out some regional partners. In October 2026 it shows 91,166 American Airlines flights; the marketing table shows 184,717. Do not add the two tables together, because the same flights are in both.

## Get the right file

Each month is one zip. Reporting-carrier table: https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_<year>_<month>.zip, month without a leading zero. It lists flights by the airline that flew them, for the larger airlines only. Marketing-carrier table: https://transtats.bts.gov/PREZIP/On_Time_Marketing_Carrier_On_Time_Performance_Beginning_January_2018_<year>_<month>.zip. It lists flights by the brand that sold them and includes more regional partners. Pick one; do not add them together, because the same flights are in both.

- **What went wrong when we tried:** The direct zip addresses worked. Asking for a month not yet released returns HTTP 404 with a 108 KB web page, which a script will save under the .zip name. www.bts.gov and www.transportation.gov, which hold the press releases and the Air Travel Consumer Report, returned 403 to a plain download tool.
- **Is it the latest?** Open https://www.transtats.bts.gov/ot_delay/OT_DelayCause1.asp: the heading names the newest month (October 2026 on 2026-12-24). The files carry no preliminary flag; we did not check whether past months are revised.
- **Tested edition:** October 2026, reporting-carrier and marketing-carrier files
- **One row is:** One row per scheduled domestic flight, including cancelled and diverted ones. The row count given is the reporting-carrier table. (623,037 rows in the file we opened)
- **Reading it:** CSV inside the zip, one header row, ending in a comma that creates an empty last column. Clock times are local hhmm; read them as text to keep leading zeros. Delay fields are blank, not zero, for cancelled and diverted flights. In the marketing file the header 'Operating_Airline ' ends in a space.
- **File:** https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2026_10.zip (fetched 2026-12-24, sha256 7f876bd9087b402e9cb16cc9d91cca9a87f5b9f521ca60631512342e043b8b7a)
- **File:** https://transtats.bts.gov/PREZIP/On_Time_Marketing_Carrier_On_Time_Performance_Beginning_January_2018_2026_10.zip (fetched 2026-12-24, sha256 d517456a856e7fa7851cca0bed8ff91e4a9d8fb7fdc750dbc498c60b1f128f98)

## Check your total

- Scheduled flights by reporting airlines, October 2026: 623,037 flights from the file; 623,037 published at https://www.transtats.bts.gov/HomeDrillChart_Month.asp?5ry_lrn4=FDFJ&N44_Qry=E&5ry_Pn44vr4=DDD&5ry_Nv42146=DDD&heY_fryrp6lrn4=FDFJ&heY_fryrp6Z106u=ED. Match.
- Percent of flights on time, reporting airlines, October 2026: 79.46 percent from the file; 79.46 published at https://www.transtats.bts.gov/HomeDrillChart_Month.asp?5ry_lrn4=FDFJ&N44_Qry=E&5ry_Pn44vr4=DDD&5ry_Nv42146=DDD&heY_fryrp6lrn4=FDFJ&heY_fryrp6Z106u=ED. Match.
- Percent of flights on time, marketing airlines, October 2026: 79.8 percent from the file; 79.8 published at https://www.transtats.bts.gov/ot_delay/OT_DelayCause1.asp. Match.

## Questions it can answer

- What share of flights arrived on time last month? Count ArrDel15 = 0 and divide by all rows. On time means less than 15 minutes late.
- Which airline cancels the most? Sum Cancelled divided by rows, by Marketing_Airline_Network in the marketing table (the brand on the ticket) or by Reporting_Airline in the reporting table (who flew it).
- How bad are delays at my airport? Filter OriginAirportID for departures (DepDelay, DepDel15) or DestAirportID for arrivals (ArrDelay, ArrDel15).

## What it cannot answer

- How do international flights or foreign airlines perform? Only domestic flights by the large US airlines are collected. Use instead: The foreign aviation authority or airport concerned
- How many passengers were delayed? Rows are flights. There are no seat or passenger counts. Use instead: BTS T-100 segment data for monthly passengers by route and airline
- How has the number of US flights changed since 1987? The set of airlines that report changes from year to year. Use instead: BTS T-100 segment data

## What we did not check

- Only October 2026 was opened, a month with few cancellations. Column names in older files were not checked.
- The rule deciding which airlines must report was not confirmed: the pages describing it refused our tool.
- The Air Travel Consumer Report could not be opened, so our figures are checked against BTS web tables only.
- Whether BTS revises months after release was not checked.

## Worked scenario

- **Question:** Which airline had the most flights, delays or cancellations last month?
- **Easy mistake:** Filter AA in the reporting table and you get 91,166 flights; American sold 184,717, counting its regional partners.
- **What to do:** Use the marketing table for questions about the airline on the ticket, and the reporting table for who operated the aircraft or for history before 2018.

## Top caveats

### One table counts who flew, the other who sold the ticket (`bts-ontime-01`)
- **What happens:** Filter AA in the reporting table and you get 91,166 flights; American sold 184,717, counting its regional partners.
- **What to do:** Use the marketing table for questions about the airline on the ticket, and the reporting table for who operated the aircraft or for history before 2018.
- **Source:** https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGK&QO_fu146_anzr=b0-gvzr (publisher, retrieved 2026-12-24)

### The reporting table leaves out six regional airlines (`bts-ontime-02`)
- **What happens:** Count rows in the reporting table and you get 623,037 flights; the marketing table has 686,950.
- **What to do:** Use the marketing table for domestic totals, and call even that 'flights by reporting airlines and their partners', not all US flights.
- **Source:** https://www.transtats.bts.gov/ot_delay/OT_DelayCause1.asp (publisher, retrieved 2026-12-24)

### Cancelled flights count against the on-time rate (`bts-ontime-03`)
- **What happens:** Average ArrDel15 with blanks dropped and you get 79.99% on time; the published way gives 79.46%.
- **What to do:** Divide ArrDel15 = 0 by all rows, not by the rows where ArrDel15 is filled in.
- **Source:** https://www.transtats.bts.gov/HomeDrillChart_Month.asp?5ry_lrn4=FDFJ&N44_Qry=E&5ry_Pn44vr4=DDD&5ry_Nv42146=DDD&heY_fryrp6lrn4=FDFJ&heY_fryrp6Z106u=ED (publisher, retrieved 2026-12-24)

### Two delay columns give very different averages (`bts-ontime-04`)
- **What happens:** Average ArrDelayMinutes and flights look 14.36 minutes late on average; against the schedule, with early arrivals counted, it is 4.63.
- **What to do:** Use ArrDelay for how arrivals compare with the schedule. If you use ArrDelayMinutes, say early arrivals were counted as zero. For how long a late flight runs, average only flights with ArrDel15 = 1.
- **Source:** https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGJ&QO_fu146_anzr=b0-gvzr (publisher, retrieved 2026-12-24)

### Diverted flights have a blank arrival delay (`bts-ontime-05`)
- **What happens:** Count ArrDelay of 180 or more and you get 6,998 flights; including diverted flights that arrived, it is 7,542.
- **What to do:** For long delays, fill ArrDelay from DivArrDelay where DivReachedDest = 1.
- **Source:** https://www.transtats.bts.gov/DL_SelectFields.aspx?gnoyr_VQ=FGJ&QO_fu146_anzr=b0-gvzr (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Scheduled flights by reporting airlines, October 2026 is 623,037 flights.
- Compare your total with the published one: Percent of flights on time, reporting airlines, October 2026 is 79.46 percent.
- Use the marketing table for questions about the airline on the ticket, and the reporting table for who operated the aircraft or for history before 2018.
- Use the marketing table for domestic totals, and call even that 'flights by reporting airlines and their partners', not all US flights.
- Divide ArrDel15 = 0 by all rows, not by the rows where ArrDel15 is filled in.
- Use ArrDelay for how arrivals compare with the schedule. If you use ArrDelayMinutes, say early arrivals were counted as zero. For how long a late flight runs, average only flights with ArrDel15 = 1.
- For long delays, fill ArrDelay from DivArrDelay where DivReachedDest = 1.

## FAQs

**Q: How do international flights or foreign airlines perform?**
A: Only domestic flights by the large US airlines are collected. Use instead: The foreign aviation authority or airport concerned

**Q: How many passengers were delayed?**
A: Rows are flights. There are no seat or passenger counts. Use instead: BTS T-100 segment data for monthly passengers by route and airline

**Q: How has the number of US flights changed since 1987?**
A: The set of airlines that report changes from year to year. Use instead: BTS T-100 segment data
