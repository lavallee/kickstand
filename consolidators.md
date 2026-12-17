# Trusted Civic-Data Consolidators & Enrichers

Vetted projects that clean, normalize, and enrich fragmented government datasets with verifiable open lineage back to primary public records.

## OpenElections (Elections & Redistricting · active)
- **Steward:** OpenElections volunteer & journalist community
- **Home:** https://openelections.net/
- **Open lineage / code:** https://github.com/openelections
- **Replaces raw:** 50 state election boards and 3,000+ county clerk PDFs, HTML tables, and proprietary voting-system exports across years
- **What it does:** Collects, cleans, and normalizes official precinct-, county-, and statewide certified election returns into standardized CSVs in public per-state GitHub repositories.
- **Provenance:** Each state repository links back to official state/county certified results with public Python parsers, Git commit history, and issue trackers showing every correction.
- **Caveats:** Volunteer-maintained coverage varies by state and election cycle; always check the state repo's README and commit dates before assuming a recent or local race is complete.

## MIT Election Data and Science Lab (MEDSL) (Elections & Redistricting · active)
- **Steward:** Massachusetts Institute of Technology
- **Home:** https://electionlab.mit.edu/data
- **Open lineage / code:** https://github.com/MEDSL
- **Replaces raw:** Fragmented state-by-state precinct and county election returns across federal and state offices (2000–present)
- **What it does:** Publishes harmonized, research-grade precinct, county, and state returns for U.S. President, Senate, House, and state offices via Harvard Dataverse and GitHub.
- **Provenance:** Every release carries a persistent Dataverse DOI, codebook, QA logs, and open cleaning scripts on GitHub tracing back to official state election authorities.
- **Caveats:** Precinct-level files can lag certification by months and some counties report absentee/mail ballots at the county level rather than precinct level (so precinct sums can miss countywide mail totals).

## ALARM Project (50-State Redistricting & VEST Crosswalks) (Elections & Redistricting · active)
- **Steward:** Algorithm-Assisted Redistricting Methodology Project (Harvard / multi-university)
- **Home:** https://alarm-redist.org/
- **Open lineage / code:** https://github.com/alarm-redist
- **Replaces raw:** Disparate state legislative shapefiles, Census TIGER/PL 94-171 blocks, and precinct election files that do not align cleanly
- **What it does:** Provides harmonized 2010/2020 Census-to-precinct election data, redistricting simulation ensembles, and open R/Python workflows across all 50 states.
- **Provenance:** Fully open-source repositories, peer-reviewed papers, and Harvard Dataverse packages documenting exact Census PL 94-171 and VEST inputs.
- **Caveats:** Block-to-precinct disaggregation uses population-weighted allocation where boundaries split; verify exact precinct counts against county returns for close local races.

## IPUMS & NHGIS (University of Minnesota) (Demographics & Historical Census · active)
- **Steward:** University of Minnesota Institute for Social Research and Data Innovation
- **Home:** https://www.nhgis.org/
- **Open lineage / code:** https://www.ipums.org/
- **Replaces raw:** Incompatible decennial Census, ACS, CPS, and historical tract/county boundary files across 1790–present
- **What it does:** Harmonizes U.S. Census microdata (IPUMS USA/CPS) and GIS-ready summary tables + geographic crosswalks (NHGIS) so longitudinal comparisons don't break on tract or coding changes.
- **Provenance:** Every variable and crosswalk is documented with official Census Bureau source tables, exact interpolation weights, and downloadable codebooks.
- **Caveats:** Requires free academic/public registration and citation; interpolated historical tracts carry small-area estimation error across boundary-change decades.

## Urban Institute Education Data Portal (Education · active)
- **Steward:** Urban Institute
- **Home:** https://educationdata.urban.org/
- **Open lineage / code:** https://github.com/UrbanInstitute/education-data-package-r
- **Replaces raw:** Separate, schema-drifting federal education silos (NCES CCD, CRDC, EDFacts, IPEDS, College Scorecard, FSA)
- **What it does:** Standardizes school-, district-, and college-level federal education datasets into one harmonized API and R/Stata/Python packages with consistent IDs and missing-value codes.
- **Provenance:** Open-source data packages and endpoint documentation map every harmonized column directly back to its upstream NCES/ED source table and year.
- **Caveats:** New federal releases take time to ingest into the portal; always verify the latest available school year and retain NCES/EDFacts suppression flags.

## Stanford Open Policing Project (Policing & Courts · archived)
- **Steward:** Stanford Computational Policy Lab
- **Home:** https://openpolicing.stanford.edu/data/
- **Open lineage / code:** https://github.com/stanford-policylab/opp
- **Replaces raw:** Hundreds of incompatible state patrol and municipal police traffic-stop FOIA spreadsheets
- **What it does:** Cleaned and standardized 200M+ traffic-stop records across dozens of U.S. state patrols and city police departments into one common schema.
- **Provenance:** Public GitHub repo contains per-agency raw-to-standardized cleaning scripts and peer-reviewed methodology (Nature Human Behaviour) documenting FOIA sources.
- **Caveats:** Historical corpus (mostly 2000–2019, no longer continuously updated); agency reporting definitions of stops, searches, and race/ethnicity still differ across departments.

## Free Law Project (CourtListener & RECAP Archive) (Policing & Courts · active)
- **Steward:** Free Law Project (501(c)(3))
- **Home:** https://www.courtlistener.com/
- **Open lineage / code:** https://github.com/freelawproject/courtlistener
- **Replaces raw:** Paywalled federal PACER dockets and fragmented federal/state appellate court opinion websites
- **What it does:** Consolidates millions of U.S. court opinions, oral arguments, judge disclosures, and crowdsourced PACER/RECAP federal dockets into a free searchable API and bulk archive.
- **Provenance:** Open-source scrapers, docket parsers, and direct PACER/court provenance metadata for every opinion and docket entry.
- **Caveats:** RECAP federal district court coverage is crowdsourced (not 100% of PACER filings); confirm completeness on PACER when making exhaustive counts of filings.

## Vera Institute Incarceration Trends (Policing & Courts · active)
- **Steward:** Vera Institute of Justice
- **Home:** https://github.com/vera-institute/incarceration-trends
- **Open lineage / code:** https://github.com/vera-institute/incarceration-trends
- **Replaces raw:** Disparate Bureau of Justice Statistics (BJS) Census of Jails, Annual Survey of Jails, and NCRP state prison files
- **What it does:** Harmonizes county-level jail and prison population series back to 1970 with consistent county FIPS codes and per-100k resident rates.
- **Provenance:** Public GitHub repository includes complete codebook, BJS source tables, and documented interpolation methods for non-census years.
- **Caveats:** Between BJS Census of Jails years, smaller county jail figures rely on survey weights or interpolation—check Vera's codebook flags before treating annual changes as exact headcounts.

## OpenSecrets (Federal + FollowTheMoney 50-State Data) (Campaign Finance & Legislation · active)
- **Steward:** OpenSecrets (nonpartisan 501(c)(3))
- **Home:** https://www.opensecrets.org/open-data
- **Open lineage / code:** https://www.opensecrets.org/about/
- **Replaces raw:** Unstandardized FEC individual employer/occupation strings, federal lobbying filings, and 50 separate state campaign-finance portals
- **What it does:** Standardizes contributor names, classifies donors into consistent industry/sector codes, and unifies federal (FEC/LDA) and 50-state (FollowTheMoney) political money records.
- **Provenance:** Published methodology and industry-coding rules trace every transaction back to FEC, Senate LDA, and state disclosure filings.
- **Caveats:** Industry classifications reflect OpenSecrets coding rules (individual employees' donations are grouped under their employer's industry—never describe employee giving as corporate PAC money).

## OpenStates (Campaign Finance & Legislation · active)
- **Steward:** Plural Policy / OpenStates open-source community
- **Home:** https://openstates.org/
- **Open lineage / code:** https://github.com/openstates/openstates-scrapers
- **Replaces raw:** 50 different state legislature websites, bill-tracking portals, and roll-call vote formats
- **What it does:** Normalizes state bills, legislative actions, sponsors, roll-call votes, and legislator rosters across all 50 states, DC, and Puerto Rico into one Open Civic Data schema and bulk download/API.
- **Provenance:** Every state scraper is open source on GitHub and stores direct source URLs back to the official state legislative bill pages.
- **Caveats:** State legislature HTML changes can temporarily break individual state scrapers; verify high-stakes vote tallies directly on the linked official bill page.

## ProPublica Nonprofit Explorer (Nonprofits & Corporate · active)
- **Steward:** ProPublica
- **Home:** https://projects.propublica.org/nonprofits/
- **Open lineage / code:** https://projects.propublica.org/nonprofits/api
- **Replaces raw:** Raw IRS 990 XML bulk archives and scanned PDF tax filings
- **What it does:** Parses, indexes, and serves searchable IRS Form 990, 990-EZ, and 990-PF filings—including key revenue, executive compensation, and officer fields—via web UI and free JSON API.
- **Provenance:** Links directly to the underlying IRS-released XML and PDF filings for every tax year and EIN.
- **Caveats:** IRS e-file processing lags by 12–24 months and amended returns or group-exemption affiliates can appear separately; always inspect the linked original Form 990 PDF before publishing.

## Good Jobs First Subsidy Tracker (Nonprofits & Corporate · active)
- **Steward:** Good Jobs First
- **Home:** https://subsidytracker.goodjobsfirst.org/
- **Open lineage / code:** https://goodjobsfirst.org/subsidy-tracker/
- **Replaces raw:** Hundreds of federal, state, and local economic-development tax-break and grant disclosure portals
- **What it does:** Consolidates 700,000+ federal, state, and local corporate subsidy awards and links subsidiary recipients to standardized parent-company names.
- **Provenance:** Documents every federal/state/local source agency, program definition, and parent-company crosswalk methodology.
- **Caveats:** State disclosure laws vary dramatically (some states hide property-tax abatements or TIFF deals), so state-to-state totals reflect disclosure transparency as much as subsidy volume.

## Princeton Eviction Lab (Housing & Land Use · active)
- **Steward:** Princeton University
- **Home:** https://evictionlab.org/get-the-data/
- **Open lineage / code:** https://evictionlab.org/methods/
- **Replaces raw:** 3,000+ disparate county civil-court eviction dockets with inconsistent filing codes and sealed records
- **What it does:** Compiles, deduplicates, and geocodes millions of U.S. eviction filings and judgments into standardized tract-, county-, and state-level datasets plus real-time Eviction Tracking System cities.
- **Provenance:** Published methodology reports detail court sources, deduplication rules, geocoding rates, and state-level data quality flags.
- **Caveats:** Informal evictions are unmeasured, court record completeness varies by state (some states seal dismissals), and filings do not equal completed lockouts.

## National Zoning Atlas (Housing & Land Use · active)
- **Steward:** National Zoning Atlas (Cornell / multi-university coalition)
- **Home:** https://www.zoningatlas.org/
- **Open lineage / code:** https://www.zoningatlas.org/about
- **Replaces raw:** Tens of thousands of municipal zoning ordinance PDFs and local GIS parcel maps
- **What it does:** Translates local municipal zoning codes into a standardized national geospatial schema showing where multifamily, ADU, and minimum-lot-size rules apply.
- **Provenance:** Published standardized coding methodology and state-team attribution tracing every polygon back to municipal zoning ordinances.
- **Caveats:** State-by-state rollout is still in progress (not yet 100% of U.S. municipalities) and local ordinances can be amended after a state's snapshot date.

## Opportunity Insights (Opportunity Atlas & Social Capital Atlas) (Demographics & Historical Census · active)
- **Steward:** Opportunity Insights (Harvard University)
- **Home:** https://opportunityinsights.org/data/
- **Open lineage / code:** https://www.opportunityatlas.org/
- **Replaces raw:** Restricted IRS/Census longitudinal tax linkages and massive social-graph microdata unavailable directly to the public
- **What it does:** Publishes privacy-protected, tract-, county-, and ZIP-level economic mobility, college mobility, and social-capital datasets with full replication codebooks.
- **Provenance:** Every dataset is tied to peer-reviewed working papers, detailed data dictionaries, and exact Census/IRS/platform cohort definitions.
- **Caveats:** Estimates are cohort-specific (e.g., 1978–1983 birth cohorts for Opportunity Atlas) and include noise injection for privacy protection—do not treat small-tract figures as exact current-year counts.

## Big Local News (Stanford) (Newsroom & Public Records Commons · active)
- **Steward:** Stanford University Journalism Program
- **Home:** https://biglocalnews.org/
- **Open lineage / code:** https://github.com/biglocalnews
- **Replaces raw:** Ad-hoc local/state public-records requests and single-newsroom data scrapes across education, policing, climate, and public health
- **What it does:** Collects, cleans, and shares collaborative national-to-local public datasets (including FOIA-acquired state/local files) and open cleaning pipelines for journalists and researchers.
- **Provenance:** Project repos and dataset READMEs document exact agency sources, FOIA lineage, and cleaning scripts on GitHub.
- **Caveats:** Each project has its own refresh cadence and licensing terms; check the individual project README for coverage gaps and latest update date.

## Data Liberation Project (Newsroom & Public Records Commons · active)
- **Steward:** Data Liberation Project (Jeremy Singer-Vine)
- **Home:** https://www.data-liberation-project.org/
- **Open lineage / code:** https://github.com/data-liberation-project
- **Replaces raw:** Unpublished federal and state government databases locked behind slow FOIA processes or raw agency dumps
- **What it does:** Acquires high-value government datasets via FOIA, documents their quirks and schemas thoroughly, and publishes clean, reproducible public extracts on GitHub.
- **Provenance:** Every release includes the FOIA request history, raw agency response files, open parsing code, and explicit known-issues notes.
- **Caveats:** Point-in-time FOIA snapshots reflect what the agency held on the production date; check whether a newer FOIA follow-up or agency release supersedes a snapshot.

## OpenSanctions (Nonprofits & Corporate · active)
- **Steward:** OpenSanctions Datenbank GmbH
- **Home:** https://www.opensanctions.org/
- **Open lineage / code:** https://github.com/opensanctions/opensanctions
- **Replaces raw:** 200+ separate national sanctions lists, politically exposed persons (PEP) registries, and debarment tables worldwide
- **What it does:** Consolidates and entity-resolves global sanctions, PEP, and criminal/debarment lists into FollowTheMoney structured entities with daily automated updates.
- **Provenance:** Fully open-source crawler and schema pipeline on GitHub; every entity property carries source-dataset provenance tags.
- **Caveats:** Name matching across transliterations produces false positives—always verify identifiers (DOB, registration number, primary source list) before attributing a sanctions match.

## OpenAQ (Environment & Climate · active)
- **Steward:** OpenAQ (501(c)(3))
- **Home:** https://openaq.org/
- **Open lineage / code:** https://docs.openaq.org/
- **Replaces raw:** Hundreds of incompatible national, state, and local air-quality agency APIs and low-cost sensor networks worldwide
- **What it does:** Aggregates and harmonizes reference-grade government air-quality monitors and community sensor readings (PM2.5, O3, NO2, SO2) into one documented API and S3 archive.
- **Provenance:** Each sensor location stores the originating agency/provider, monitor grade (reference vs. low-cost sensor), units, and ingestion timestamps.
- **Caveats:** Do not mix reference-grade regulatory monitors with uncalibrated low-cost sensors in the same trend; filter by `isMonitor` / sensor grade and check station uptime.

## Google Data Commons (Cross-Domain Knowledge Graph · active)
- **Steward:** Google (open-source Data Commons project)
- **Home:** https://datacommons.org/
- **Open lineage / code:** https://github.com/datacommonsorg/data
- **Replaces raw:** Dozens of separate federal and international agency portals (Census, BLS, CDC, EPA, NOAA, FEMA, FBI, BEA, EIA, USDA, World Bank, WHO, UN, OECD) with incompatible place IDs and schemas
- **What it does:** Consolidates and normalizes hundreds of public datasets into one open-source Schema.org knowledge graph with unified place identifiers (DCIDs), REST/Python APIs, and an MCP server.
- **Provenance:** Every statistical series links to its upstream agency import pipeline and provenance record in the public `datacommonsorg/data` GitHub repository.
- **Caveats:** Imports can lag the newest primary agency release and may flatten agency-specific nuance (such as ACS margins of error, BLS suppression flags, or FBI NIBRS participation breaks); use it for rapid cross-agency wayfinding and baselines, then spot-check primary agency files before publishing high-stakes claims.

## MuckRock & DocumentCloud (Newsroom & Public Records Commons · active)
- **Steward:** MuckRock Foundation (501(c)(3))
- **Home:** https://www.muckrock.com/
- **Open lineage / code:** https://www.documentcloud.org/
- **Replaces raw:** Siloed local public-records requests and unsearchable scanned government PDF releases
- **What it does:** Hosts 100,000+ public FOIA/records-request threads (showing which agencies actually hold or deny specific records) and millions of OCR'd, source-linked primary government documents.
- **Provenance:** Every FOIA thread logs exact agency correspondence, dates, exemptions cited, and original released documents.
- **Caveats:** Prior FOIA requests may reflect older agency policies or partial redactions; verify whether a dataset is now published proactively before filing a duplicate request.
