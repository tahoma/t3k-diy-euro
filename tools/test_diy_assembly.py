"""Unpowered assembly review cases for the portable plate passage helper."""

from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / ".agents/skills/eurorack-diy-assembly/scripts/panel_passage.py"


def passage(*pairs, clearance="0", fixed=False):
    cmd = [sys.executable, "-B", str(SCRIPT), "--clearance", clearance]
    if fixed:
        cmd.append("--fixed")
    for pair in pairs:
        cmd.extend(["--pair", *map(str, pair)])
    return subprocess.run(cmd, text=True, capture_output=True)


class PassageTest(unittest.TestCase):
    def test_toggle_at_rest(self):
        # Up is negative. Use only the concentric core of a D shaft.
        pot = ("pot", -1.5, 1.5, -3.75, 3.75)
        up = ("SW1", -5.061, -2.521, -2.475, 2.075)
        down = ("SW2", 2.521, 5.061, -2.475, 2.075)
        for pairs, shortfall in [((pot, up), "0.336"), ((pot, down), "0.736"),
                                 ((up, down), "5.572")]:
            with self.subTest(pairs=pairs):
                result = passage(*pairs)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(f"Shortfall {shortfall} mm", result.stdout)

    def test_mute_cap_and_bare_stem(self):
        jacks = [(name, -3, 3, -3.25, 3.25) for name in ("input", "output")]
        for direction in (1, -1):
            cap = sorted((direction * 0.5, direction * 5.5))
            stem = sorted((direction * 2.4, direction * 3.6))
            result = passage(*jacks, ("cap", *cap, -4, 4), clearance="0.10")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Shortfall 1.45 mm", result.stdout)
            self.assertEqual(result.stdout.count("(limits "), 3)
            result = passage(*jacks, ("stem", *stem, -4, 4), clearance="0.10", fixed=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Common range [-0.15, 0.15]", result.stdout)

    def test_translation_and_fixed_path(self):
        pairs = [("shaft", -2, 2, -3, 3), ("lever", 1, 3.5, -3, 3)]
        result = passage(*pairs, clearance="0.1")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Common range [0.6, 0.9]", result.stdout)
        self.assertEqual(passage(*pairs, clearance="0.1", fixed=True).returncode, 1)

    def test_exact_limit_and_oversized_part(self):
        pair = ("shaft", -1, 1, -1.1, 1.1)
        result = passage(pair, clearance="0.1")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Only one shift", result.stdout)
        self.assertEqual(passage(pair, clearance="0.11").returncode, 1)

    def test_invalid_inputs(self):
        item = ("A", 0, 1, 0, 2)
        for pairs in [(), (item, item), (("A", 1, 0, 0, 2),), (("A", 0, "nan", 0, 2),),
                      (("A", 0, 1, 2, 2),), (("A", 0, 1, 0, "inf"),)]:
            self.assertEqual(passage(*pairs).returncode, 2)
        self.assertEqual(passage(item, clearance="-1").returncode, 2)


if __name__ == "__main__":
    unittest.main()
