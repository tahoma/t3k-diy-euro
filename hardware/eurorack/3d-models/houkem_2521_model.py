#!/usr/bin/env python3
"""Generate the nominal Houkem 2521 through-hole display envelope."""

import argparse
from pathlib import Path

import cadquery as cq


PIN_PITCH = 2.54
BODY_X = 12.0
BODY_Y = 7.0
BODY_Z = 6.5
LEAD_DIAMETER = 0.45
TRIAL_TAIL = 2.2


def display():
    assembly = cq.Assembly(name="Houkem 2521")
    body = cq.Workplane("XY").box(BODY_X, BODY_Y, BODY_Z, centered=(True, True, False))

    # Segment geometry illustrates the readable face. The package outline is the fit datum.
    segments = (
        (0, 2.6, 2.1, 0.42), (1.12, 1.3, 0.42, 2.1),
        (1.12, -1.3, 0.42, 2.1), (0, -2.6, 2.1, 0.42),
        (-1.12, -1.3, 0.42, 2.1), (-1.12, 1.3, 0.42, 2.1),
        (0, 0, 2.1, 0.42),
    )
    lenses = []
    for digit, x in enumerate((-2.1, 2.1), start=1):
        for name, (dx, y, width, height) in zip("ABCDEFG", segments):
            lens = cq.Workplane("XY", origin=(x + dx, y, BODY_Z - 0.1))
            lens = lens.box(width, height, 0.1, centered=(True, True, False))
            body = body.cut(lens)
            lenses.append((f"Digit {digit} {name}", lens))
    assembly.add(body, name="Housing", color=cq.Color(0.10, 0.11, 0.12))

    # Coordinates look down at the display face, with local Y opposite KiCad's Y.
    row_one = {1: -5.08, 2: -2.54, 3: 0, 4: 2.54}
    row_two = {6: 5.08, 7: 2.54, 8: 0, 9: -2.54, 10: -5.08}
    for y, row in ((-PIN_PITCH / 2, row_one), (PIN_PITCH / 2, row_two)):
        for pin, x in row.items():
            lead = cq.Workplane("XY").center(x, y).circle(LEAD_DIAMETER / 2).extrude(-TRIAL_TAIL)
            assembly.add(lead, name=f"Pin {pin}", color=cq.Color(0.68, 0.68, 0.70))
    for name, lens in lenses:
        assembly.add(lens, name=name, color=cq.Color(0.62, 0.12, 0.10))
    return assembly


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    display().export(str(args.output_dir / "Houkem_2521_CA.step"))


if __name__ == "__main__":
    main()
