# Why College Scorecard totals come out twice as large as they should

Use the Most Recent Institution-Level Data file for colleges and the field-of-study file for majors. Earnings are calculated for a whole college and copied to every campus that shares its six-digit OPEID. Add up bachelor's nursing graduates over every row and you get 385,561; count each college once and you get 175,078. Keep one row per OPEID6, program and credential before you add or average.

## Checklist

- Compare your total with the published one: Median change from four-year to five-year median earnings, across institutions with both is 1,187 dollars.
- Compare your total with the published one: Institutions with both a four-year and a five-year median earnings figure is 3,929 institutions (six-digit OPEID).
- Before summing or averaging any EARN_ or DEBT_ column, keep one row per OPEID6, CIPCODE and CREDLEV. For a national figure use the _NAT columns where they are filled.
- Count or average earnings by OPEID6, not by UNITID, and never rank campuses of one college against each other on earnings.
- For current earnings use the Most-Recent-Cohorts files. For a time series, check the cohort map sheet of the dictionary for which yearly file holds each column.
- Treat PS and NA as separate missing codes, and update any script written before May 2024. Pandas turns NA into a blank by default but leaves PS as text.
- When describing coverage, weight by graduates (IPEDSCOUNT2) as well as counting programs, and say that small programs are the ones missing.

Full dataset guide: https://kickstand.fyi/datasets/ed-college-scorecard/
