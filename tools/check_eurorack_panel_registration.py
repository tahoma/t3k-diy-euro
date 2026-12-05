#!/usr/bin/env python3
"""Check native Eurorack panel centers and control orientations."""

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


def check(board, panel, datum, controls):
    x_origin = datum[0] - panel["width_mm"] / 2
    y_origin = datum[1]
    errors = []
    pot_angles = {}
    for name, (reference, radius) in controls.items():
        footprint = board.FindFootprintByReference(reference)
        if footprint is None:
            errors.append(f"{name} is missing footprint {reference}")
            continue
        angle = round(footprint.GetOrientationDegrees(), 3) % 360
        if reference.startswith("J"):
            if angle % 90:
                errors.append(f"{reference} {name} has a non-cardinal jack angle of {angle:g}°")
            elif angle != panel["jack_angles_deg"][name]:
                drawn_angle = panel["jack_angles_deg"][name]
                errors.append(f"{reference} {name} angle {angle:g}° should match the drawing at {drawn_angle:g}°")
        if reference.startswith("RV"):
            pot_angles[reference] = angle

        x, y = panel["centers"][name]
        expected = (x_origin + x, y_origin + y)
        actual = mechanical_center(footprint, radius)
        if dist(actual, expected) > 0.01:
            errors.append(
                f"{reference} {name} center ({actual[0]:.3f}, {actual[1]:.3f}) mm "
                f"should be ({expected[0]:.3f}, {expected[1]:.3f}) mm"
            )
    if len(set(pot_angles.values())) > 1:
        angles = ", ".join(f"{ref} {angle:g}°" for ref, angle in pot_angles.items())
        errors.append(f"Parameter pots need a common orientation ({angles})")
    return errors


def rear_geometry(board, datum, controls):
    """Project native through-hole lands and mating bodies into the panel frame."""
    def bounds(box):
        return [
            round(pcbnew.ToMM(coord) - origin, 3)
            for coord, origin in zip(
                (box.GetX(), box.GetY(), box.GetRight(), box.GetBottom()), datum * 2
            )
        ]

    pads = []
    for name, (reference, _) in controls.items():
        footprint = board.FindFootprintByReference(reference)
        pads.extend(
            [name, bounds(pad.GetBoundingBox())]
            for pad in footprint.Pads()
            if pad.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH)
        )

    bodies = {}
    for reference in ("J1", "J2"):
        footprint = board.FindFootprintByReference(reference)
        body, = [
            shape for shape in footprint.GraphicalItems()
            if shape.GetLayer() == pcbnew.B_Fab
            and hasattr(shape, "GetShape")
            and shape.GetShape() == pcbnew.SHAPE_T_RECT
        ]
        bodies[reference] = bounds(body.GetBoundingBox())
    return {"pad_bounds": pads, "mating_bodies": bodies}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for variant in ("mono", "stereo"):
        stem = f"{variant}-v1-io"
        parser.add_argument(f"--{variant}", type=Path, default=HARDWARE / stem / f"t3k-euro-{stem}.kicad_pcb")
    parser.add_argument("--rear-geometry", type=Path, help="Write the registered rear-projection source")
    args = parser.parse_args()
    panel = json.loads(PANEL.read_text())
    datum = json.loads(PLACEMENT.read_text())["panelDatum"]
    failed = False
    projections = {}
    for variant, controls in (("mono", COMMON), ("stereo", COMMON | STEREO)):
        try:
            path = getattr(args, variant)
            board = pcbnew.LoadBoard(str(path))
            if board is None:
                raise ValueError(f"Could not open {path}")
            errors = check(board, panel[variant], datum, controls)
            if not errors and args.rear_geometry:
                projections[variant] = rear_geometry(board, datum, controls)
        except ValueError as exc:
            errors = [str(exc)]
        for error in errors:
            print(f"{variant}: {error}")
        if errors:
            failed = True
        else:
            print(f"{variant}: {len(controls)} mechanical centers match the panel, jacks are square, and pot angles match")
    if args.rear_geometry and not failed:
        args.rear_geometry.write_text(json.dumps(projections, indent=2) + "\n")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
