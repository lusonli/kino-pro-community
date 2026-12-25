import copy
import json
import unittest
from pathlib import Path
from tools.validate_plan import validate
from tools.build_plugin import validate_package

ROOT = Path(__file__).resolve().parents[1]

class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / "examples/bronze-key.json").read_text(encoding="utf-8"))

    def test_valid(self):
        self.assertEqual(validate(self.plan), [])

    def test_bad_total(self):
        self.plan["duration_seconds"] = 9
        self.assertTrue(any("Timeline ends" in e for e in validate(self.plan)))

    def test_missing_ref(self):
        self.plan["shots"][0]["references"] = ["image2"]
        self.assertTrue(any("unknown reference" in e for e in validate(self.plan)))

    def test_duplicate_ref(self):
        self.plan["references"] *= 2
        self.assertTrue(any("Duplicate reference" in e for e in validate(self.plan)))

    def test_continuous_take_two_shots(self):
        self.plan["shots"] *= 2
        self.assertTrue(any("exactly one" in e for e in validate(self.plan)))

    def test_valid_multi_shot(self):
        self.plan["continuous_take"] = False
        second = copy.deepcopy(self.plan["shots"][0])
        self.plan["shots"][0]["end_seconds"] = 4
        second["start_seconds"] = 4
        self.plan["shots"].append(second)
        self.assertEqual(validate(self.plan), [])

    def test_gap(self):
        self.plan["shots"][0]["start_seconds"] = 1
        self.assertTrue(any("gap or overlap" in e for e in validate(self.plan)))

    def test_missing_end_state(self):
        self.plan["shots"][0]["end_state"] = ""
        self.assertTrue(any("missing end_state" in e for e in validate(self.plan)))

    def test_non_numeric_boolean(self):
        self.plan["duration_seconds"] = True
        self.assertTrue(any("finite and positive" in e for e in validate(self.plan)))

    def test_bad_shape(self):
        self.assertEqual(validate([]), ["Plan must be a JSON object."])

    def test_package(self):
        validate_package()

if __name__ == "__main__":
    unittest.main()
