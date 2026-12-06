#!/usr/bin/env python3
"""Export and check provisional Samtec-family interboard fit envelopes.

Run with CadQuery 2.8 or later. The origin is the centered footprint anchor,
X is local KiCad X, and Y is minus local KiCad Y. Z=0 is the connector seating
plane, +Z points into the mating gap, and solder tails project to -Z. KiCad
turns the Dev v2 socket models to the back face at placement.

The trial uses DWM-style stackers on Processing and SLM-style sockets on
Dev v2. Use the actual order codes, bore/contact geometry, PCB thickness,
tolerances, solder-joint envelope, stand-offs and withdrawal clearance for
manufacturing review. The illustrated pin-1 dots mark the PCB logical pin 1.
The bodies are simplified and the dots do not represent physical keying.

SLM body and tail references
https://suddendocs.samtec.com/prints/slm-1xx-01-x-x-mkt.pdf
DWM body width, solder-tail datum and -01 terminal length
https://suddendocs.samtec.com/catalog_english/dwm.pdf
DWM spacer and terminal section
https://suddendocs.samtec.com/prints/dwm-xx-xx-xx-x-xxx-xxx-mkt.pdf
The 220 / -01 SLM example is a single-row reference at 10.16 mm
https://www.samtec.com/products/dwm
"""

import argparse
from dataclasses import dataclass
from math import isclose
from pathlib import Path

import cadquery as cq


PITCH_X = 1.27
PITCH_Y = 2.54
BODY_WIDTH = 4.98

SLM_BODY_HEIGHT = 4.57
SLM_LENGTH_ALLOWANCE = 0.23
SLM_TAIL_LENGTH = 2.92
SLM_TAIL_SIZE = (0.41, 0.51)
SLM_MOUTH_SIZE = 0.76  # simplified clearance pockets for the fit envelope
SLM_POCKET_DEPTH = 3.10  # trial, not a rated insertion depth

TRIAL_BOARD_GAP = 10.0
DWM_BODY_HEIGHT = TRIAL_BOARD_GAP - SLM_BODY_HEIGHT  # 5.43 mm original trial
DWM_PRODUCT_BODY_HEIGHT = 5.334  # -210 specified shoulder
DWM_SPACER_HEIGHT = 2.54  # two insulators with exposed pins between them
DWM_TAIL_LENGTH = 3.05
DWM_TAIL_DIAMETER = 0.51
DWM_CONTACT_HEIGHT = 11.43 - DWM_TAIL_LENGTH
DWM_POST_SIZE = 0.46

MARK_DEPTH = 0.08
MARK_ROW = 2.08
TOL = 0.00001

HOUSING = cq.Color(0.13, 0.15, 0.17)
TAIL = cq.Color(0.73, 0.74, 0.76)
CONTACT = cq.Color(0.83, 0.63, 0.28)
MARK = cq.Color(0.93, 0.93, 0.88)


@dataclass(frozen=True)
class Envelope:
    reference: str
    columns: int
    socket: bool
    product: bool = False

    @property
    def family(self):
        return "SLM" if self.socket else "DWM"

    @property
    def board(self):
        if self.socket:
            return "Product_IO" if self.product else "Dev_v2"
        return "Processing"

    @property
    def name(self):
        if self.product:
            return f"Product_2x{self.columns:02d}_{self.family}"
        return f"Trial_{self.reference}_{self.family}"

    @property
    def housing_length(self):
        allowance = SLM_LENGTH_ALLOWANCE if self.socket or self.product else 0
        return self.columns * PITCH_X + allowance

    @property
    def housing_height(self):
        if self.socket:
            return SLM_BODY_HEIGHT
        return DWM_PRODUCT_BODY_HEIGHT if self.product else DWM_BODY_HEIGHT

    @property
    def tail_depth(self):
        return SLM_TAIL_LENGTH if self.socket else DWM_TAIL_LENGTH

    @property
    def tip_z(self):
        return SLM_BODY_HEIGHT if self.socket else DWM_CONTACT_HEIGHT

    def pins(self):
        # The Dev v2 library land swaps the rows in its local XY frame.
        first_row = -PITCH_Y / 2 if self.socket else PITCH_Y / 2
        for column in range(self.columns):
            x = (column - (self.columns - 1) / 2) * PITCH_X
            yield 2 * column + 1, x, first_row
            yield 2 * column + 2, x, -first_row


def box(dx, dy, zmin, zmax, x=0, y=0):
    length = zmax - zmin
    return cq.Workplane("XY", origin=(x, y, zmin)).box(
        dx, dy, length, centered=(True, True, False),
    ).val()


def cylinder(radius, zmin, zmax, x, y):
    return cq.Workplane("XY", origin=(x, y, zmin)).circle(radius).extrude(zmax - zmin).val()


def make_envelope(spec):
    assembly = cq.Assembly(name=f"{spec.name}_{spec.board}_FIT_ENVELOPE")
    pins = tuple(spec.pins())
    upper_z = 0 if spec.socket else DWM_BODY_HEIGHT - DWM_SPACER_HEIGHT
    plastic = box(spec.housing_length, BODY_WIDTH, upper_z, spec.housing_height)
    if spec.socket:
        mouths = [
            box(
                SLM_MOUTH_SIZE, SLM_MOUTH_SIZE,
                spec.housing_height - SLM_POCKET_DEPTH,
                spec.housing_height + 0.1, x, y,
            )
            for _, x, y in pins
        ]
        plastic = plastic.cut(*mouths)

    _, first_x, first_y = pins[0]
    marker_y = MARK_ROW if first_y > 0 else -MARK_ROW
    pin1 = cylinder(0.16, spec.housing_height - MARK_DEPTH, spec.housing_height, first_x, marker_y)
    assembly.add(plastic.cut(pin1), name="housing_fit_envelope", color=HOUSING)
    assembly.add(pin1, name="illustrative_logical_pin_1", color=MARK)

    if not spec.socket:
        spacer = box(spec.housing_length, BODY_WIDTH, 0, DWM_SPACER_HEIGHT)
        assembly.add(spacer, name="seating_spacer_fit_envelope", color=HOUSING)

    for number, x, y in pins:
        if spec.socket:
            tail = box(*SLM_TAIL_SIZE, -spec.tail_depth, 0, x, y)
        else:
            tail = cylinder(DWM_TAIL_DIAMETER / 2, -spec.tail_depth, 0, x, y)
        assembly.add(tail, name=f"tail_{number:02d}", color=TAIL)
        if not spec.socket:
            post = box(
                DWM_POST_SIZE, DWM_POST_SIZE, spec.housing_height, spec.tip_z, x, y,
            )
            bridge = box(DWM_POST_SIZE, DWM_POST_SIZE, DWM_SPACER_HEIGHT, upper_z, x, y)
            assembly.add(post, name=f"post_{number:02d}", color=CONTACT)
            assembly.add(bridge, name=f"bridge_{number:02d}", color=CONTACT)

    return assembly


def verify_step(spec, path):
    part = cq.importers.importStep(str(path))
    unit = part.val()
    dims = unit.BoundingBox()
    pairs = (
        (dims.xmin, -spec.housing_length / 2),
        (dims.xmax, spec.housing_length / 2),
        (dims.ymin, -BODY_WIDTH / 2),
        (dims.ymax, BODY_WIDTH / 2),
        (dims.zmin, -spec.tail_depth),
        (dims.zmax, spec.tip_z),
    )
    if not unit.isValid() or any(not isclose(a, b, abs_tol=TOL) for a, b in pairs):
        raise ValueError(f"{path.name} failed the exported envelope check")

    solids = part.solids().vals()
    expected_count = 2 + 2 * spec.columns if spec.socket else 3 + 6 * spec.columns
    tails = [s for s in solids if isclose(s.BoundingBox().zmin, -spec.tail_depth, abs_tol=TOL)]
    local = {(round(s.Center().x, 5), round(s.Center().y, 5)) for s in tails}
    poles = {(round(x, 5), round(y, 5)) for _, x, y in spec.pins()}
    if len(solids) != expected_count or len(tails) != len(poles) or local != poles:
        raise ValueError(f"{path.name} lost terminals or changed the land pitch")
    marks = [s.Center() for s in solids if isclose(s.BoundingBox().zlen, MARK_DEPTH, abs_tol=TOL)]
    _, first_x, first_y = next(spec.pins())
    if (
        len(marks) != 1
        or not isclose(marks[0].x, first_x, abs_tol=TOL)
        or not isclose(marks[0].y, MARK_ROW if first_y > 0 else -MARK_ROW, abs_tol=TOL)
    ):
        raise ValueError(f"{path.name} misplaced the logical pin-1 indicator")
    print(
        f"{path.name}: {len(tails)} lands, {dims.xlen:.2f} x {dims.ylen:.2f} mm,"
        f" z {dims.zmin:.2f} to {dims.zmax:.2f} mm",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", action="store_true", help="Generate the 22/14/14 product models")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    socket_mouth = TRIAL_BOARD_GAP - SLM_BODY_HEIGHT
    trial_overlap = DWM_CONTACT_HEIGHT - socket_mouth
    if not 0 < trial_overlap < SLM_POCKET_DEPTH or not isclose(DWM_BODY_HEIGHT, socket_mouth, abs_tol=TOL):
        raise ValueError("The illustrated connector geometry does not fit the trial board gap")
    print(f"Nominal facing-board gap {TRIAL_BOARD_GAP:.2f} mm, illustrative overlap {trial_overlap:.2f} mm")
    layouts = (("J1", 11), ("J2", 7)) if args.product else (("J1", 15), ("J2", 10))
    for reference, columns in layouts:
        for socket in (False, True):
            spec = Envelope(reference, columns, socket, product=args.product)
            path = args.output_dir / f"{spec.name}.step"
            make_envelope(spec).export(str(path))
            path.write_bytes(b"\n".join(line.rstrip() for line in path.read_bytes().splitlines()) + b"\n")
            verify_step(spec, path)


if __name__ == "__main__":
    main()
