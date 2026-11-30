"""Build the Dev v1 toggle and push-encoder STEP models from datasheet dimensions.

Run with CadQuery installed. Models use millimetres. At the PCB seating plane
z=0, CAD X matches footprint X and CAD Y is the negative of footprint Y.
Threads use their major diameters. Nuts, washers, knobs and optional caps are
separate assemblies and are omitted from these component models.

E-Switch drawing, pp. 2, 5, 6 and 8 (SP1, T1, B1 and M2):
https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf
Same Sky ACZ11 family drawing, pp. 2 and 4, and exact ordering variant:
https://www.sameskydevices.com/product/resource/acz11.pdf
https://www.sameskydevices.com/product/motion-and-control/rotary-encoders/incremental/panel/mechanical/acz11br2e-20fd1-20cz-0546

Housing detail, terminal shapes, and the actuator pivot are simplified where
undimensioned. The encoder is released and the toggle is thrown toward pin 3.
"""

import argparse
from math import cos, radians
from pathlib import Path

import cadquery as cq


HOUSING = cq.Color(0.14, 0.16, 0.18)
SEAL = cq.Color(0.21, 0.20, 0.19)
CASE_METAL = cq.Color(0.65, 0.68, 0.70)
BUSHING = cq.Color(0.73, 0.72, 0.65)
SHAFT = cq.Color(0.82, 0.83, 0.84)
TERMINAL = cq.Color(0.77, 0.72, 0.58)

TOGGLE = "E-Switch_100SP1T1B1M2REH"
ENCODER = "Same-Sky_ACZ11BR2E-20FD1-20CZ-0546"


def box(width, depth, height, x=0, y=0, z=0):
    """Place a box centered on XY, with its bottom at z."""
    return cq.Workplane("XY", origin=(x, y, z)).box(
        width, depth, height, centered=(True, True, False)
    )


def cylinder(radius, height, z):
    return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).extrude(height)


def ring(radius, bore, height, z):
    return cq.Workplane("XY", origin=(0, 0, z)).circle(radius).circle(bore).extrude(height)


def toggle():
    # M2 dimensions 6.60 and 5.10 mm share the terminal-tip datum. Treat the
    # lower epoxy shoulder as the PCB seat, leaving the case 1.50 mm above it.
    case_bottom = 6.60 - 5.10
    case_height = 8.89
    case_top = case_bottom + case_height
    lid_height = 0.35
    bushing_height = 8.89
    bushing_top = case_top + bushing_height
    bushing_radius = 6.35 / 2  # B1 major diameter, 1/4-40 UNS
    throw = 25.0
    actuator_height = 10.41
    tip_radius = 2.90 / 2

    model = cq.Assembly(name=TOGGLE)
    model.add(box(12.70, 6.86, case_height - lid_height, z=case_bottom),
              name="insulating body", color=HOUSING)
    model.add(box(12.70, 6.86, lid_height, z=case_top - lid_height),
              name="case lid", color=CASE_METAL)

    # B1 keyway faces terminal 3 (+X). The slot width and depth are on p. 6.
    keyway_depth = 0.67
    keyway_inner = bushing_radius - keyway_depth
    keyway = box(2 * keyway_depth, 1.02, bushing_height + 0.20,
                 x=keyway_inner + keyway_depth, z=case_top - 0.10)
    bush = ring(bushing_radius, 1.83, bushing_height, case_top).cut(keyway)
    model.add(bush, name="keyed B1 bushing", color=BUSHING)

    # The internal pivot, taper and hemispherical end approximate the drawing.
    # Place the pivot at the bushing rim for this nominal maintained position.
    tip_center = actuator_height - tip_radius
    stem = cq.Solid.makeCone(1.10, tip_radius, tip_center + 1.0, (0, 0, -1.0))
    tip = cq.Solid.makeSphere(tip_radius, (0, 0, tip_center))
    actuator = stem.fuse(tip).rotate((0, 0, 0), (0, 1, 0), throw)
    model.add(actuator.translate((0, 0, bushing_top)), name="T1 actuator", color=SHAFT)

    for pin, x in enumerate((-4.70, 0.0, 4.70), start=1):
        # M2 pin sections are 0.76 x 1.27 mm and pitch is 4.70 mm.
        model.add(box(0.76, 1.27, 5.10, x=x, z=-5.10),
                  name=f"M2 terminal {pin}", color=TERMINAL)
        seal = (cq.Workplane("XY", origin=(x, 0, 0)).rect(1.30, 1.70)
                .workplane(offset=case_bottom).rect(2.25, 2.80).loft(combine=True))
        model.add(seal, name=f"epoxy shoulder {pin}", color=SEAL)

    highest = bushing_top + tip_center * cos(radians(throw)) + tip_radius
    return model, (12.70, 6.86, -5.10, highest), 10


def encoder():
    body_depth = 7.25 + 6.50
    body_y = (7.25 - 6.50) / 2
    cap_top = 6.00
    shoulder = 6.50
    bushing_top = shoulder + 7.00  # BR2, M7 x 0.75
    shaft_top = shoulder + 20.00  # 20F length includes the length inside the bushing.
    flat_length = 10.00

    model = cq.Assembly(name=ENCODER)
    model.add(box(11.70, body_depth, 5.60, y=body_y),
              name="encoder housing", color=HOUSING)
    model.add(box(11.70, body_depth, cap_top - 5.60, y=body_y, z=5.60),
              name="metal cap", color=CASE_METAL)
    model.add(ring(4.15, 3.03, shoulder - cap_top, cap_top),
              name="raised shoulder", color=CASE_METAL)
    model.add(ring(3.50, 3.03, bushing_top - shoulder, shoulder),
              name="BR2 threaded envelope", color=BUSHING)

    # The drawing puts the F-profile flat toward A/C/B. Ø6 and 4.5 mm
    # across the flat locate it at Y=-1.5 in the footprint-aligned model.
    d_flat = box(8.0, 4.0, flat_length + 0.10, y=-3.50, z=shaft_top - flat_length)
    shaft = cylinder(3.0, shaft_top - cap_top, cap_top).cut(d_flat)
    model.add(shaft, name="20F shaft, released", color=SHAFT)

    # D/E in the manufacturer's drawing are S1/S2 on the KiCad footprint.
    # The drawing gives the 4.0 mm projection, but not a blade section.
    for pin, x, y in (("A", -2.50, -7.50), ("C", 0, -7.50), ("B", 2.50, -7.50),
                      ("S1", -2.50, 7.00), ("S2", 2.50, 7.00)):
        blade = box(0.70, 0.50, 4.55, x=x, y=y, z=-4.00)
        if y < 0:
            strap = box(0.70, 1.55, 0.50, x=x, y=y + 0.65, z=0.05)
            blade = blade.union(strap)
        model.add(blade, name=f"terminal {pin}", color=TERMINAL)

    # The fit-coupon slot centers are known. Blade size and length are visual
    # approximations inside those slots and should be checked on a sample.
    for label, x in (("left", -4.70), ("right", 4.70)):
        model.add(box(0.60, 1.80, 3.60, x=x, z=-2.70),
                  name=f"{label} retention tab", color=CASE_METAL)

    return model, (11.70, 15.00, -4.00, shaft_top), 12


def export_and_check(build, output):
    model, expected, count = build()
    path = output / f"{model.name}.step"
    model.export(str(path), "STEP")
    step = cq.importers.importStep(str(path)).val()
    bounds = step.BoundingBox()
    measured = (bounds.xlen, bounds.ylen, bounds.zmin, bounds.zmax)
    if (not step.isValid() or len(step.Solids()) != count
            or any(abs(a - b) > 0.001 for a, b in zip(measured, expected))):
        raise ValueError(f"{path.name} differs from the model envelope: {measured}")
    print(f"{path.name}: {bounds.xlen:.3f} x {bounds.ylen:.3f} mm, "
          f"z {bounds.zmin:.3f} to {bounds.zmax:.3f} mm, {count} solids")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).parent)
    output = parser.parse_args().output_dir
    output.mkdir(parents=True, exist_ok=True)
    for build in (toggle, encoder):
        export_and_check(build, output)


if __name__ == "__main__":
    main()
