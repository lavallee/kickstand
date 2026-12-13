# FFIEC HMDA: missing credit scores, coarsened ratios, and overlapping denial reasons

- **Dataset:** FFIEC Home Mortgage Disclosure Act (HMDA) (`hmda`)
- **Publisher:** Consumer Financial Protection Bureau / FFIEC (https://ffiec.cfpb.gov/)
- **Domain:** Housing & Lending
- **Verified public items:** 31
- **Canonical URL:** https://kickstand.fyi/datasets/hmda/

## Direct answer

Public Home Mortgage Disclosure Act (HMDA) loan-level files published by the Consumer Financial Protection Bureau / FFIEC are modified for consumer privacy and exclude both the credit score used in the decision and the automated underwriting result. Because those fields are omitted, a public-only model cannot directly control for credit scores or reproduce underwriting outputs. When analyzing mortgage disparities with public HMDA records, disclose the omitted credit-score predictor explicitly and separate observed loan actions from unobserved underwriting decisions.

## Worked scenario

- **Question:** In our Ohio county, do mortgage lenders deny Black and Hispanic applicants at higher rates than white applicants with the same income?
- **Naive agent mistake:** An unguided agent groups public HMDA rows by applicant income and race, finds a higher denial rate for one group, and concludes that equally qualified borrowers faced unequal underwriting decisions—missing that public HMDA files exclude the credit score used in the decision (hmda-08).
- **Editor's Receipt check:** Editor's Receipt notes that Consumer Financial Protection Bureau / FFIEC public HMDA files exclude the credit score used in the lending decision (hmda-08), so a public-only model cannot directly control for credit score and any published disparity must disclose that omitted predictor.

## Top verified traps

### Credit scores are excluded from public files (`hmda-08`)
- **What happens:** The public HMDA file omits the credit score used in the lending decision. As a result, a public-only model cannot directly control for that score when comparing approval or denial rates.
- **What to do:** Explicitly disclose the omitted credit-score predictor whenever you interpret lending disparities from public HMDA data.
- **Source:** https://files.consumerfinance.gov/f/documents/HMDA_Data_Disclosure_Policy_Guidance.Executive_Summary.FINAL.12212018.pdf (publisher, retrieved 2026-12-05)

### Automated underwriting results are omitted from disclosure (`hmda-09`)
- **What happens:** CFPB excludes the automated underwriting system result from public loan-level releases. A public model cannot reproduce lenders' underwriting outputs from this dataset.
- **What to do:** Keep observed loan actions strictly separate from unobserved underwriting results in your analysis and reporting.
- **Source:** https://files.consumerfinance.gov/f/documents/HMDA_Data_Disclosure_Policy_Guidance.Executive_Summary.FINAL.12212018.pdf (publisher, retrieved 2026-12-05)

### Multiple denial reasons per application inflate counts (`hmda-22`)
- **What happens:** Minneapolis Fed researchers report that lenders can submit up to four denial reasons for a single application. Summing reason-category counts can therefore exceed the total number of denied applications.
- **What to do:** Use denied applications—not reason mentions—as the denominator for per-application rates, and state clearly that denial reasons can overlap.
- **Source:** https://www.minneapolisfed.org/article/2024/lender-reported-reasons-for-mortgage-denials-dont-explain-racial-disparities (community, retrieved 2026-12-05)

### Debt-to-income values are coarsened into ranges (`hmda-14`)
- **What happens:** CFPB reduces the precision of most reported debt-to-income values in public files. Treating all published values as exact percentages can distort statistical models and thresholds.
- **What to do:** Parse both ranges and exact values according to the applicable HMDA codebook before running numeric calculations.
- **Source:** https://files.consumerfinance.gov/f/documents/HMDA_Data_Disclosure_Policy_Guidance.Executive_Summary.FINAL.12212018.pdf (publisher, retrieved 2026-12-05)

### Coarsened property values distort derived loan-to-value ratios (`hmda-16`)
- **What happens:** CFPB coarsens most publicly released property values for consumer privacy. Calculating a loan-to-value ratio directly from public loan and property amounts inherits that rounding.
- **What to do:** Use the publisher's documented ratio field instead of recomputing loan-to-value from coarsened public dollar amounts whenever it fits your question.
- **Source:** https://files.consumerfinance.gov/f/documents/HMDA_Data_Disclosure_Policy_Guidance.Executive_Summary.FINAL.12212018.pdf (publisher, retrieved 2026-12-05)

### Static Data Browser and Dynamic files version differently (`hmda-24`)
- **What happens:** CFPB's guide distinguishes static Data Browser extracts from the Dynamic National Loan-Level Dataset. Comparing a filtered static query against a dynamic delivery can produce different counts because their versioning behavior differs.
- **What to do:** Record the exact HMDA product and edition you downloaded before comparing numbers across analyses or releases.
- **Source:** https://files.consumerfinance.gov/f/documents/cfpb_beginners-guide-accessing-using-hmda-data_guide_2022-06.pdf (publisher, retrieved 2026-12-05)

## Agent & analyst checklist

- Record whether the extract came from the static Data Browser or the Dynamic National Loan-Level Dataset, along with the release edition and activity year.
- Disclose that public HMDA files exclude credit scores and automated underwriting results whenever reporting approval or denial disparities.
- Use denied applications—not total reason mentions—as the denominator for denial-reason rates, and note that lenders can submit up to four reasons per application.
- Parse debt-to-income values, loan amounts, property values, and age groups using the year's HMDA codebook rather than treating coarsened bins as exact figures.
- Verify file-year-specific delimiters, header rows, and null-string handling before importing historical Loan/Application Register (LAR) files.

## FAQs

**Q: Does public HMDA data include applicant credit scores or automated underwriting results?**
A: No. Under Consumer Financial Protection Bureau / FFIEC privacy modification rules, public HMDA loan-level files exclude both the credit score used in the lending decision and the automated underwriting result, even though applicant income is disclosed without privacy modification. Public-only analyses cannot directly control for credit scores and must disclose that omitted predictor.

**Q: Why do HMDA mortgage denial reason counts add up to more than the number of denied applications?**
A: Lenders can submit up to four structured denial reasons for a single mortgage application, while free-form text explanations are excluded from public files. Because reasons overlap, summing reason categories can exceed total denied applications; use denied applications as the denominator for per-application rates and note that reasons can overlap.

**Q: Can public HMDA files be used to track loan processing times or link records by property address?**
A: No. Public HMDA Loan/Application Register files exclude application dates, action dates, property addresses, and universal or non-universal loan identifiers. Analysts must work at the activity-year level using disclosed geography and institution Legal Entity Identifiers (LEIs), and use another authorized source for processing times.
