# Why public HMDA files omit credit scores and underwriting results—and how that affects disparity analysis

Public Home Mortgage Disclosure Act (HMDA) loan-level files published by the Consumer Financial Protection Bureau / FFIEC are modified for consumer privacy and exclude both the credit score used in the decision and the automated underwriting result. Because those fields are omitted, a public-only model cannot directly control for credit scores or reproduce underwriting outputs. When analyzing mortgage disparities with public HMDA records, disclose the omitted credit-score predictor explicitly and separate observed loan actions from unobserved underwriting decisions.

## Checklist

- Record whether the extract came from the static Data Browser or the Dynamic National Loan-Level Dataset, along with the release edition and activity year.
- Disclose that public HMDA files exclude credit scores and automated underwriting results whenever reporting approval or denial disparities.
- Use denied applications—not total reason mentions—as the denominator for denial-reason rates, and note that lenders can submit up to four reasons per application.
- Parse debt-to-income values, loan amounts, property values, and age groups using the year's HMDA codebook rather than treating coarsened bins as exact figures.
- Verify file-year-specific delimiters, header rows, and null-string handling before importing historical Loan/Application Register (LAR) files.

Full dataset guide: https://kickstand.fyi/datasets/hmda/
