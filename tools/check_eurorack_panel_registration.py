#!/usr/bin/env python3
"""Compare the native component axes with the approved Eurorack panel art."""

import argparse
import json
from math import dist, isclose
from pathlib import Path

import pcbnew


ROOT = Path(__file__).resolve().parents[1]
HARDWARE = ROOT / "hardware" / "eurorack"
PANEL = ROOT / "hardware/panel/concept/wide-placement/layout-centers.json"
PLACEMENT = HARDWARE / "cv-placement/two-board/wide-placement.json"

COMMON = {
    "display": ("DS1230", None),
    "pot_preset": ("SW31", 3.0),
    "cv_preset": ("J1101", 3.2),
    "toggle_l": ("SW1", 3.175),
    "gate_l": ("J21", 3.2),
    "led_l": ("D1200", 1.5),
    "audio_in_l": ("J201", 3.2),
    "audio_out_l": ("J202", 3.2),
}
STEREO = {
    "toggle_r": ("SW2", 3.175),
    "gate_r": ("J27", 3.2),
    "led_r": ("D1210", 1.5),
    "audio_in_r": ("J211", 3.2),
    "audio_out_r": ("J212", 3.2),
}
for index, name in enumerate(("drive", "noise_gate", "level", "bass", "mid", "treble"), 701):
    COMMON[f"pot_{name}"] = (f"RV{index}", 3.5)
    COMMON[f"cv_{name}"] = (f"J{index}", 3.2)


def mechanical_center(footprint, radius):
    # The footprint origin may be an electrical pin rather than the shaft or lens.
    shape = pcbnew.SHAPE_T_RECT if radius is None else pcbnew.SHAPE_T_CIRCLE
    markers = [
        item for item in footprint.GraphicalItems()
        if item.GetLayer() == pcbnew.F_Fab
        and hasattr(item, "GetShape")
        and item.GetShape() == shape
        and (radius is None or isclose(pcbnew.ToMM(item.GetRadius()), radius, abs_tol=0.001))
    ]
    if len(markers) != 1:
        raise ValueError(f"{footprint.GetReference()} needs one unambiguous F.Fab center marker")
    return pcbnew.ToMM(markers[0].GetCenter())


def check(path, panel, datum, controls):
    board = pcbnew.LoadBoard(str(path))
    if board is None:
        raise ValueError(f"Could not open {path}")

    x_origin = datum[0] - panel["width_mm"] / 2
    y_origin = datum[1]
    errors = []
    for name, (reference, radius) in controls.items():
        footprint = board.FindFootprintByReference(reference)
        if footprint is None:
            errors.append(f"{name} is missing footprint {reference}")
            continue
        x, y = panel["centers"][name]
        expected = (x_origin + x, y_origin + y)
        actual = mechanical_center(footprint, radius)
        if dist(actual, expected) > 0.01:
            errors.append(
                f"{reference} {name} center ({actual[0]:.3f}, {actual[1]:.3f}) mm "
                f"should be ({expected[0]:.3f}, {expected[1]:.3f}) mm"
            )
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for variant in ("mono", "stereo"):
        stem = f"{variant}-v1-io"
        parser.add_argument(f"--{variant}", type=Path, default=HARDWARE / stem / f"t3k-euro-{stem}.kicad_pcb")
    args = parser.parse_args()
    panel = json.loads(PANEL.read_text())
    datum = json.loads(PLACEMENT.read_text())["panelDatum"]
    failed = False
    for variant, controls in (("mono", COMMON), ("stereo", COMMON | STEREO)):
        try:
            errors = check(getattr(args, variant), panel[variant], datum, controls)
        except ValueError as exc:
            errors = [str(exc)]
        for error in errors:
            print(f"{variant}: {error}")
        if errors:
            failed = True
        else:
            print(f"{variant}: {len(controls)} mechanical centers match the panel")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
