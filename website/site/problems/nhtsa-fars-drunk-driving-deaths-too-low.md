# Why a FARS count of drunk-driving deaths is lower than the NHTSA figure

Use the National CSV zip for a final year; 2023 is the newest final file. Most people in it have no alcohol test value. Counting only drivers with a measured result of .08 or more gives 7,424 deaths, while NHTSA's method, which fills in missing values, gives 12,382. Use MIDRVACC.CSV, total each of its ten estimates, average them, and call the result an estimate.

## Checklist

- Compare your total with the published one: Traffic deaths, 50 states and DC, 2023 (final) is 41,025 people.
- Compare your total with the published one: Deaths in crashes with a driver at or above .08 alcohol, 2023 is 12,382 people.
- Use MIDRVACC.CSV, compute the total for each of A1 to A10, and average the ten. Say the result is an estimate.
- Sum FATALS from accident.csv before joining, or count person.csv rows with INJ_SEV = 4.
- Test A1 to A10 against 8, not 0.08. ALC_RES in person.csv uses a third scale, thousandths, where .08 is 80.
- Compare fields across years only after checking the unknown share in each. For alcohol use the filled-in files, and hold off on Hispanic-origin trends until the final file.
- Collect the ST_CASE values with SPEEDREL 2 to 5 in any vehicle, then sum crash-level FATALS once each.

Full dataset guide: https://kickstand.fyi/datasets/nhtsa-fars/
