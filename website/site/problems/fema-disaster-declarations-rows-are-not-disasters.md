# Why does the FEMA disaster file show so many disasters in one year?

Download the full version 2 CSV, filter declarationType to DR for major disasters, and count distinct disasterNumber. Each row is one declaration in one county or other area, so counting rows gives 1,369 major disasters for 2024 when there were 100. To find disasters that opened help for individuals, check both ihProgramDeclared and iaProgramDeclared: the second is never set after January 2008.

## Checklist

- Compare your total with the published one: COVID-19 major disaster declarations as of March 25, 2021 is 58 declarations.
- Compare your total with the published one: Major disaster declarations per fiscal year, average for 2015-2024 is 63 declarations per year.
- Count distinct disasterNumber. Count rows only when the question is about county designations.
- Treat a disaster as opened for individual help when either flag is 1.
- Download the CSV. If you must use the API, ask for $count=true, page with $skip and $top, and compare your rows with the count.
- Show 2020 with and without incidentType='Biological', and say which one you use.
- Filter declarationType='DR' for "disasters", or name all the types you include.

Full dataset guide: https://kickstand.fyi/datasets/fema-disaster-declarations/
