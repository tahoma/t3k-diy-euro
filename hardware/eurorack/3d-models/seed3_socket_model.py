#!/usr/bin/env python3
"""Export the mechanical envelope for the pair of Harwin M20-7852042 sockets.

The footprint origin is the Seed3 H1 entry hole. X matches KiCad land-pattern
X, Y is the negative of KiCad land-pattern Y, and positive Z points into the
socket body. Plastic and tail locations follow Harwin's dimensioned drawing.
The shallow entry recesses illustrate the open rows without modeling contacts.

Drawing: https://www.mouser.com/datasheet/2/181/M20-785-1133483.pdf
"""

import argparse
from math import isclose
from pathlib import Path

import cadquery as cq


PITCH = 2.54
CONTACTS_PER_ROW = 20
BODY_LENGTH = 51.30
BODY_WIDTH = 5.20
BODY_HEIGHT = 5.00
TAIL_DEPTH = 3.00
TAIL_WIDTH = 0.25
TAIL_LENGTH = 0.70

OUTPUT = Path(__file__).with_name("Harwin_M20-7852042_Seed3_Pair.step")


def box(x, y, z, width, length, height):
    return (
        cq.Workplane("XY", origin=(x, y, z))
        .box(width, length, height, centered=(True, True, False))
        .val()
    )


def pair():
    model = cq.Assembly(name="Seed3_Harwin_M20_7852042_socket_pair")
    for number, (center, inner, outer) in enumerate(
        ((-1.27, 0.0, -2.54), (16.51, 15.24, 17.78)), start=1
    ):
        y = -PITCH * (CONTACTS_PER_ROW - 1) / 2
        body = box(center, y, 0.0, BODY_WIDTH, BODY_LENGTH, BODY_HEIGHT)
        mouth_recesses = [
            box(x, -column * PITCH, BODY_HEIGHT - 0.36, 1.05, 1.05, 0.6)
            for x in (inner, outer)
            for column in range(CONTACTS_PER_ROW)
        ]
        model.add(body.cut(*mouth_recesses), name=f"housing_{number}",
                  color=cq.Color(0.15, 0.17, 0.19))
        offset = PITCH if number == 1 else -PITCH
        tails = [
            box(x, -column * PITCH, -TAIL_DEPTH, TAIL_WIDTH, TAIL_LENGTH, TAIL_DEPTH)
            for x in (inner + offset, outer - offset)
            for column in range(CONTACTS_PER_ROW)
        ]
        model.add(cq.Compound.makeCompound(tails), name=f"solder_tails_{number}",
                  color=cq.Color(0.76, 0.75, 0.70))
    bounds = model.toCompound().BoundingBox()
    assert isclose(bounds.zmin, -TAIL_DEPTH, abs_tol=0.00001)
    assert isclose(bounds.zmax, BODY_HEIGHT, abs_tol=0.00001)
    assert isclose(bounds.ylen, BODY_LENGTH, abs_tol=0.00001)
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    pair().export(str(args.output))
    args.output.write_bytes(b"\n".join(line.rstrip() for line in args.output.read_bytes().splitlines()) + b"\n")


if __name__ == "__main__":
    main()
