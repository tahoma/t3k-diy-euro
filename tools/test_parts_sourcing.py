"""Exercise the portable order calculator without a supplier connection."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] / ".agents/skills"
          / "eurorack-parts-sourcing/scripts/order_line.py")


class OrderLineTest(unittest.TestCase):
    def run_line(self, args, expected=0):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args.split()],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        if expected == 2:
            self.assertNotIn("Traceback", result.stderr)
            return
        return json.loads(result.stdout)

    def test_more_packs_cost_less(self):
        result = self.run_line("--need 17 --on-hand 2 --pack 2 --moq 3 --multiple 2 "
                               "--stock 12 --price 10=0.90 --price 1=1.20")
        self.assertEqual(result["minimum_order"]["line_total"], "9.60")
        extra = result["cheaper_in_stock_order"]
        self.assertEqual((extra["sale_units"], extra["pieces_left"], extra["line_total"]),
                         (10, 5, "9.00"))

    def test_apply_break_after_rounding_and_charge_fee_once(self):
        result = self.run_line("--need 13 --pack 3 --moq 7 --multiple 4 --stock 8 "
                               "--price 1=2.00 --price 8=1.235 --fee 0.15")
        order = result["minimum_order"]
        self.assertEqual((order["sale_units"], order["pieces_bought"], order["pieces_left"]),
                         (8, 24, 11))
        self.assertEqual(order["line_total"], "10.030")

    def test_lower_unit_price_cannot_fill_minimum(self):
        result = self.run_line("--need 15 --pack 1 --moq 100 --multiple 100 "
                               "--stock 95 --price 1=0.09", 1)
        order = result["minimum_order"]
        self.assertEqual((order["short_sale_units"], order["line_total"]), (5, "9.00"))

    def test_no_order_with_sufficient_inventory(self):
        result = self.run_line("--need 3 --on-hand 4 --pack 10 --moq 2 --multiple 1 "
                               "--price 2=1.80 --fee 3")
        order = result["minimum_order"]
        self.assertEqual((order["sale_units"], order["pieces_left"], order["line_total"]),
                         (0, 1, "0"))

    def test_stock_limits_and_unknowns(self):
        terms = "--need 1 --pack 1 --moq 1 --multiple 1 --price 1=2 --price 3=0.5"
        for suffix, short in [("", None), (" --stock 0", 1), (" --stock 2", 0)]:
            with self.subTest(suffix=suffix):
                result = self.run_line(terms + suffix, 0 if short == 0 else 1)
                self.assertEqual(result["minimum_order"]["short_sale_units"], short)
                self.assertNotIn("cheaper_in_stock_order", result)

    def test_paired_headers_at_stock_boundary(self):
        terms = "--pack 1 --moq 1 --multiple 1 --stock 155 --price 1=3.147"
        for builds, short in [(77, 0), (78, 1), (100, 45)]:
            with self.subTest(builds=builds):
                result = self.run_line(f"--need {2 * builds} " + terms, int(short > 0))
                self.assertEqual(result["minimum_order"]["short_sale_units"], short)

    def test_invalid_or_incomplete_offer(self):
        for bad in ["--price 1=NaN", "--price 2=1.00", "--price 1=-2.00",
                    "--price 1=1 --price 1=2", "--price 1=1 --multiple 0",
                    "--price 1=1 --stock -1", "--price 1=1 --pack 0"]:
            with self.subTest(bad=bad):
                self.run_line("--need 1 --pack 1 --moq 1 --multiple 1 " + bad, 2)


if __name__ == "__main__":
    unittest.main()
