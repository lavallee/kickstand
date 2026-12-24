# Traffic deaths (FARS): use the filled-in alcohol values, not test results alone

- **Dataset:** Fatality Analysis Reporting System (FARS) (`nhtsa-fars`)
- **Publisher:** National Highway Traffic Safety Administration (NHTSA) (https://www.nhtsa.gov/research-data/fatality-analysis-reporting-system-fars)
- **Domain:** transportation safety
- **Cited notes:** 9 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/nhtsa-fars/

## Direct answer

Use the National CSV zip for a final year; 2023 is the newest final file. Most people in it have no alcohol test value. Counting only drivers with a measured result of .08 or more gives 7,424 deaths, while NHTSA's method, which fills in missing values, gives 12,382. Use MIDRVACC.CSV, total each of its ten estimates, average them, and call the result an estimate.

## Get the right file

Download https://static.nhtsa.gov/nhtsa/downloads/FARS/<year>/National/FARS<year>NationalCSV.zip. Inside, accident.csv has one row per fatal crash, person.csv one row per person involved, vehicle.csv one row per vehicle, and MIACC, MIDRVACC and MIPER hold NHTSA's filled-in blood alcohol values. Take the National file for US totals: it covers the 50 states and DC. Puerto Rico is not in it.

- **What went wrong when we tried:** The download listing page on www.nhtsa.gov returned HTTP 403 to a plain download tool, and static.nhtsa.gov does not list its folders (404). The direct zip addresses worked first time. NHTSA's report PDFs arrive with a few stray lines before the PDF header, so some tools do not recognise them until those are removed.
- **Is it the latest?** Read FARS<year>%20Release%20Notes.txt in the year's folder on static.nhtsa.gov. 'Annual file' means preliminary; 'final file' means finished. On 2026-12-24 the newest was 2024, preliminary, and the newest final was 2023. The same address is overwritten when the final file replaces the annual one, so keep your own copy and note the release date.
- **Tested edition:** 2023 Final File (released 2026-04-01), compared with the 2024 Annual Report File (released the same day)
- **One row is:** accident.csv: one row per crash in which someone died. person.csv: one row per person involved, including survivors. vehicle.csv: one row per motor vehicle in transport. (37,769 rows in the file we opened)
- **Reading it:** Latin-1 encoding, one header row, files in a folder inside the zip. Each code column has a ...NAME partner with the label. Unknowns are ordinary-looking numbers: AGE 998/999, HOUR 99, ALC_RES 995-999, LATITUDE 77.7777/88.8888/99.9999, LONGITUD 777.7777/888.8888/999.9999. ALC_RES is in thousandths (80 = .080); MIACC, MIDRVACC and MIPER are in hundredths (8 = .08).
- **File:** https://static.nhtsa.gov/nhtsa/downloads/FARS/2023/National/FARS2023NationalCSV.zip (fetched 2026-12-24, sha256 edde841eb493e55751961b36bac2d1ce8750f601cb8e6e183a525723bb62bab0)
- **File:** https://static.nhtsa.gov/nhtsa/downloads/FARS/2024/National/FARS2024NationalCSV.zip (fetched 2026-12-24, sha256 5112727a8c0dc91ffee27ca05bddb073934f2d192ce4fae997da767dccdbe04f)

## Check your total

- Traffic deaths, 50 states and DC, 2023 (final): 41,025 people from the file; 41,025 published at https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791. Match.
- Deaths in crashes with a driver at or above .08 alcohol, 2023: 12,381.6 people from the file; 12,382 published at https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791. Within 0.5%. NHTSA rounds the average of the ten estimates; ours is 12,381.6 before rounding.
- Speeding-related deaths, 2023: 11,913 people from the file; 11,913 published at https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791. Match.

## Questions it can answer

- How many people died in traffic crashes, by state, county or month? accident.csv: sum FATALS grouped by STATE, COUNTY or MONTH. Count rows only if you want crashes.
- How many pedestrians or cyclists were killed? person.csv: INJ_SEV = 4 (killed), with PER_TYP = 5 for pedestrians, or 6 and 7 for cyclists.
- How many deaths involved a drunk driver? MIDRVACC.CSV joined to accident.csv on ST_CASE. For each of A1 to A10, sum FATALS where the value is 8 or more, then average the ten totals.
- How many deaths involved speeding? vehicle.csv: find ST_CASE values where any vehicle has SPEEDREL 2, 3, 4 or 5, then sum FATALS once per crash.

## What it cannot answer

- How dangerous is this road or city overall, including injuries? Only crashes with a death are here. The survivors listed are people who were in a fatal crash. Use instead: The state's crash database, or NHTSA's Crash Report Sampling System for national injury estimates
- How many people died in any vehicle incident, including driveways, parking lots and later deaths? FARS needs a road open to the public and a death within 30 days. Use instead: CDC WONDER death certificate data; NHTSA's Non-Traffic Surveillance program for off-road incidents
- What was the final US death toll for 2024? The 2024 file opened here is the preliminary annual file. Use instead: The 2024 Final File once NHTSA releases it

## What we did not check

- Only the national CSV files for 2023 and 2024 were opened. Codes and columns change between years; earlier files were not checked.
- The 2023 Annual Report File has been overwritten at its address, so its 40,901 deaths come from NHTSA's report, not from a file we opened.
- The Puerto Rico file was not downloaded.
- Drug test results, race and vehicle decoding files were not examined.
- Why so many alcohol results and Hispanic-origin codes are missing in the 2024 annual file was not investigated, nor whether the final file will fill them.

## Worked scenario

- **Question:** How many people were killed in drunk-driving crashes?
- **Easy mistake:** Count deaths only where a driver's measured result was .08 or more and you get 7,424; NHTSA's method gives 12,381.6, which it prints as 12,382.
- **What to do:** Use MIDRVACC.CSV, compute the total for each of A1 to A10, and average the ten. Say the result is an estimate.

## Top caveats

### Test results alone miss about 4 in 10 drunk-driving deaths (`nhtsa-fars-02`)
- **What happens:** Count deaths only where a driver's measured result was .08 or more and you get 7,424; NHTSA's method gives 12,381.6, which it prints as 12,382.
- **What to do:** Use MIDRVACC.CSV, compute the total for each of A1 to A10, and average the ten. Say the result is an estimate.
- **Source:** https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791 (publisher, retrieved 2026-12-24)

### Joining crashes to vehicles repeats the death count (`nhtsa-fars-01`)
- **What happens:** Sum FATALS after joining crashes to vehicles and you get 64,946 deaths; the correct figure is 41,025.
- **What to do:** Sum FATALS from accident.csv before joining, or count person.csv rows with INJ_SEV = 4.
- **Source:** https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813794 (publisher, retrieved 2026-12-24)

### The alcohol limit is 8 in one file and 80 in another (`nhtsa-fars-03`)
- **What happens:** Apply the legal limit as 0.08, as the manual implies, and you get 14,520.5 deaths; with the limit as 8 you get 12,381.6.
- **What to do:** Test A1 to A10 against 8, not 0.08. ALC_RES in person.csv uses a third scale, thousandths, where .08 is 80.
- **Source:** https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813794 (publisher, retrieved 2026-12-24)

### The newest year is preliminary and has more blanks (`nhtsa-fars-04`)
- **What happens:** Compare measured drunk-driver deaths across the two files and they fall 12.4%; with NHTSA's method the fall is 3.9%.
- **What to do:** Compare fields across years only after checking the unknown share in each. For alcohol use the filled-in files, and hold off on Hispanic-origin trends until the final file.
- **Source:** https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791 (publisher, retrieved 2026-12-24)

### Speeding deaths include people outside the speeding vehicle (`nhtsa-fars-05`)
- **What happens:** Sum DEATHS on the speeding vehicles and you get 9,247; the figure NHTSA publishes, 11,913, counts everyone killed in those crashes.
- **What to do:** Collect the ST_CASE values with SPEEDREL 2 to 5 in any vehicle, then sum crash-level FATALS once each.
- **Source:** https://crashstats.nhtsa.dot.gov/Api/Public/ViewPublication/813791 (publisher, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Traffic deaths, 50 states and DC, 2023 (final) is 41,025 people.
- Compare your total with the published one: Deaths in crashes with a driver at or above .08 alcohol, 2023 is 12,382 people.
- Use MIDRVACC.CSV, compute the total for each of A1 to A10, and average the ten. Say the result is an estimate.
- Sum FATALS from accident.csv before joining, or count person.csv rows with INJ_SEV = 4.
- Test A1 to A10 against 8, not 0.08. ALC_RES in person.csv uses a third scale, thousandths, where .08 is 80.
- Compare fields across years only after checking the unknown share in each. For alcohol use the filled-in files, and hold off on Hispanic-origin trends until the final file.
- Collect the ST_CASE values with SPEEDREL 2 to 5 in any vehicle, then sum crash-level FATALS once each.

## FAQs

**Q: How dangerous is this road or city overall, including injuries?**
A: Only crashes with a death are here. The survivors listed are people who were in a fatal crash. Use instead: The state's crash database, or NHTSA's Crash Report Sampling System for national injury estimates

**Q: How many people died in any vehicle incident, including driveways, parking lots and later deaths?**
A: FARS needs a road open to the public and a death within 30 days. Use instead: CDC WONDER death certificate data; NHTSA's Non-Traffic Surveillance program for off-road incidents

**Q: What was the final US death toll for 2024?**
A: The 2024 file opened here is the preliminary annual file. Use instead: The 2024 Final File once NHTSA releases it
