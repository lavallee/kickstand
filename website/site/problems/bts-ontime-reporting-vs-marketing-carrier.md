# Why BTS on-time data shows half as many American Airlines flights as expected

For questions about the airline on the ticket, use the marketing-carrier table. The reporting-carrier table credits each flight to the airline that flew it and leaves out some regional partners. In October 2026 it shows 91,166 American Airlines flights; the marketing table shows 184,717. Do not add the two tables together, because the same flights are in both.

## Checklist

- Compare your total with the published one: Scheduled flights by reporting airlines, October 2026 is 623,037 flights.
- Compare your total with the published one: Percent of flights on time, reporting airlines, October 2026 is 79.46 percent.
- Use the marketing table for questions about the airline on the ticket, and the reporting table for who operated the aircraft or for history before 2018.
- Use the marketing table for domestic totals, and call even that 'flights by reporting airlines and their partners', not all US flights.
- Divide ArrDel15 = 0 by all rows, not by the rows where ArrDel15 is filled in.
- Use ArrDelay for how arrivals compare with the schedule. If you use ArrDelayMinutes, say early arrivals were counted as zero. For how long a late flight runs, average only flights with ArrDel15 = 1.
- For long delays, fill ArrDelay from DivArrDelay where DivReachedDest = 1.

Full dataset guide: https://kickstand.fyi/datasets/bts-ontime/
