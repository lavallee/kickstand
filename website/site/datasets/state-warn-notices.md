# State WARN Act Layoff Notices (State Archetype) (`state-warn-notices`) — Planned

- **Status:** Planned (Next Wave (P1))
- **Publisher:** State Workforce Agencies & U.S. Department of Labor ETA (https://www.dol.gov/agencies/eta/layoffs/warn)
- **Domain:** Economy, Jobs & Workplace
- **Geography / Cadence:** facility / rolling
- **Anticipated v1 issue families:** source-and-scope, rows-and-duplicates, parsing-and-types

## Initial caveat lead (unverified)
There is no unified federal WARN dataset—each state publishes its own schema and thresholds (e.g., 50 vs. 100 employees)—and amended or rescinding notices frequently cause naive sums to double-count layoffs.

## Civic questions this dataset answers
- **Journalist:** Which major employers in our state have filed advance notices for mass layoffs or plant closures this quarter?
- **Policy / Nonprofit:** How many displaced workers in our county will need rapid-response retraining and unemployment support over the next 60 days?
- **Everyday / AI User:** Has my company or another major employer in my city announced upcoming layoffs?

## Contribute
Run `python3 scripts/workflow.py prompt state-warn-notices` to generate a spare-AI-credits harvest prompt, or submit a 2-minute caveat at https://kickstand.fyi/contribute/.
License: Guides & data CC BY 4.0 · Code MIT.
