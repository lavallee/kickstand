import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

SCRIPT = Path(__file__).resolve().parents[1] / "experiments/acs/compare.py"


class ACSComparisonTests(unittest.TestCase):
    def plan(self, *args):
        return json.loads(subprocess.check_output([sys.executable, str(SCRIPT), *args]))

    def test_overlapping_endpoint_pair_offers_a_non_overlapping_pair(self):
        result = self.plan("https://api.census.gov/data/2024/acs/acs5", "2023")
        self.assertEqual(result["decision"], "choose_different_periods")
        self.assertEqual(result["period_check"]["shared_years"], [2020, 2021, 2022, 2023])
        self.assertEqual(result["alternative"]["release_end_years"], [2019, 2024])
        self.assertNotIn("query_parameters", result)

    def test_a_retained_tract_id_can_still_fail_the_join(self):
        result = self.plan("2019", "2024", "--tract", "34001001200")
        self.assertEqual(result["decision"], "change_geography")
        self.assertEqual(result["period_check"]["shared_years"], [])
        self.assertEqual(
            {row["tract_2020"] for row in result["boundary_check"]["relationships"]},
            {"34001001200", "34001002300"},
        )
        self.assertNotIn("query_parameters", result)

    def test_one_to_one_check_answers_how_to_start_without_asserting_a_result(self):
        result = self.plan("2019", "2024", "--tract", "34001000100")
        self.assertEqual(result["decision"], "more_checks_required")
        self.assertEqual(result["boundary_check"]["status"], "one_to_one_full_area")
        self.assertEqual(result["query_parameters"]["for"], "tract:000100")
        self.assertEqual(result["dollar_conversion"]["factor"], "1.23070782")
        self.assertIn("margin_of_error", result["dollar_conversion"]["applies_to"])
        self.assertFalse(result["income_rows_retrieved"])

    def test_unseen_tract_stays_unchecked(self):
        result = self.plan("2019", "2024", "--tract", "25025000100")
        self.assertEqual(result["boundary_check"]["status"], "unchecked")
        self.assertEqual(result["decision"], "more_checks_required")

    def test_markdown_shows_the_same_changed_tract(self):
        result = subprocess.check_output(
            [sys.executable, str(SCRIPT), "2019", "2024", "--tract", "34001001200",
             "--format", "markdown"],
            text=True,
        )
        self.assertIn("# Reconsider the geography", result)
        self.assertIn("34001002300", result)
        self.assertIn("Census tract relationship file", result)

    def test_an_unreviewed_relationship_file_cannot_justify_a_match(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "unreviewed.psv"
            path.write_text("Unreviewed file\n")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "2019", "2024", "--tract", "34001000100",
                 "--nj-relationships", str(path)],
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("do not match the reviewed Census file", result.stderr)

    def test_unreviewed_release_or_different_api_product_exits_with_help(self):
        for source in ("2025", "https://api.census.gov/data/2024/acs/acs1"):
            result = subprocess.run([sys.executable, str(SCRIPT), source, "2019"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("bare ACS 5-year detailed-table API URL", result.stderr)
