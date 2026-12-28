"""Lookup must answer ordinary questions, and stay quiet when it has nothing."""

import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "mcp"))
from guide import LIMIT, Guide, compare  # noqa: E402
from record import record  # noqa: E402


class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guide = Guide()
        cls.ix = cls.guide.ix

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
        listed = next(d for d in self.ix.datasets if d["coverage"] == "listed only")
        self.assertIn("has not examined", self.guide.start("anything", listed["slug"]))

    def test_every_pack_is_found_by_its_title(self):
        for slug in self.ix.packs:
            title = next(d["title"] for d in self.ix.datasets if d["slug"] == slug)
            self.assertIn(slug, [d["slug"] for d in self.ix.find_datasets(title, 3)])

    def test_start_offers_choices_then_details(self):
        first = self.guide.start("How many people died in traffic crashes in Ohio?")
        self.assertIn("nhtsa-fars", first)
        self.assertLess(len(first), LIMIT)
        second = self.guide.start("How many people died in traffic crashes in Ohio?", "nhtsa-fars")
        for part in ("QUESTION: How many people died in traffic crashes in Ohio?", "GET THE FILE", "ONE ROW IS", "WATCH FOR", "CHECK YOUR TOTAL"):
            self.assertIn(part, second)

    def test_every_reply_is_short_and_keeps_the_question(self):
        for d in self.ix.datasets:
            for offline in (False, True):
                text = self.guide.start("How has this changed in my county since 2019?", d["slug"], offline)
                self.assertLessEqual(len(text), LIMIT, d["slug"])
                self.assertIn("How has this changed in my county", text)

    def test_says_when_it_has_nothing(self):
        self.assertIn("Kickstand has nothing for this", self.guide.start("zxqv wplk"))
        self.assertIn("no dataset called", self.guide.start("x", "not-a-dataset"))

    def test_offline_gives_no_download(self):
        text = self.guide.start("crash deaths", "nhtsa-fars", offline=True)
        self.assertNotIn("GET THE FILE", text)

    def test_clean_tables_are_used_when_present(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "nhtsa-fars").mkdir()
            (Path(t) / "nhtsa-fars" / "READY.md").write_text("x")
            self.assertIn("CLEAN TABLES", Guide(self.ix, t).start("crash deaths", "nhtsa-fars"))

    def test_recognizes_files(self):
        for names, slug in (
            (["FARS2025NationalCSV.zip"], "nhtsa-fars"),
            (["acsdt5y2024-b25010.dat"], "acs-5year"),
            (["acsdt1y2025-b19013.dat"], "acs-1year"),
            (["eo3.csv"], "irs-form-990-eo-bmf"),
            (["download.csv disasterNumber,declarationTitle,ihProgramDeclared,state"], "fema-disaster-declarations"),
        ):
            self.assertEqual([d["slug"] for d in self.guide.from_files(names)], [slug], names)
        self.assertEqual(self.guide.from_files(["budget.csv", "notes.txt"]), [])

    def test_lookup_words_name_real_datasets(self):
        known = set(self.guide.known)
        self.assertEqual(set(self.guide.words), known)
        for slug, w in self.guide.words.items():
            self.assertTrue(w["say"], slug)
            self.assertTrue({n["instead"] for n in w["not_for"] if n["instead"]} <= known, slug)

    def test_compare_survey_estimates(self):
        self.assertIn("could be survey noise", compare(2.56, 0.04, 2.59, 0.05))
        self.assertIn("fall is larger", compare(2.59, 0.04, 2.47, 0.03))
        self.assertIn("could be survey noise", compare(10, 1, 11.5, 1, confidence=95))
        self.assertIn("rise is larger", compare(10, 1, 11.5, 1))
        with self.assertRaises(ValueError):
            compare(1, -555555555, 2, 1)

    def test_record_catches_a_wrong_answer(self):
        with tempfile.TemporaryDirectory() as t:
            data, script = Path(t) / "a.csv", Path(t) / "s.py"
            data.write_text("n\n1\n2\n")
            script.write_text(f"import csv\nprint('sum', sum(int(r['n']) for r in csv.DictReader(open({str(data)!r}))))\n")
            self.assertTrue(record(script, [data], answer="3")[1]["answer_printed"])
            self.assertFalse(record(script, [data], answer="4")[1]["answer_printed"])

    def test_record_lists_what_was_read_and_flags_a_cut_file(self):
        with tempfile.TemporaryDirectory() as t:
            whole = gzip.compress(b"a\n" + b"".join(b"%d\n" % (n * 7919 % 1000) for n in range(20000)))
            for name, content, ok in (("whole.csv.gz", whole, True), ("cut.csv.gz", whole[: len(whole) // 2], False)):
                data, script = Path(t) / name, Path(t) / "s.py"
                data.write_bytes(content)
                script.write_text(f"import gzip\nn = 0\ntry:\n    for _ in gzip.open({str(data)!r}): n += 1\nexcept EOFError:\n    pass\nopen({str(Path(t) / 'made.txt')!r}, 'w').write('x')\nprint('rows')\n")
                text, facts = record(script, [])
                self.assertEqual([Path(f).name for f in facts["files"]], [name])
                self.assertEqual(facts["files_whole"], ok)
                self.assertEqual("NOT WHOLE" in text, not ok)
                self.assertIn("does not show that the answer is right", text)

    def test_record_puts_a_printed_warning_first(self):
        with tempfile.TemporaryDirectory() as t:
            script = Path(t) / "s.py"
            script.write_text("print('WARNING: file is truncated')\nprint(3)\n")
            self.assertFalse(record(script, [], answer="3")[1]["no_warnings"])

    def test_server_answers(self):
        calls = [("kickstand_start", {"question": "county wages by industry"}), ("kickstand_compare", {"old": 1, "old_margin": 0.1, "new": 2, "new_margin": 0.1})]
        lines = "".join(json.dumps({"jsonrpc": "2.0", "id": n, "method": "tools/call", "params": {"name": c, "arguments": a}}) + "\n" for n, (c, a) in enumerate(calls))
        out = subprocess.run([sys.executable, str(ROOT / "mcp/kickstand_mcp.py")], input=lines, capture_output=True, text=True, check=True).stdout.splitlines()
        self.assertIn("bls-qcew", json.loads(out[0])["result"]["content"][0]["text"])
        self.assertIn("larger than survey noise", json.loads(out[1])["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
