import unittest

from jsonschema import ValidationError
from validate import load, validate


class AtlasTest(unittest.TestCase):
    def setUp(self):
        self.data = load()
        self.first, self.second = self.data["concepts"][:2]

    def test_current_data(self):
        self.assertTrue(validate(self.data))

    def test_invalid_changes(self):
        cases = [
            (self.first, "id", self.second["id"]),
            (self.first, "aliases", [self.second["name"]]),
            (self.first, "definition", " "),
            (self.first, "references", ["missing"]),
            (self.first, "area", 999),
            (self.first, "review", "Verified"),
            (self.data["relationships"][0], "target", "unknown"),
            (self.data["questions"][0], "answer", "unknown"),
        ]
        for obj, key, value in cases:
            with self.subTest(key=key):
                before = obj[key]
                obj[key] = value
                with self.assertRaises((ValueError, ValidationError)):
                    validate(self.data)
                obj[key] = before

    def test_translation_review_must_match_text(self):
        key = self.first["id"]
        self.data["zhReviews"][key] = dict(reviewer="test", date="2026-01-01",
            english=self.first["definition"], chinese=self.data["zh"][key], scope="test")
        validate(self.data)
        self.data["zh"][key] += "修改"
        with self.assertRaisesRegex(ValueError, "Stale translation"):
            validate(self.data)

    def test_unreviewed_translation_cannot_be_verified(self):
        entry = next(x for x in self.data["concepts"] if x["review"] == "Source checked")
        entry["review"] = "Verified"
        with self.assertRaisesRegex(ValueError, "Missing translation review"):
            validate(self.data)

    def test_review_ledger(self):
        import csv
        from pathlib import Path
        from validate import candidates

        def rows(name):
            with (Path(__file__).parent / "_review" / (name + ".csv")).open(encoding="utf8") as f:
                return list(csv.DictReader(f))

        entries = {x["id"]: x for x in self.data["concepts"]}
        pairs = rows("overlaps")
        self.assertEqual([(x["first"], x["second"]) for x in pairs], candidates(list(entries.values())))
        self.assertTrue(all(x["rationale"] for x in pairs))
        for x in rows("translations"):
            self.assertEqual(self.data["zh"][x["id"]], x["proposed_chinese"])
        for x in rows("passages"):
            self.assertIn(x["reference"], entries[x["id"]]["references"])
            self.assertEqual(self.data["references"][x["reference"]]["url"], x["url"])
            if x["assessment"] == "Source checked":
                self.assertIn(x["locator"], entries[x["id"]]["reviewNote"]["scope"])

    def test_release_compatibility(self):
        import subprocess
        import json
        import re
        html = subprocess.check_output(["git", "show", "86691f3:index.html"]).decode()
        old = json.loads(re.search(r'id="content" type="application/json">(.*?)</script>', html).group(1))
        for key in ("taxonomy", "mesh", "questions"):
            self.assertEqual(old[key], self.data[key])
        for key, ref in old["references"].items():
            self.assertEqual(ref, self.data["references"][key])
        self.assertEqual(old["relationships"], self.data["relationships"][:len(old["relationships"])])
        for before, current in zip(old["concepts"], self.data["concepts"], strict=True):
            for key in ("id", "name", "aliases", "topic", "area", "edition"):
                self.assertEqual(before.get(key), current.get(key))
            self.assertTrue(set(before["references"]) <= set(current["references"]))
            self.assertIn(current["review"], ("Draft", "Source checked"))
        self.assertFalse(self.data["zhReviews"])
        self.assertFalse(any(k.startswith("reading-") for k in self.data["references"]))
