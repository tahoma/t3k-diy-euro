"""Exercise the portable power calculator through its JSON interface."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/eurorack-power/scripts/rail_budget.py"


def run_budget(mode):
    data = mode if isinstance(mode, str) else json.dumps(mode)
    return subprocess.run([sys.executable, "-B", str(SCRIPT)], input=data,
                          capture_output=True, text=True)


class PowerTest(unittest.TestCase):
    def report(self, mode, status=0):
        result = run_budget(mode)
        self.assertEqual(result.returncode, status, result.stderr)
        return json.loads(result.stdout)

    def test_independent_bipolar_rails_and_series_drop(self):
        rows = self.report({
            "positive": {"v": 12, "loads_ma": {"a": 0.1, "b": 0.2}, "limit_ma": 0.3},
            "negative": {"v": -12, "loads_ma": {}, "limit_ma": 9},
            "protected": {"v": -11.6, "loads_ma": {"amps": 10},
                          "parent": "negative", "iq_ma": 0},
        }, 1)
        self.assertEqual(rows["positive"]["margin_ma"], 0)
        self.assertIs(rows["positive"]["over_limit"], False)
        self.assertIsNone(rows["positive"]["loss_mw"])
        self.assertEqual(rows["protected"]["loss_mw"], 4)
        self.assertEqual(rows["negative"]["total_ma"], 10)
        self.assertEqual(rows["negative"]["margin_ma"], -1)
        self.assertIs(rows["negative"]["over_limit"], True)

    def test_cascade_and_siblings(self):
        rows = self.report({
            "logic": {"parent": "buck", "v": 3.3, "loads_ma": {"CPU": 9.9}, "iq_ma": 0.1},
            "rack": {"v": 12, "loads_ma": {"bias": 2}},
            "buck": {"parent": "rack", "v": 5, "efficiency": 0.8,
                     "loads_ma": {"display": 10}, "limit_ma": 500},
            "analog": {"parent": "rack", "v": 11.7, "iq_ma": 0, "loads_ma": {"amps": 6}},
        })
        self.assertEqual(rows["logic"]["loss_mw"], 17.33)
        self.assertEqual(rows["buck"]["total_ma"], 20)
        self.assertEqual(rows["buck"]["margin_ma"], 480)
        self.assertEqual(rows["buck"]["loss_mw"], 25)
        self.assertAlmostEqual(rows["buck"]["input_ma"], 125 / 12)
        self.assertAlmostEqual(rows["rack"]["total_ma"], 8 + 125 / 12)
        self.assertIsNone(rows["rack"]["margin_ma"])

    def test_incomplete_subtree_still_exceeds_limit(self):
        rows = self.report({
            "rack": {"v": 12, "loads_ma": {}, "limit_ma": 5},
            "buck": {"v": 5, "parent": "rack", "efficiency": 0.8, "limit_ma": 500,
                     "loads_ma": {"display": 9}},
            "logic": {"v": 3.3, "parent": "buck", "iq_ma": 1, "loads_ma": {"CPU": None}},
            "direct": {"v": 11, "parent": "rack", "iq_ma": 0, "loads_ma": {"bias": 1}},
        }, 1)
        for key in ("rack", "buck", "logic"):
            for field in ("total_ma", "margin_ma", "input_ma", "loss_mw"):
                self.assertIsNone(rows[key][field])
        self.assertIsNone(rows["buck"]["over_limit"])
        self.assertEqual(rows["buck"]["known_ma"], 10)
        self.assertAlmostEqual(rows["rack"]["known_ma"], 1 + 62.5 / 12)
        self.assertIs(rows["rack"]["over_limit"], True)
        self.assertEqual(rows["direct"]["total_ma"], 1)

    def test_unknown_is_distinct_from_zero(self):
        rows = self.report({
            "rail": {"v": 12, "loads_ma": {"probe": None}, "limit_ma": 10},
            "idle": {"v": -12, "loads_ma": {"probe": 0}, "limit_ma": 10},
        })
        self.assertEqual(rows["rail"]["known_ma"], 0)
        self.assertIsNone(rows["rail"]["total_ma"])
        self.assertIsNone(rows["rail"]["over_limit"])
        self.assertEqual(rows["idle"]["total_ma"], 0)
        self.assertEqual(rows["idle"]["margin_ma"], 10)

    def test_invalid_input(self):
        source = {"v": 12, "loads_ma": {}}
        child = {"v": 5, "parent": "rack", "loads_ma": {"drive": 10}}
        invalid = [
            {}, '{"rack":{"v":12,"loads_ma":{"x":1,"x":2}}}',
            {"rack": source, "rail": child},
            {"rack": {**source, "parent": "a", "iq_ma": 0},
             "a": {**source, "parent": "rack", "iq_ma": 0}},
        ]
        for change in ({"v": -5}, {"v": 13}, {"v": 0}, {"parent": "missing"},
                       {"efficiency": 0}, {"efficiency": 80}, {"iq_ma": 1},
                       {"loads_ma": {}}, {"limit_ma": -1}, {"limit_mA": 1}):
            invalid.append({"rack": source, "rail": {**child, "efficiency": 0.8, **change}})
        for value in (-1, True, "5", float("inf"), float("nan")):
            invalid.append({"rack": {"v": 12, "loads_ma": {"x": value}}})
        for mode in invalid:
            with self.subTest(mode=mode):
                result = run_budget(mode)
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertFalse(result.stdout)
                self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
