"""Build the Alpha RD901F-40-15F-B10K mechanical STEP trial.

Use the RD901F-40-00D family outline and (L)F shaft drawing (pp. 5 and 7).
https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf

The KiCad land locates pin 1 at the origin. The shaft is at (7.5, -2.5)
in model coordinates, with the PCB seat at Z=0. The 10 mm shoulder,
5 mm M7 bushing and 15 mm axial shaft extension represent the nominal fit.
The case split, terminal sections, retention projection and unspecified
D-flat length are simplified. Use actual parts to set knob insertion,
thread engagement and the panel hardware. Loose hardware is separate.
"""

import argparse
from pathlib import Path

import cadquery as cq


PART = "Alpha_RD901F-40-15F-B10K"
AXIS = (7.5, -2.5)
SHOULDER = 10.0
TIP = SHOULDER + 15.0
TERMINALS = ((0.0, 0.0), (0.0, -2.5), (0.0, -5.0))
TABS = ((7.5, 2.3), (7.5, -7.3))


def box(x, y, z, width, depth, height):
    return cq.Workplane("XY", origin=(x, y, z)).box(
        width, depth, height, centered=(True, True, False)
    )


def round_at_axis(z, diameter, height):
    return cq.Workplane("XY", origin=(*AXIS, z)).circle(diameter / 2).extrude(height)


def build():
    steel = cq.Color(0.68, 0.71, 0.74)
    shell = cq.Color(0.16, 0.17, 0.20)
    plated = cq.Color(0.80, 0.79, 0.73)
    model = cq.Assembly(name=PART)
    model.add(box(6.675, AXIS[1], 0, 11.35, 9.50, 9.20),
              name="Housing envelope", color=shell)
    model.add(box(6.675, AXIS[1], 9.20, 11.35, 9.50, .80),
              name="Front bracket", color=steel)
    for x, y in TABS:
        # The wide faces of both tabs run along the line joining their centers.
        model.add(box(x, y, -2.80, .70, 1.50, 5.0),
                  name=f"Retention tab {y:g}", color=steel)
    bushing = round_at_axis(SHOULDER, 7.0, 5.0).cut(
        round_at_axis(SHOULDER, 6.05, 5.0)
    )
    model.add(bushing, name="M7 threaded envelope", color=plated)
    # The family drawing dimension for the D depth is 4.5 mm across
    # the remaining shaft. Its axial length F is unspecified.
    flat = box(AXIS[0] - 3.25, AXIS[1], TIP - 7.0, 3.5, 8.0, 7.1)
    shaft = round_at_axis(SHOULDER, 6.0, 15.0).cut(flat)
    model.add(shaft, name="15F shaft", color=steel)
    for number, (x, y) in enumerate(TERMINALS, start=1):
        post = cq.Workplane("XY", origin=(x, y, -3.5)).circle(.37).extrude(4.15)
        lug = post.union(box(x + .58, y, .20, 1.50, .56, .45))
        model.add(lug, name=f"Terminal {number}", color=plated)
    return model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    output = parser.parse_args().output_dir
    output.mkdir(parents=True, exist_ok=True)
    path = output / f"{PART}.step"
    build().export(str(path), "STEP")
    part = cq.importers.importStep(str(path)).val()
    bounds = part.BoundingBox()
    if not part.isValid() or len(part.Solids()) != 9:
        raise ValueError("The exported potentiometer lost valid solid geometry")
    if abs(bounds.zmin + 3.5) > .001 or abs(bounds.zmax - TIP) > .001:
        raise ValueError("The exported part differs from the drawing's axial envelope")
    for x, y in (*TERMINALS, *TABS):
        section = box(x, y, -.09, 2.0, 2.0, .08).intersect(part)
        actual = section.val().Center()
        if abs(actual.x - x) > .001 or abs(actual.y - y) > .001:
            raise ValueError(f"PCB anchor X={x:g}, Y={y:g} failed the STEP check")
    print(f"{path.name}: shaft z={TIP:.2f} mm and all five footprint anchors checked")


if __name__ == "__main__":
    main()
