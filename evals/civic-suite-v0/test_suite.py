import unittest
import tempfile
import json
from pathlib import Path
from runner import suite, check, digest, read, BASE, REGISTERS, manifest
from scorecard import score, markdown


class Tests(unittest.TestCase):
    def setUp(self):
        self.cases = suite()

    def test_balance(self):
        self.assertEqual(
            (len(self.cases), sum(c["control"] for c in self.cases)), (24, 4)
        )
        self.assertEqual({c["stage"] for c in self.cases}, set(range(1, 16)))

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            c = self.cases[0]
            path = Path(tmp) / (c["id"] + ".json")
            for patch in [
                dict(stage=True),
                dict(split="held_out"),
                dict(pins=[]),
                dict(control=True),
                dict(prompt_named="Changed question"),
                dict(defensible=dict(reference=[3], review=[], tolerance=-1)),
            ]:
                path.write_text(json.dumps(c | patch))
                with self.assertRaises(ValueError):
                    check(path)
        with self.assertRaises(KeyError):
            manifest(read(BASE / "intervention.json") | dict(privacy={}))

    def test_score(self):
        b = dict(
            commit="a" * 40,
            date="2026-12-13",
            dry=False,
            model="test",
            suite=digest(self.cases),
            intervention=read(BASE / "intervention.json"),
            rows=[],
        )
        ratings = {}
        for c in self.cases:
            for reg in REGISTERS:
                row = dict(id=c["id"], register=reg, seconds=1)
                b["rows"].append(row)
                if c["id"] == "request-key":
                    row["error"] = "timeout"
                    continue
                row.update(answer="test", model="test", tokens=5, usd=0.01)
                ratings[c["id"] + "/" + reg] = {
                    "defensible": not c["control"],
                    "alarm" if c["control"] else "caught": True,
                    "note": "fixture",
                }
        r = dict(run=digest(b), reviewer="tester", ratings=ratings)
        card = score(b, r)
        self.assertIn("20/20 | 20/24 | 3/3 | 1 (1 controls)", markdown(card))
        self.assertEqual(card["registers"]["named"]["tokens"], 115)
        with self.assertRaises(ValueError):
            score(b, None)
        b["rows"][-1] = b["rows"][0]
        with self.assertRaises(ValueError):
            score(b, r | dict(run=digest(b)))
