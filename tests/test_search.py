"""Lookup must answer ordinary questions, and stay quiet when it has nothing."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mcp"))
from search import Index  # noqa: E402


class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ix = Index()

    def test_ordinary_words_find_notes(self):
        for query, slug in (
            ("compare ACS years", "acs-5year"),
            ("suppressed employment QCEW", "bls-qcew"),
            ("homicides in Chicago", "chi-ijzp-q8t2"),
            ("FEC contributions double counting", "fec-bulk"),
            ("flood claims", "openfema-nfip"),
        ):
            notes = self.ix.find_notes(query)
            self.assertTrue(notes, query)
            self.assertEqual(notes[0]["dataset"], slug, query)

    def test_nonsense_returns_nothing(self):
        self.assertEqual(self.ix.find_datasets("zxqv wplk"), [])
        self.assertEqual(self.ix.find_notes("zxqv wplk"), [])

    def test_unexamined_dataset_says_so(self):
        listed = [d for d in self.ix.datasets if d["coverage"] == "listed only"]
        found = self.ix.start(listed[0]["title"], 5)
        self.assertTrue(any("warning" in d for d in found))

    def test_every_pack_is_found_by_its_title(self):
        for slug in self.ix.packs:
            title = next(d["title"] for d in self.ix.datasets if d["slug"] == slug)
            self.assertIn(slug, [d["slug"] for d in self.ix.find_datasets(title, 3)])

    def test_server_answers_start(self):
        call = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "kickstand_start", "arguments": {"question": "county wages by industry"}}}
        out = subprocess.run([sys.executable, str(ROOT / "mcp/kickstand_mcp.py")], input=json.dumps(call) + "\n", capture_output=True, text=True, check=True).stdout
        self.assertTrue(json.loads(json.loads(out)["result"]["content"][0]["text"])["datasets"])


if __name__ == "__main__":
    unittest.main()
