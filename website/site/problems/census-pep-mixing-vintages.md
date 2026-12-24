# Why Census population change is wrong when you compare two years' files

Use co-est2025-alldata.csv for counties and states and sub-est2025.csv for cities. Each release revises every year back to 2020, so take both years from the same file. Subtract last year's published figure from this year's and New York State gains 135,179 people from 2024 to 2025; within the 2025 file it gained 1,008.

## Checklist

- Compare your total with the published one: US resident population, July 1, 2025 (sum of 3,144 counties) is 341,784,857 people.
- Compare your total with the published one: New York City population, July 1, 2025 is 8,584,629 people.
- Take both ends of any change from the same vintage file. Do not subtract last year's published number from this year's.
- When counties or cities are compared with their state, use the state row inside the county file (SUMLEV 040) until the matching county vintage is out.
- For 2010 to 2019 use the intercensal estimates, then continue with the current vintage from 2020.
- Filter to one SUMLEV: 162 for cities, 061 for towns and townships. To check a full total, keep rows with PRIMGEO_FLAG = 1, which add up exactly to the national figure.
- Measure change since the census from ESTIMATESBASE2020. Leave the 2020 flow columns out of annual comparisons, and label the others as July to June years.

Full dataset guide: https://kickstand.fyi/datasets/census-pep/
