"""Regression cases for the portable calculators and KiCad drill reader."""

from pathlib import Path
import subprocess
import sys
import unittest

if __package__:
    from . import check_eurorack_panel_fit as product
else:
    import check_eurorack_panel_fit as product


SCRIPTS = Path(__file__).resolve().parents[1] / ".agents/skills/eurorack-panel-fit/scripts"


class PanelFitTest(unittest.TestCase):
    def cli(self, script, args, expected):
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPTS / script), *args.split()],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_slot_clearance(self):
        pot = "--tab 1.5 0.7 --width 1.1"
        slot = "--start -0.35 0 --end 0.35 0"
        switch = "--tab 1.6 0.8 --width 1"
        for args, code, clearance in (
            (f"{pot} {slot}", 0, "+0.018493"),
            (f"{pot} {slot} --allowance 0.02", 1, "+0.018493"),
            (f"{pot} --start 0 -0.35 --end 0 0.35", 1, "-0.200000"),
            (f"{pot} --center 3 4 --angle 90 --start 3 4.35 --end 3 3.65", 0, "+0.018493"),
            (f"{pot} --angle 36.86989765 --start -0.28 -0.21 --end 0.28 0.21", 0, "+0.018493"),
            (f"{switch} --start -0.5 0 --end 0.5 0", 1, "+0.000000"),
            (f"{switch} --start 0 -0.5 --end 0 0.5", 1, "-0.300000"),
            ("--tab 0.6 0.8 --width 1.2 --start 0 0 --end 0 0", 0, "+0.100000"),
            ("--tab 0.6 0.8 --center 0.1 0 --width 1 --start 0 0 --end 0 0", 1, "-0.065685"),
        ):
            with self.subTest(args=args):
                out = self.cli("slot_fit.py", args, code)
                self.assertIn(f"Clearance (mm): {clearance}", out)

    def test_connector_examples(self):
        t3k = "--gap 9.8,10,10.2 --mate J1 9.904 12.95 2.03 3.05"
        out = self.cli("connector_fit.py", t3k, 1)
        for value in ("9.904 to 10.92", "-0.104", "3.15", "maximum insertion -0.10", "unknown"):
            self.assertIn(value, out)
        oscillator = "--gap 7.85,8.1,8.35 --mate switch 7.9 10.6 2.3 2.8"
        out = self.cli("connector_fit.py", oscillator, 1)
        self.assertIn("7.9 to 8.3", out)
        self.assertGreaterEqual(out.count("-0.05"), 2)

    def test_mates_share_one_gap(self):
        first = "--mate A 7.9 10.6 2.3 2.8"
        both = f"{first} --mate B 8 10.5 2.4 2.6"
        self.cli("connector_fit.py", f"--gap 8,8.05,8.1 {both}", 0)
        self.cli("connector_fit.py", f"--gap 7.9,8.05,8.2 {both}", 1)
        disjoint = f"--gap 8.1 {first} --mate C 8.4 11 2.3 2.8"
        self.assertIn("empty", self.cli("connector_fit.py", disjoint, 1))

    def test_connector_variation(self):
        for dimensions in ("7.8,7.9,8.2 10.6", "7.9 10.3,10.6,10.7", "7.9 10.5,10.6,11"):
            with self.subTest(dimensions=dimensions):
                self.cli("connector_fit.py", f"--gap 8.1 --mate A {dimensions} 2.3 2.8", 1)

    def test_invalid_dimensions(self):
        slot = "--tab 1 1 --start 0 0 --end 1 0 --width"
        self.cli("slot_fit.py", f"{slot} nan", 2)
        self.cli("slot_fit.py", f"{slot} 0", 2)
        self.cli("slot_fit.py", f"{slot} 2 --allowance -0.1", 2)
        self.cli("connector_fit.py", "--gap 10,9,11 --mate A 8 12 1 3", 2)
        self.cli("connector_fit.py", "--gap 10 --mate A 8 inf 1 3", 2)
        self.cli("connector_fit.py", "--gap 10 --mate A 8 12 3 1", 2)


class DrillTest(unittest.TestCase):
    EXAMPLE = """M48
; FORMAT={-:-/ absolute / metric / decimal}
; #@! TF.FileFunction,Plated,1,4,PTH
METRIC
T1C0.800
T7C1.100
%
G90
T1
X96.38Y-55.25
T7
X96.73Y-55.25G85X96.03Y-55.25
G05
X96.38Y-70.9G85X96.38Y-71.6
M30
"""

    def test_endpoints_and_cutter(self):
        records = list(product.slots(self.EXAMPLE))
        self.assertEqual(records, [
            ((96.73, 55.25), (96.03, 55.25), 1.1),
            ((96.38, 70.9), (96.38, 71.6), 1.1),
        ])
        self.assertEqual(product.match_slot(records, (96.38, 71.25), "RV704"), records[1])

    def test_missing_or_ambiguous_slot(self):
        records = list(product.slots(self.EXAMPLE))
        for entries in ([], records[1:], records * 2):
            with self.assertRaisesRegex(ValueError, "RV701"):
                product.match_slot(entries, (96.38, 55.25), "RV701")

    def test_unsupported_drill_data(self):
        for old, new in (("G90", "G91"), ("METRIC", "INCH"), ("Plated,", "NonPlated,"),
                         ("T7C", "T8C"), ("G85X", "G85")):
            with self.subTest(old=old), self.assertRaises(ValueError):
                list(product.slots(self.EXAMPLE.replace(old, new)))


if __name__ == "__main__":
    unittest.main()
