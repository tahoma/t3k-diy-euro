#!/usr/bin/env python3
"""Generate nominal Panasonic PhotoMOS EHAX surface-mount package models.

Mechanical dimensions are from the surface-mount drawings on printed page 5
of the Panasonic GE DIP8 catalog and printed page 6 of the GE DIP4 catalog:
https://industry.panasonic.com/ac/cdn/e/control/relay/photomos/catalog/semi_eng_ge2a_aqw21_e.pdf
https://mediap.industry.panasonic.eu/assets/download-files/import/semi_eng_ge1a_aqy21_e_dip4.pdf

Origin and orientation follow the centered KiCad footprints: X across the
rows, Y along the rows and toward pin 1, Z from the PCB seating plane.
Lead bends and the molded relief around pin 1 use simplified shapes.
"""

import argparse
from math import isclose
from pathlib import Path

import cadquery as cq


BODY_WIDTH = 6.4
BODY_HEIGHT = 2.7
STANDOFF = 0.2
PIN_PITCH = 2.54
LEAD_SPAN = 7.62
LEAD_WIDTH = 0.47
LEAD_THICKNESS = 0.2
SHOULDER_WIDTH = 1.0
PAD_CENTER = 3.2
PAD_WIDTH = 1.9

HOUSING = cq.Color(0.15, 0.16, 0.18)
LEAD = cq.Color(0.73, 0.76, 0.80)
MARK = cq.Color(0.42, 0.43, 0.45)


def close(measured, expected):
    if not isclose(measured, expected, abs_tol=1e-6):
        raise ValueError(f"Mechanical model measured {measured:.6f} mm, expected {expected:.6f} mm")


def lead(side, y):
    # The datasheet shows a stepped lead profile at the board and a broader
    # shoulder at the molding. Lead forming radii do not affect this envelope.
    toe = LEAD_SPAN / 2
    shoulder = BODY_WIDTH / 2
    profile = [(shoulder-0.1, 1.1), (shoulder+0.28, 1.1),
               (shoulder+0.40, LEAD_THICKNESS), (toe, LEAD_THICKNESS),
               (toe, 0), (shoulder+0.22, 0), (shoulder+0.10, 0.90),
               (shoulder-0.1, 0.90)]
    formed = (cq.Workplane("XZ", origin=(0, y, 0))
              .polyline([(side*x, z) for x, z in profile])
              .close().extrude(LEAD_WIDTH / 2, both=True).val())
    tab = (cq.Workplane("XY", origin=(side*(shoulder+0.08), y, 1.0))
           .box(0.36, SHOULDER_WIDTH, LEAD_THICKNESS).val())
    return formed.fuse(tab)


def model(name, body_length, pins_per_row):
    rows = [(index - (pins_per_row-1) / 2) * PIN_PITCH for index in range(pins_per_row)]
    height = BODY_HEIGHT + STANDOFF
    pin_one = (-BODY_WIDTH / 2 + 0.95, rows[-1])
    dimple = (cq.Workplane("XY", origin=(*pin_one, height-0.10))
              .cylinder(0.11, 0.37, centered=(True, True, False)).val())
    body = (cq.Workplane("XY", origin=(0, 0, STANDOFF))
            .box(BODY_WIDTH, body_length, BODY_HEIGHT, centered=(True, True, False))
            .edges("|Z").fillet(0.12).val().cut(dimple))
    mark = (cq.Workplane("XY", origin=(*pin_one, height-0.10))
            .cylinder(0.025, 0.36, centered=(True, True, False)).val())

    bounds = body.BoundingBox()
    close(bounds.xlen, BODY_WIDTH)
    close(bounds.ylen, body_length)
    close(bounds.zmin, STANDOFF)
    close(bounds.zmax, height)

    assembly = cq.Assembly(name=name)
    assembly.add(body, name="Molded body", color=HOUSING)
    assembly.add(mark, name="Pin 1 recess", color=MARK)
    for index, y in enumerate(reversed(rows)):
        for side, number in ((-1, index + 1), (1, 2 * pins_per_row - index)):
            terminal = lead(side, y)
            bounds = terminal.BoundingBox()
            close(bounds.zmin, 0)
            close(bounds.center.y, y)
            toe = bounds.xmax if side > 0 else -bounds.xmin
            close(toe, LEAD_SPAN / 2)
            if not PAD_CENTER - PAD_WIDTH / 2 < toe < PAD_CENTER + PAD_WIDTH / 2:
                raise ValueError("PhotoMOS terminal toe falls outside its pad")
            assembly.add(terminal, name=f"Lead {number}", color=LEAD)
    return assembly


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    output = parser.parse_args().output_dir
    output.mkdir(parents=True, exist_ok=True)
    for name, length, pins in (("AQW212EHAX", 9.86, 4), ("AQY212EHAX", 4.78, 2)):
        stem = f"Panasonic_{name}"
        path = output / f"{stem}.step"
        model(stem, length, pins).export(str(path))
        lines = path.read_text().splitlines()
        path.write_text("\n".join(line.rstrip() for line in lines) + "\n")


if __name__ == "__main__":
    main()
