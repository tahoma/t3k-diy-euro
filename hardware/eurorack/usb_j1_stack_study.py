#!/usr/bin/env python3
"""Check the upper USB/J1 clearance study and export millimetre-scale STEP envelopes."""

import argparse
import math
from pathlib import Path
import sys

import cadquery as cq

PANEL_CONCEPT = Path(__file__).resolve().parents[1] / "panel" / "concept"
sys.path.insert(0, str(PANEL_CONCEPT))

from generate import diagnostic, load_model  # noqa: E402


FACE_BACK = 1.6
IO_FRONT, IO_BACK = 11.6, 13.2
CORE_FRONT, CORE_BACK = 23.2, 24.8
UPPER_CROP = 38.0
CORE_TOP = 8.0
SLEEVE_START, SLEEVE_END = 5.41, 25.41483
CLEARANCE_EPS = 1e-6


def box(x_min, x_max, y_min, y_max, z_min, z_max):
    return cq.Solid.makeBox(x_max - x_min, y_max - y_min, z_max - z_min,
                            cq.Vector(x_min, y_min, z_min))


def centered(x, y, width, height, z_min, z_max):
    return box(x - width / 2, x + width / 2, y - height / 2, y + height / 2, z_min, z_max)


def panel_geometry(filename, layout_id):
    model = load_model(PANEL_CONCEPT / filename)
    layout = next(item for item in model["layouts"] if item["id"] == layout_id)
    placements = {item["id"]: item for item in layout["placements"]}
    return diagnostic(model, layout)["panel_width_mm"], placements


def layout_data(filename, layout_id):
    width, placements = panel_geometry(filename, layout_id)
    return width, placements["usb"], placements["display"]


def board_pair(width, inlet_x, bottom):
    core_left = (width - 28) / 2
    blank_io = box(0.5, width - 0.5, CORE_TOP, bottom, IO_FRONT, IO_BACK)
    blank_core = box(core_left, core_left + 28, CORE_TOP, bottom, CORE_FRONT, CORE_BACK)
    io = blank_io.cut(box(inlet_x - 2.5, width, CORE_TOP - 0.1, 18, IO_FRONT - 0.1, IO_BACK + 0.1))
    core = blank_core.cut(box(core_left + 21.75, width, CORE_TOP - 0.1, 18,
                             CORE_FRONT - 0.1, CORE_BACK + 0.1))
    return blank_io, blank_core, io, core


def front_plate(width, x, y, display_x, display_y, bottom):
    face = box(0, width, 0, bottom, 0, FACE_BACK)
    face = face.cut(centered(x, y, 4, 9, -0.1, FACE_BACK + 0.1))
    return face.cut(centered(display_x, display_y, 16, 6.5, -0.1, FACE_BACK + 0.1))


def flex_bend(x, y):
    """A 5 mm-radius bend toward the panel center, starting past the sleeve."""
    radius, half_thickness = 5.0, 0.65
    inner, outer = radius - half_thickness, radius + half_thickness
    center = x - radius
    diagonal = math.sqrt(0.5)
    # The XZ plane extrudes toward -Y.
    return (
        cq.Workplane("XZ", origin=(0, y + 5.25, 0))
        .moveTo(center + outer, SLEEVE_END)
        .threePointArc((center + outer * diagonal, SLEEVE_END + outer * diagonal),
                       (center, SLEEVE_END + outer))
        .lineTo(center, SLEEVE_END + inner)
        .threePointArc((center + inner * diagonal, SLEEVE_END + inner * diagonal),
                       (center + inner, SLEEVE_END))
        .close().extrude(10.5).val()
    )


def check_and_export(width, usb, display, output):
    x, y = usb["x_mm"], usb["y_mm"]
    dx, dy = display["x_mm"], display["y_mm"]
    core_left = (width - 28.0) / 2

    shell = centered(x, y, 3.16, 8.94, 0, SLEEVE_START)
    sleeve = centered(x, y, 4.0, 10.5, SLEEVE_START, SLEEVE_END)
    cradle = centered(x, y, 6.6, 11.5, FACE_BACK, 7.0).cut(shell).cut(sleeve)
    carrier = centered(dx, dy, 20, 10, FACE_BACK, 10.0)
    bend = flex_bend(x, y)

    blank_io, blank_core, io, core = board_pair(width, x, UPPER_CROP)
    face = front_plate(width, x, y, dx, dy, UPPER_CROP)
    original_j1 = centered(width / 2, 13, 27, 8, IO_BACK, CORE_FRONT)
    j1 = centered(core_left + 10.5, 13, 19, 8, IO_BACK, CORE_FRONT)
    corridor = centered(x, y, 5, 11.5, IO_FRONT, CORE_BACK)
    rail = box(0, width, 0, 6, FACE_BACK, CORE_FRONT)

    obstacles = (("faceplate", face), ("display carrier", carrier), ("J1 envelope", j1),
                 ("I/O PCB", io), ("processor PCB", core), ("upper rail envelope", rail))
    for label, part in (("receptacle", shell), ("sleeve", sleeve),
                        ("retainer envelope", cradle), ("flex bend", bend)):
        extent = part.BoundingBox()
        if extent.xmin < -CLEARANCE_EPS or extent.xmax > width + CLEARANCE_EPS:
            raise ValueError(f"{label} extends past the panel side")
        for obstacle_label, obstacle in obstacles:
            interference = part.intersect(obstacle).Volume()
            if interference > CLEARANCE_EPS:
                raise ValueError(f"{label} intersects {obstacle_label} by {interference:.3f} mm³")
    for board in (io, core):
        if corridor.intersect(board).Volume() > CLEARANCE_EPS:
            raise ValueError("a board overlaps the USB corridor")
    if original_j1.intersect(sleeve).Volume() <= CLEARANCE_EPS:
        raise ValueError("baseline J1 overlap not reproduced")
    if blank_io.intersect(sleeve).Volume() <= CLEARANCE_EPS:
        raise ValueError("baseline I/O PCB overlap not reproduced")
    if blank_core.intersect(sleeve).Volume() <= CLEARANCE_EPS:
        raise ValueError("baseline processor PCB overlap not reproduced")
    if j1.distance(corridor) < 0.5 or carrier.distance(j1) < 0.5:
        raise ValueError("J1 needs clearance to both the USB corridor and display")

    print(f"{output.stem}: baseline J1 overlap {original_j1.intersect(sleeve).Volume():.2f} mm³")
    print(f"  sleeve to display {sleeve.distance(carrier):.2f} mm")
    print(f"  retainer to display {cradle.distance(carrier):.2f} mm")
    print(f"  J1 envelope to USB corridor {j1.distance(corridor):.2f} mm")
    print(f"  display to J1 {carrier.distance(j1):.2f} mm")
    print(f"  bend start behind processor {SLEEVE_END - CORE_BACK:.2f} mm")

    stack = cq.Assembly(name=output.stem)
    for label, part, rgb in (
        ("faceplate", face, (0.20, 0.23, 0.27)),
        ("display_carrier_budget", carrier, (0.30, 0.55, 0.83)),
        ("IO_PCB_trial", io, (0.37, 0.50, 0.46)),
        ("processor_PCB_trial", core, (0.25, 0.45, 0.40)),
        ("J1_working_envelope", j1, (0.72, 0.43, 0.14)),
        ("USB_receptacle", shell, (0.08, 0.65, 0.59)),
        ("USB_retainer_budget", cradle, (0.42, 0.68, 0.66)),
        ("USB_sleeve", sleeve, (0.08, 0.65, 0.59)),
        ("USB_flex_bend_trial", bend, (0.07, 0.48, 0.43)),
    ):
        stack.add(part, name=label, color=cq.Color(*rgb))
    stack.export(str(output))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="Directory for the two upper-stack STEP studies")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, layout_id, part in (
        ("mono-layout.json", "6hp-mono", "t3k-mono-usb-j1"),
        ("layout.json", "8hp-compact", "st3k-stereo-usb-j1"),
    ):
        check_and_export(*layout_data(filename, layout_id), args.output_dir / f"{part}.step")


if __name__ == "__main__":
    main()
