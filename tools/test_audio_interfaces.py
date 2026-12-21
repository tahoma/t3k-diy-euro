"""Exercise the portable voltage screen and the separate product calculation."""

import json
import math
from pathlib import Path
import subprocess
import sys
import unittest

import review_audio_interfaces as product


SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/eurorack-audio-interfaces/scripts/headroom.py"


class HeadroomTest(unittest.TestCase):
    def run_case(self, *args, status=0):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        if status != 2:
            return json.loads(result.stdout)

    def test_units_and_crest_factor(self):
        for wave, crest in (("sine", math.sqrt(2)), ("triangle", math.sqrt(3)), ("square", 1)):
            for flag, value in (("--peak", .775 * crest), ("--vpp", 1.55 * crest), ("--rms", .775)):
                case = self.run_case("--wave", wave, flag, str(value), "--node", "ac", "-2", "0", "-3", "3")
                self.assertAlmostEqual(case["source"]["dBu"], 0)
                self.assertAlmostEqual(case["nodes"]["ac"]["rms_v"], 1.55)
                self.assertAlmostEqual(case["nodes"]["ac"]["pp_v"], 3.1 * crest)

    def test_loaded_gain_and_source_referred_ranking(self):
        # The divider has less local reserve but can accept a higher source level.
        case = self.run_case("--wave", "sine", "--vpp", "20",
                             "--node", "divider", "-0.1", "0", "-1.1", "1.1",
                             "--node", "driver", "1.0082", "0", "-10.7", "10.7",
                             "--node", "buffer", "1.047", "0", "-10.7", "10.7")
        self.assertEqual(case["limiting_known"], ["buffer"])
        self.assertAlmostEqual(case["nodes"]["driver"]["margin_v"], .618)
        self.assertAlmostEqual(case["nodes"]["buffer"]["source_peak_limit_v"], 10.7 / 1.047)

    def test_coherent_mixer_and_asymmetric_window(self):
        args = ("--wave", "sine", "--rms", "1", "--node", "sum")
        for gain, status in (("-.75", 0), ("-1.5", 1)):
            case = self.run_case(*args, gain, "2.5", ".35", "4.50", status=status)
            row = case["nodes"]["sum"]
            self.assertEqual(row["limiting_side"], "high")
            self.assertAlmostEqual(row["margin_v"], 2 - math.sqrt(2) * abs(float(gain)))
            self.assertAlmostEqual(row["min_v"], 2.5 - math.sqrt(2) * abs(float(gain)))

    def test_cancellation_still_checks_dc(self):
        args = ("--wave", "sine", "--peak", "1", "--node", "sum", "0")
        ok = self.run_case(*args, "2.5", ".35", "4.5")
        self.assertIsNone(ok["nodes"]["sum"]["dBu"])
        self.assertEqual(ok["limiting_known"], [])
        self.assertEqual(ok["unknown"], [])
        clipped = self.run_case(*args, ".2", ".35", "4.5", status=1)
        self.assertEqual(clipped["exceeded"], ["sum"])
        self.assertIsNone(clipped["nodes"]["sum"]["source_peak_limit_v"])

    def test_unknown_limit_never_passes_or_masks_failure(self):
        args = ("--wave", "sine", "--peak", "1", "--node", "adc", "1", "0", "?", "?")
        case = self.run_case(*args, status=3)
        self.assertEqual(case["unknown"], ["adc"])
        self.assertIsNone(case["nodes"]["adc"]["margin_v"])
        case = self.run_case(*args, "--node", "out", "-1", "-.1", "-1", "2", status=1)
        self.assertEqual(case["exceeded"], ["out"])
        self.assertEqual(case["nodes"]["out"]["limiting_side"], "low")

    def test_exact_boundary_and_tie(self):
        case = self.run_case("--wave", "square", "--peak", ".1",
                             "--node", "a", "3", "0", "-.3", ".3",
                             "--node", "b", "1", "0", "-1", ".1")
        self.assertEqual(case["limiting_known"], ["a", "b"])
        self.assertEqual(case["nodes"]["a"]["margin_v"], 0)

    def test_bad_inputs(self):
        for bad in ["0", "-1", "NaN", "inf"]:
            self.run_case("--wave", "sine", "--peak", bad,
                          "--node", "a", "1", "0", "-1", "1", status=2)
        for node in ["x 1 0 1 1", "x inf 0 0 1", "x 1 0 ? 1", "x 1 0 0 1 --node x 2 0 0 1"]:
            self.run_case("--wave", "sine", "--vpp", "1", "--node", *node.split(), status=2)


class ProductTest(unittest.TestCase):
    def test_loaded_divider_and_normal(self):
        adc, dac = product.gains(product.DIRECT, 5000)
        self.assertAlmostEqual(adc, .1 * 5000 / (5000 + 1300 * 200 / 1500))
        self.assertAlmostEqual(dac, 10 / 1.0082)
        normal = product.gains(product.DIRECT + product.NORMAL, 5000)
        self.assertAlmostEqual(normal[0], adc)
        self.assertAlmostEqual(product.dry_range(False, (4000, 6000))[0], -.93565, places=5)
        self.assertAlmostEqual(product.dry_range(True, (5000,))[1], .13732, places=5)

    def test_driver_current_includes_feedback_and_cable(self):
        amp, dac, amps = product.output(0, 0)
        self.assertAlmostEqual(amp, 10.082)
        self.assertAlmostEqual(dac, 1.0082)
        self.assertAlmostEqual(amps, .001 + 10.082 / 100000)
        self.assertAlmostEqual(product.output(20000, 2e-9)[2], .0027629, places=7)


if __name__ == "__main__":
    unittest.main()
