"""Review cases for the standalone footprint exclusion inventory."""

import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from uuid import UUID


SCRIPT = (Path(__file__).resolve().parents[1] / ".agents/skills/eurorack-kicad-verification"
          / "scripts/footprint_exclusions.py")
RULE = "lib_footprint_mismatch"


def marker(number, excluded=False):
    return {"type": RULE, "excluded": excluded, "comment": "old note" if excluded else "",
            "items": [{"uuid": str(UUID(int=number)), "description": f"Footprint J{number}"}]}


class ExclusionTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.project = root / "fixture.kicad_pro"
        self.report = root / "all.json"
        self.prior = root / "prior.json"
        saved = [[f"{RULE}|0|0|{UUID(int=n)}|{UUID(int=0)}", f"J{n}, review"]
                 for n in (1, 2, 3)]
        self.project.write_text(json.dumps({"board": {"design_settings": {"drc_exclusions": saved}}}))
        self.data = {"kicad_version": "10.0.9", "source": "fixture.kicad_pcb",
                     "included_severities": ["error", "warning", "exclusion"],
                     "ignored_checks": [], "violations": [marker(1, True), marker(2), marker(4)]}
        self.prior.write_text(json.dumps(dict(self.data, violations=[marker(n, True) for n in (1, 2, 3)])))

    def invoke(self, *args):
        self.report.write_text(json.dumps(self.data))
        return subprocess.run([sys.executable, "-B", SCRIPT, self.project, self.report, *args],
                              text=True, capture_output=True, cwd=self.project.parent)

    def test_saved_applied_and_previous_are_distinct(self):
        result = self.invoke("--prior", self.prior)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = list(csv.DictReader(result.stdout.splitlines()))
        self.assertEqual([(r["item"], r["prior"], r["current"], r["saved"]) for r in rows], [
            ("Footprint J1", "excluded", "excluded", "yes"),
            ("Footprint J2", "excluded", "active", "yes"),
            ("Footprint J3", "excluded", "absent", "yes"),
            ("Footprint J4", "absent", "active", "no"),
        ])
        self.assertEqual(rows[1]["saved_reason"], "J2, review")
        self.assertEqual(rows[1]["reported_reason"], "")
        self.assertEqual(rows[1]["prior_reason"], "old note")

    def test_no_baseline(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({r["prior"] for r in csv.DictReader(result.stdout.splitlines())}, {"unknown"})

    def test_incomplete_or_ambiguous_inputs(self):
        for key, value in (("source", "other.kicad_pcb"), ("included_severities", ["error", "warning"]),
                           ("violations", [marker(1), marker(1)]), ("ignored_checks", [{"key": RULE}])):
            with self.subTest(key=key):
                original = self.data[key]
                self.data[key] = value
                result = self.invoke()
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.data[key] = original


if __name__ == "__main__":
    unittest.main()
