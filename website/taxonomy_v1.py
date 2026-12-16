"""Canonical Kickstand v1 Civic Data Issue Taxonomy (replacing Ergo 0.x kinds).

7 plain-English issue families -> 25 diagnostic issue types,
plus 1 positive-guidance family -> 4 reference/routing types.
"""

from __future__ import annotations

import re

FAMILIES: list[dict] = [
    {
        "slug": "source-and-scope",
        "label": "Source & Scope",
        "question": "Did you get the right file, and who is actually in it?",
        "is_issue": True,
    },
    {
        "slug": "time-and-releases",
        "label": "Time, Releases & Series Breaks",
        "question": "Can you compare across years or editions?",
        "is_issue": True,
    },
    {
        "slug": "missing-and-suppression",
        "label": "Missing Values, Suppression & Flags",
        "question": "What do blanks, zeros, and odd numbers really mean?",
        "is_issue": True,
    },
    {
        "slug": "parsing-and-types",
        "label": "Parsing, Types & Identifiers",
        "question": "Did loading the file silently corrupt values?",
        "is_issue": True,
    },
    {
        "slug": "rows-and-duplicates",
        "label": "Rows, Duplicates & Double-Counting",
        "question": "What does one row actually represent?",
        "is_issue": True,
    },
    {
        "slug": "geography-and-joins",
        "label": "Geography & Joins",
        "question": "Do two tables actually refer to the same place or entity?",
        "is_issue": True,
    },
    {
        "slug": "statistics-and-safety",
        "label": "Statistical Validity & Publication Safety",
        "question": "Does the math support the claim — and is it safe to publish?",
        "is_issue": True,
    },
    {
        "slug": "guidance-and-reference",
        "label": "Positive Guidance & Reference",
        "question": "Helpful shortcuts, better sources, and key definitions when nothing is broken.",
        "is_issue": False,
    },
]

FAMILY_BY_SLUG: dict[str, dict] = {f["slug"]: f for f in FAMILIES}

ISSUE_TYPES: list[dict] = [
    # 1. Source & Scope
    {"slug": "sibling-or-secondary-source", "family": "source-and-scope", "label": "Sibling table or secondary copy", "summary": "Pulling a similarly named table, aggregator, or mirror instead of the official primary file."},
    {"slug": "coverage-and-reporting-bias", "family": "source-and-scope", "label": "Coverage gap or reporting bias", "summary": "The dataset reflects reporting behavior or a partial universe rather than the full real-world phenomenon."},
    {"slug": "omitted-variables", "family": "source-and-scope", "label": "Missing context / confounders", "summary": "Key explanatory fields are absent from the public release, making naive group comparisons misleading."},
    {"slug": "access-and-api-quirks", "family": "source-and-scope", "label": "API default, pagination cap, or access barrier", "summary": "Silent API defaults return the wrong database or truncated rows, or the data requires FOIA/bulk download."},
    # 2. Time, Releases & Series Breaks
    {"slug": "series-break", "family": "time-and-releases", "label": "Definition or methodology break", "summary": "A field keeps its name while the underlying definition, classification, or collection system changes."},
    {"slug": "overlapping-periods", "family": "time-and-releases", "label": "Overlapping or mismatched time windows", "summary": "Subtracting rolling multi-year estimates that share sample years, or mixing fiscal and calendar years."},
    {"slug": "preliminary-and-revisions", "family": "time-and-releases", "label": "Preliminary data, lags & errata", "summary": "Treating provisional counts as final when agencies routinely revise prior periods or issue errata."},
    {"slug": "schema-and-layout-drift", "family": "time-and-releases", "label": "File format or schema change across releases", "summary": "Column names, file layouts, or crosswalks change across editions."},
    # 3. Missing Values, Suppression & Flags
    {"slug": "disclosure-suppression", "family": "missing-and-suppression", "label": "Suppressed cells disguised as zeros or blanks", "summary": "Agencies withhold small cells for confidentiality and publish 0 or blank alongside a disclosure flag."},
    {"slug": "sentinel-values", "family": "missing-and-suppression", "label": "Placeholder / sentinel codes", "summary": "Special numeric codes (-9999, 99999, -666666666, 1970-01-01) represent missing or pooled records."},
    {"slug": "quality-and-precision-flags", "family": "missing-and-suppression", "label": "Unfiltered quality or imputation flags", "summary": "Rows flagged as failed QA, heavily imputed, or coarse-precision are aggregated without filtering."},
    # 4. Parsing, Types & Identifiers
    {"slug": "corrupted-identifiers", "family": "parsing-and-types", "label": "Stripped leading zeros & type mangling", "summary": "Auto-typing strips leading zeros from FIPS, ZIP, or GEOID codes, or mangles IDs into dates/floats."},
    {"slug": "encoding-and-truncation", "family": "parsing-and-types", "label": "Encoding glitches & row-limit truncation", "summary": "Character encoding mangles names, or spreadsheet/export limits silently drop trailing rows."},
    {"slug": "ambiguous-units-and-scales", "family": "parsing-and-types", "label": "Misleading units, scales, or inflation basis", "summary": "Doubled scales, 0-1 vs 0-100 shares, nominal vs inflation-adjusted dollars, or unstated units."},
    # 5. Rows, Duplicates & Double-Counting
    {"slug": "unit-of-analysis-mismatch", "family": "rows-and-duplicates", "label": "Row != person, event, or place", "summary": "Counting rows as unique people or events when one event spans multiple rows (or vice versa)."},
    {"slug": "mixed-totals-and-subtotals", "family": "rows-and-duplicates", "label": "Aggregate and detail rows in the same table", "summary": "Summing a column double-counts because World, state, or parent-category totals sit alongside detail rows."},
    {"slug": "amendments-and-duplicates", "family": "rows-and-duplicates", "label": "Amended filings, memo rows & duplicate records", "summary": "Summing raw tables double-counts amended filings, memo lines, or unkeyed pagination duplicates."},
    # 6. Geography & Joins
    {"slug": "geography-mismatch", "family": "geography-and-joins", "label": "Non-equivalent geographies", "summary": "Joining geographies that look similar but do not align (e.g., USPS ZIP vs Census ZCTA)."},
    {"slug": "boundary-and-code-changes", "family": "geography-and-joins", "label": "Shifting boundaries & retired place codes", "summary": "Geographic borders or FIPS/tract codes change between vintages, silently dropping places in joins."},
    {"slug": "geocoding-and-centroids", "family": "geography-and-joins", "label": "Imprecise coordinates & centroid snapping", "summary": "Coordinates represent county/town centroids or anonymized blocks rather than exact incident locations."},
    {"slug": "entity-resolution", "family": "geography-and-joins", "label": "Inconsistent names & missing join keys", "summary": "The same organization, vendor, or person appears under multiple spellings with no stable ID."},
    # 7. Statistical Validity & Publication Safety
    {"slug": "sampling-and-modeled-uncertainty", "family": "statistics-and-safety", "label": "Margins of error & modeled small-area estimates", "summary": "Ranking small areas with overlapping margins of error, or treating modeled estimates as direct local surveys."},
    {"slug": "denominator-and-eligibility", "family": "statistics-and-safety", "label": "Silent denominator shifts & eligibility rules", "summary": "Dropping exempt/unknown rows from the denominator, using raw counts instead of rates, or skipping eligibility rules."},
    {"slug": "non-additive-measures", "family": "statistics-and-safety", "label": "Averaging averages or summing medians/rates", "summary": "Summing or unweighted-averaging medians, percentages, or rates across geographies."},
    {"slug": "privacy-and-reidentification", "family": "statistics-and-safety", "label": "Small-cell disclosure & accidental PII", "summary": "Publishing disaggregated tables or small cells that expose individuals or confidential records."},
    # 8. Positive Guidance & Reference
    {"slug": "better-source", "family": "guidance-and-reference", "label": "Better official source for this question", "summary": "Points to a more authoritative or better-suited official dataset for a specific question."},
    {"slug": "recommended-loader", "family": "guidance-and-reference", "label": "Maintained loader or package", "summary": "Points to a verified package or client that handles boilerplate caveats cleanly."},
    {"slug": "field-reference", "family": "guidance-and-reference", "label": "Key field or concept definition", "summary": "Explains a core variable code, reference period, or measurement convention."},
    {"slug": "publisher-route", "family": "guidance-and-reference", "label": "Official docs, help desk, or FOIA route", "summary": "Points to official agency documentation, errata indexes, help desks, or records-request portals."},
]

ISSUE_TYPE_BY_SLUG: dict[str, dict] = {t["slug"]: t for t in ISSUE_TYPES}

# Ordered deterministic classification rules for migrating legacy Ergo 0.x items
_CLASSIFICATION_RULES: list[tuple[str, str]] = [
    ("non-additive-measures", r"nonadditive|non-additive|sum.*median|average.*average|cannot be summed|unweighted average"),
    ("disclosure-suppression", r"suppress|disclosure|withheld|confidential|small[- ]cell|flag n\b|code n\b"),
    ("sentinel-values", r"-9999|-6666|sentinel|99999|placeholder|missing[- ]value code|epoch|1970-01-01|repeated-digit negative"),
    ("quality-and-precision-flags", r"qflag|quality flag|imput|where_prec|precision|allocation flag"),
    ("overlapping-periods", r"overlap|five-year.*period|5-year.*period|period length|rolling window"),
    ("series-break", r"nibrs|transition|naics|definition.*chang|control.*2020|break in|reclassif|methodology.*chang|consolidated reports to worksite"),
    ("preliminary-and-revisions", r"errat|revis|preliminar|provisional|finaliz|lag|updated retro|benchmark.*revis"),
    ("schema-and-layout-drift", r"sequence-based|table-based|format.*replac|crosswalk.*stop|column.*renam|layout|schema|retired.*field|file structure"),
    ("corrupted-identifiers", r"leading zero|fips.*string|zip.*int|geoid|type mismatch|strip.*zero|hyphen.*underscore|string.*integer"),
    ("encoding-and-truncation", r"truncat|65,536|row limit|pagination|1,?000 rows|encoding|utf-8|latin-1|page size"),
    ("ambiguous-units-and-scales", r"ec_zip|doubled|scale|inflation-adjusted|nominal|units|per 100|percent|annual average.*monthly|constructed from"),
    ("unit-of-analysis-mismatch", r"case number|multi-victim|unit of analysis|activity-level|transaction-level|deduplicat|multiple reason|place of work|filled jobs"),
    ("mixed-totals-and-subtotals", r"double-count|aggregate row|subtotal|00000|gen_val_yr|school.*district|world.*row|total row|sum.*inflat"),
    ("amendments-and-duplicates", r"memo|amended|duplicate|itemized|filing"),
    ("geography-mismatch", r"zcta|zip.*tract|zip code|geography|crosswalk|school district.*city|spatial"),
    ("boundary-and-code-changes", r"connecticut|planning region|boundary|tract.*2010|annex|county.*code"),
    ("geocoding-and-centroids", r"centroid|coordinate|geocod|block-level|intersection|lat/lon"),
    ("entity-resolution", r"spelling|name variant|entity resolution|employer name|vendor name|inconsistent name"),
    ("sampling-and-modeled-uncertainty", r"margin of error|moe\b|modeled|estimate|confidence interval|sampling|small[- ]area|rank"),
    ("denominator-and-eligibility", r"denominator|1111|exempt|eligib|per[- ]capita|universe|rate"),
    ("sibling-or-secondary-source", r"sibling|secondary|violence reduction|different table|aggregator|mirror|not.*crimes"),
    ("coverage-and-reporting-bias", r"reporting bias|311|voluntary|coverage|underreport|omitted.*agency|non-reporting|ui-covered|exclusions"),
    ("omitted-variables", r"credit score|underwriting|confound|omitted variable|not included"),
    ("access-and-api-quirks", r"source=66|api|parameter|endpoint|download|socrata|foia|opra|bulk|ftp|http 429|retry|rate limit|client|loader"),
    ("privacy-and-reidentification", r"pii|re-identif|reidentif|personally identifiable|privacy"),
]


def classify_legacy_item(item: dict) -> tuple[str, str]:
    """Deterministically map a legacy Ergo 0.x item to (family, issue_type)."""
    legacy = (item.get("kind") or "").strip().lower()
    if legacy == "better-source":
        return ("guidance-and-reference", "better-source")

    blob = f"{item.get('observation', '')} {item.get('action', '')} {item.get('consequence', '')}".lower()
    for slug, pattern in _CLASSIFICATION_RULES:
        if re.search(pattern, blob):
            return (ISSUE_TYPE_BY_SLUG[slug]["family"], slug)

    # Clean fallback by legacy kind for positive guidance / neutral reference notes
    if legacy == "definition":
        return ("guidance-and-reference", "field-reference")
    if legacy == "source":
        return ("guidance-and-reference", "publisher-route")
    if legacy == "erratum":
        return ("time-and-releases", "preliminary-and-revisions")
    if legacy == "definition-change":
        return ("time-and-releases", "series-break")
    if legacy == "release-note":
        return ("time-and-releases", "schema-and-layout-drift")
    if legacy in ("tip", "implementation"):
        return ("guidance-and-reference", "recommended-loader" if "loader" in blob or "package" in blob or "r " in blob or "python" in blob else "field-reference")
    if legacy == "workaround":
        return ("source-and-scope", "access-and-api-quirks")
    # Last resort for any remaining pitfall
    return ("source-and-scope", "coverage-and-reporting-bias")
