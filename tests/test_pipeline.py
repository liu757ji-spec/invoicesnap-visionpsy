import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import backends
from validate import ledger_row, parse_model_answer, validate


class TestPipeline(unittest.TestCase):
    def run_sample(self, name):
        data = parse_model_answer(backends.mock_answer(name))
        return data, validate(data)

    def test_clean_passes(self):
        data, problems = self.run_sample("invoice-clean.png")
        self.assertEqual(problems, [])
        self.assertEqual(ledger_row(data)["total"], 134.36)

    def test_blurry_misread_is_caught(self):
        _, problems = self.run_sample("invoice-blurry.png")
        self.assertTrue(any("!= total" in p for p in problems), problems)

    def test_confusing_passes(self):
        data, problems = self.run_sample("invoice-confusing.png")
        self.assertEqual(problems, [])
        self.assertEqual(data["currency"], "INR")

    def test_fenced_answer_parses(self):
        raw = "```json\n" + json.dumps({"vendor": "X"}) + "\n```"
        self.assertEqual(parse_model_answer(raw)["vendor"], "X")

    def test_null_total_flagged(self):
        data, _ = self.run_sample("invoice-clean.png")
        data["total"] = None
        self.assertTrue(any("total is null" in p for p in validate(data)))


if __name__ == "__main__":
    unittest.main()
