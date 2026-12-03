#!/usr/bin/env python3
"""Offline preflight for a small set of ACS 5-year tract income comparisons."""

import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path

COMPARE = "https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data.html"
COMPARE_2024 = COMPARE.removesuffix(".html") + "/2024.html"
GEOGRAPHY = "https://www.census.gov/programs-surveys/acs/geography-acs/geography-boundaries-by-year"
RELATIONSHIPS = "https://www2.census.gov/geo/docs/maps-data/data/rel2020/tract/tab20_tract20_tract10_st34.txt"
RELATIONSHIPS_SHA = "58eba1a144bffe938bac87e0e9560629f633b5ccd7f98c028bfb9282dc603d5e"
EXAMPLES_SHA = "9233e157f106ee3156c900092352ae07e00f6a5e0579f1cc9afe35174d040d04"
EXAMPLE_TRACTS = {"34001000100", "34001001200"}
RELEASES = {2019: 2010, 2023: 2020, 2024: 2020}
VARIABLES = {"estimate": "B19013_001E", "margin_of_error": "B19013_001M",
             "estimate_annotation": "B19013_001EA", "margin_of_error_annotation": "B19013_001MA"}


def product_url(year):
    return f"https://api.census.gov/data/{year}/acs/acs5"


def release(value):
    for year in RELEASES:
        if value in (str(year), product_url(year), product_url(year) + "/"):
            return year
    raise argparse.ArgumentTypeError("Use 2019, 2023, or 2024, or the bare ACS 5-year detailed-table API URL. Omit query strings and keys.")


def geography(tract, relationship_file):
    if not tract or not tract.startswith("34") or (relationship_file is None and tract not in EXAMPLE_TRACTS):
        return {"status": "unchecked", "instruction": "Check the tract boundary vintages and use a scoped relationship file."}
    source = relationship_file or Path(__file__).with_name("nj-tract-examples.psv")
    payload = source.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    if digest != (RELATIONSHIPS_SHA if relationship_file else EXAMPLES_SHA):
        raise ValueError("Relationship data do not match the reviewed Census file or bundled extract.")
    rows = csv.DictReader(io.StringIO(payload.decode("utf-8-sig")), delimiter="|")
    matches = [(line, row) for line, row in enumerate(rows, 2)
               if tract in (row["GEOID_TRACT_10"], row["GEOID_TRACT_20"])]
    receipt = {"source": RELATIONSHIPS, "source_sha256": RELATIONSHIPS_SHA,
               "checked_scope": "2010 to 2020 decennial tract relationship, New Jersey",
               "input": "Census state file" if relationship_file else "bundled extract",
               "input_sha256": digest}
    if not matches:
        return {"status": "unchecked", "instruction": "No relationship rows matched this ID.",
                "evidence": receipt}

    row = matches[0][1]
    match = (len(matches) == 1 and row["GEOID_TRACT_10"] == row["GEOID_TRACT_20"]
             and all(row[f"AREA{part}_TRACT_10"] == row[f"AREA{part}_PART"] == row[f"AREA{part}_TRACT_20"]
                     for part in ("LAND", "WATER")))
    return {
        "status": "one_to_one_full_area" if match else "direct_join_unsupported",
        "instruction": ("The decennial relationship file shows one full-area match. Check for edition-specific boundary changes and inspect the ACS rows before use."
                        if match else "Do not join by tract ID alone or reweight tract medians using area shares. Consider comparable county estimates or a method that estimates the median on a common geography."),
        "relationships": [{"tract_2010": row["GEOID_TRACT_10"], "tract_2020": row["GEOID_TRACT_20"],
                           "land_overlap_m2": int(row["AREALAND_PART"] or 0),
                           "row_in_input": line} for line, row in matches],
        "evidence": receipt,
    }


def plan(first, second, tract, relationship_file=None):
    earlier, later = sorted((first, second))
    overlap = list(range(max(earlier - 4, later - 4), earlier + 1))
    result = {
        "operation": "Compare median household income by census tract",
        "product": "ACS 5-year detailed tables",
        "periods": [{"start": y - 4, "end": y, "dollar_year": y, "tract_vintage": RELEASES[y],
                     "api": product_url(y), "variable_metadata": product_url(y) + "/groups/B19013.html",
                     "vintage_source": f"{GEOGRAPHY}-by-year.{y}.html" if y == 2019 else f"{GEOGRAPHY}/{y}.html"}
                    for y in (earlier, later)],
        "tract": tract, "variables": VARIABLES,
        "income_rows_retrieved": False,
        "period_check": {"shared_years": overlap, "source": COMPARE},
    }
    if overlap:
        result["decision"] = "choose_different_periods"
        result["why"] = "The publisher advises against comparing overlapping five-year windows."
        result["alternative"] = {"release_end_years": [2019, 2024], "source": COMPARE_2024,
                                 "instruction": "Recheck geography and values for this pair."}
        return result

    # The only covered non-overlapping pair uses the 2010 and 2020 vintages.
    result["boundary_check"] = geography(tract, relationship_file)
    failure = result["boundary_check"]["status"] == "direct_join_unsupported"
    result["decision"] = "change_geography" if failure else "more_checks_required"
    result["before_publishing"] = [
        "Inspect the returned estimates, margins of error, and annotations for both periods.",
        "Confirm the measure and household universe for this use.",
        "Use common dollars and evaluate whether the estimated difference exceeds sampling uncertainty.",
    ]
    result["dollar_conversion"] = {"from": 2019, "to": 2024, "factor": "1.23070782",
                                   "applies_to": ["estimate", "margin_of_error"],
                                   "source": COMPARE_2024}
    if tract and not failure:
        result["query_parameters"] = {"get": ",".join(VARIABLES.values()),
                                      "for": f"tract:{tract[5:]}",
                                      "in": f"state:{tract[:2]} county:{tract[2:5]}"}
    return result


def markdown(result):
    titles = {
        "choose_different_periods": "Choose different periods",
        "change_geography": "Reconsider the geography",
        "more_checks_required": "Continue with these checks",
    }
    periods = [f'{period["start"]}–{period["end"]}' for period in result["periods"]]
    lines = [
        f'# {titles[result["decision"]]}', "",
        f'{result["operation"]} for {periods[0]} and {periods[1]}.',
    ]
    if result["tract"]:
        lines[-1] += f' Tract GEOID `{result["tract"]}`.'
    period_check = result["period_check"]
    if period_check["shared_years"]:
        alternative = result["alternative"]
        years = ", ".join(map(str, period_check["shared_years"]))
        lines += ["", f'{result["why"]} Shared years are {years}. '
                  f'Try the {alternative["release_end_years"][0]} and '
                  f'{alternative["release_end_years"][1]} releases, then check geography. '
                  f'[Census guidance]({period_check["source"]}) '
                  f'[Example pair]({alternative["source"]})']
    else:
        boundary = result["boundary_check"]
        lines += ["", boundary["instruction"], ""]
        for row in boundary.get("relationships", []):
            lines.append(f'- 2010 tract `{row["tract_2010"]}` → 2020 tract '
                         f'`{row["tract_2020"]}`, {row["land_overlap_m2"]:,} m² land overlap.')
        if "evidence" in boundary:
            lines += ["", f'[Census tract relationship file]({boundary["evidence"]["source"]})']
        lines += ["", "## Once the geographies are comparable", ""]
        lines.extend(f"- {step}" for step in result["before_publishing"])
        conversion = result["dollar_conversion"]
        lines += ["", f'To express the {conversion["from"]} estimate and margin of error '
                  f'in {conversion["to"]} dollars, multiply both by {conversion["factor"]}. '
                  f'[Census inflation guidance]({conversion["source"]})']
    lines += ["", "The plan retrieved no income rows."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=release)
    parser.add_argument("second", type=release)
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--tract", help="11-digit census tract GEOID")
    parser.add_argument("--nj-relationships", type=Path, help="Optional local copy of the reviewed Census NJ relationship file")
    args = parser.parse_args()
    if args.tract is not None and not re.fullmatch(r"[0-9]{11}", args.tract):
        parser.error("--tract must be an 11-digit GEOID, including leading zeroes.")
    try:
        result = plan(args.first, args.second, args.tract, args.nj_relationships)
        print(markdown(result) if args.format == "markdown" else json.dumps(result, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
