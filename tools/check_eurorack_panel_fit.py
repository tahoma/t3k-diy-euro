#!/usr/bin/env python3
"""Screen product pot slots and the shared J1/J2/J3 gap using the panel fit skill."""

import argparse
from decimal import Decimal
import json
import math
from pathlib import Path
import re
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "hardware/panel/concept/wide-placement"
sys.path.insert(0, str(ROOT / ".agents/skills/eurorack-panel-fit/scripts"))
import connector_fit
import slot_fit


# Candidate dimensions from docs/eurorack/panel-fit-review.md. The sharp tab is
# a model approximation, and reach is measured to the socket entrance at gap 0.
TAB = (1.50, 0.70)
TAB_PITCH = 9.60
REGISTRATION = 0.01
POINT = r"X(-?\d+(?:\.\d+)?)Y(-?\d+(?:\.\d+)?)"


def slots(text):
    """Read only KiCad metric decimal absolute G85 slots. Restore downward Y."""
    lines = text.splitlines()
    if (not {"METRIC", "G90", "M30"}.issubset(lines) or "G91" in lines
            or "TF.FileFunction,Plated," not in text or "absolute / metric / decimal" not in text):
        raise ValueError("expected separate plated KiCad absolute metric decimal drills")
    tools = {}
    width = None
    for line in lines:
        if line.startswith(";"):
            continue
        if match := re.fullmatch(r"(T\d+)C(\d+\.\d+)", line):
            tools[match[1]] = float(match[2])
        elif line.startswith("T"):
            width = tools.get(line)
        elif "G85" in line:
            record = re.fullmatch(POINT + "G85" + POINT, line)
            if not record or not width or not math.isfinite(width):
                raise ValueError(f"unsupported slot or missing cutter for {line!r}")
            x1, y1, x2, y2 = map(float, record.groups())
            yield (x1, -y1), (x2, -y2), width


def match_slot(records, center, label):
    matches = []
    for a, b, width in records:
        midpoint = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if math.dist(center, midpoint) <= REGISTRATION + 1e-12:
            matches.append((a, b, width))
    if len(matches) != 1:
        raise ValueError(f"{label} needs one G85 slot within {REGISTRATION} mm, found {len(matches)}")
    return matches[0]


def check_tabs(variant, records, layout, study):
    x0, y0 = layout["pcb_datum_mm"]
    x0 -= layout[variant]["width_mm"] / 2
    failures = total = 0
    for row, y in enumerate(study["parameter_rows_mm"]):
        for col, x in enumerate(study["parameter_columns_mm"][variant]):
            ref = f"RV{701 + 3 * row + col}"
            for side, shift in (("left", -TAB_PITCH / 2), ("right", TAB_PITCH / 2)):
                total += 1
                center = (x0 + x + shift, y0 + y)
                label = f"{variant} {ref} {side}"
                a, b, width = match_slot(records, center, label)
                gap = slot_fit.clearance(TAB, center, 0, a, b, width)
                horizontal = a[1] == b[1] and a[0] != b[0]
                direction = "X" if horizontal else "Y" if a[0] == b[0] else "oblique"
                failed = not horizontal or gap <= 0
                failures += failed
                print(f"{label}: {direction} {math.dist(a, b) + width:.3f} x {width:.3f} mm, "
                      f"model clearance {gap:+.6f} mm" + (" FAIL" if failed else ""))
    if total != 12:
        raise ValueError(f"{variant} expected six pairs of pot tabs")
    print(f"{variant}: {failures}/{total} slots conflict with the model or expected X direction")
    return failures


def check_stack(stack):
    length = stack["standoff"]["length_mm"]
    mates = [(m["ref"], m["contacts"]) for m in stack["mates"]]
    if length != 10 or sorted(mates) != [("J1", 22), ("J2", 14), ("J3", 14)]:
        raise ValueError("review the standoff and mate assumptions for the changed stack")
    # Würth 970100244, DWM -210 and SLM. The SLM drawing sets the insertion limits.
    socket = Decimal("4.57")
    housing = Decimal("5.334") + socket
    reach = Decimal("8.38") + socket
    args = ["--gap", f"{length - 0.20:.2f},{length:.2f},{length + 0.20:.2f}"]
    for ref, _ in mates:
        args.extend(["--mate", ref, str(housing), str(reach), "2.03", "3.05"])
    return connector_fit.main(args)


def export_drills(board, directory):
    # Keep any KiCad project state beside a temporary copy.
    for source in (board, board.with_suffix(".kicad_pro")):
        copyfile(source, directory / source.name)
    subprocess.run(["kicad-cli", "pcb", "export", "drill", "--excellon-separate-th",
                    "-o", str(directory) + "/", str(directory / board.name)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drills", type=Path, help="reuse a directory of separate KiCad PTH drills")
    args = parser.parse_args()
    failures = 0
    try:
        layout = json.loads((PANEL / "layout-centers.json").read_text())
        study = json.loads((PANEL / "bottom-prog.json").read_text())
        with TemporaryDirectory() as temp:
            directory = args.drills or Path(temp)
            for variant in ("mono", "stereo"):
                stem = f"{variant}-v1-io"
                board = ROOT / "hardware/eurorack" / stem / f"t3k-euro-{stem}.kicad_pcb"
                if not args.drills:
                    export_drills(board, directory)
                data = (directory / f"{board.stem}-PTH.drl").read_text()
                failures += check_tabs(variant, list(slots(data)), layout, study)
        failures += check_stack(study["under_seed_stack"])
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
