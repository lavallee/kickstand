# Why is my NOAA Storm Events damage total billions of dollars too low?

Take only the newest details file for each year and convert damage endings K, M and B to thousands, millions and billions. The format guide shows only K and M; code that stops there gives $7.1 billion of property damage for 2023 instead of $16.6 billion, because two rows end in B. Do not use the 2024 file for national heat deaths: it has no heat entries from the Phoenix office after June, and the Weather Service prints 529 heat deaths against 250 in the file.

## Checklist

- Compare your total with the published one: Property damage, US, 2023, millions of dollars is 16,628.79 million dollars.
- Compare your total with the published one: Direct weather deaths, US, 2023 is 1,050 deaths.
- Convert K, M and B, and stop with an error if any other ending appears.
- For each data year keep only the file with the latest c date in its name; do not load every file that matches the year.
- Count blanks as unknown and report how many there are next to any damage total.
- Use DEATHS_DIRECT when comparing with published totals, and show DEATHS_INDIRECT as a separate line.
- Start any all-events trend in 1996 or later. For longer trends use one of the three older types alone.

Full dataset guide: https://kickstand.fyi/datasets/noaa-storm-events/
