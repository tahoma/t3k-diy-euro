#!/usr/bin/env python3
"""Export the Dev v1 Qingpu TS and Same Sky TRS mechanical models.

Run with CadQuery 2.8 using `python3 jack_models.py --output-dir /tmp/jacks`.
The models use millimeters, with the socket axis at X=Y=0 and the PCB seating
surface at Z=0. X equals footprint X and Y is minus footprint Y. Positive Z
toward the plug matches a top-mounted KiCad footprint at zero model transform.

Qingpu WQP-WQP518MA manufacturer drawing, hosted by Tayda
https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf
Qingpu W-QP-NUT-H fit-coupon accessory dimensions, Tayda A-7899
https://www.taydaelectronics.com/hex-nut-for-3-5mm-phone-jack.html
Same Sky SJ3-350103A manufacturer drawing, page 2
https://www.sameskydevices.com/product/resource/sj3-350103a.pdf#page=2
Same Sky SJ3-35053D manufacturer drawing, page 2
https://www.sameskydevices.com/product/resource/sj3-3505x.pdf#page=2
Same Sky SJ3-35063BG manufacturer drawing, page 2
https://www.sameskydevices.com/product/resource/sj3-3506x.pdf#page=2
"""

import argparse
from pathlib import Path

import cadquery as cq


BLACK = cq.Color(0.12, 0.12, 0.12)
NICKEL = cq.Color(0.69, 0.70, 0.68)
CONTACT = cq.Color(0.77, 0.76, 0.70)


def cylinder(diameter, height, z=0, x=0, y=0):
    return cq.Solid.makeCylinder(diameter / 2, height, cq.Vector(x, y, z))


def centered_box(width, length, height, z=0, x=0, y=0):
    return cq.Solid.makeBox(width, length, height, cq.Vector(x - width / 2, y - length / 2, z))


def add(assembly, parts):
    for name, shape, color in parts:
        if not shape.isValid():
            raise ValueError(f"Invalid solid in {assembly.name} {name}")
        assembly.add(shape, name=name, color=color)


def qingpu():
    jack = cq.Assembly(name="Qingpu_WQP518MA")
    # Drawing envelope. Exterior housing keys and recesses are simplified to
    # the enclosing prism. Ø3.60 represents the jack mouth and plug relief.
    mouth = cylinder(3.60, 15.0, -0.1)
    body = centered_box(9.0, 10.5, 9.0, y=0.75).cut(mouth)
    # Ø6 bushing projects 5.5 above the body. The first 1.0 is unthreaded.
    # The 4.5 mm threaded section and its small entry bevel use the major
    # diameter clearance envelope. Keep the nut as a separate solid.
    shoulder = cylinder(6.0, 1.0, 9.0).cut(mouth)
    threaded = cylinder(6.0, 4.5, 10.0).cut(mouth)
    # The supplier lists outer diameter 7.8 and thickness 1.25 for the
    # separately sold hex nut. Interpret the diameter across corners and
    # verify that convention on the received part before claiming clearance.
    # Its z=11.6 seat illustrates a 10 mm setback and 1.6 mm faceplate.
    # Use Ø6.02 relief around the smooth proxy bushing. The supplier lists
    # the real threaded bore as Ø5.5. Threads and wrench access are omitted.
    nut = cq.Workplane("XY", origin=(0, 0, 11.6)).polygon(6, 7.8).extrude(1.25).val()
    nut = nut.cut(cylinder(6.02, 1.45, 11.5))

    # Drawing top-view coordinates transformed from footprint Y; physical
    # T/TN/S exist on either footprint even when TN is electrically unused.
    # The drawing calls out the slots and 3.5 mm projection. T/TN blade
    # widths and all sheet thicknesses are simplified proxies inside those
    # slots. The sleeve has the indicated 0.8 mm width and a proxy bend.
    tip = centered_box(1.2, 0.30, 3.5, -3.5, y=4.92)
    normal = centered_box(1.2, 0.30, 3.5, -3.5, y=-3.38)
    sleeve_profile = [
        (-6.63, -3.5), (-6.33, -3.5), (-6.33, 0.0), (-5.75, 7.55),
        (-5.37, 8.20), (-4.55, 8.48), (-4.42, 8.48), (-4.42, 8.78),
        (-4.60, 8.78), (-5.54, 8.48), (-6.04, 7.65), (-6.63, 0.0),
    ]
    sleeve = cq.Workplane("YZ", origin=(-0.4, 0, 0)).polyline(sleeve_profile).close().extrude(0.8).val()
    add(jack, [
        ("Housing", body, BLACK), ("Bushing_shoulder", shoulder, NICKEL),
        ("Thread_major_diameter_envelope", threaded, NICKEL), ("W_QP_NUT_H_envelope", nut, NICKEL),
        ("T_3_tip_lead", tip, CONTACT), ("TN_2_normal_lead", normal, CONTACT),
        ("S_1_sleeve_lead", sleeve, CONTACT),
    ])
    leads = [(0, 4.92, -1.0), (0, -3.38, -1.0), (0, -6.48, -1.0)]
    return jack, (-4.5, 4.5, -6.63, 6.0, -3.5, 14.5), leads, None


def same_sky():
    jack = cq.Assembly(name="Same_Sky_SJ3_350103A")
    # Drawing envelope is 6 × 8 × 11.5 above the seat. Mold corner radius
    # is illustrative. The Ø6 nose adds 3.0 and has no mounting thread.
    housing = cq.Workplane("XY").rect(6.0, 8.0).extrude(11.5).edges("|Z").fillet(0.6).val()
    bore = cylinder(3.60, 14.1, 0.5)
    body = housing.fuse(cylinder(6.0, 3.0, 11.5)).cut(bore)
    # The drawing gives 1.0 mm projection and a Ø1.20 PCB drill. Ø1.0 boss
    # is a proxy inside the drill. The three 1.2 mm blade widths and 3 mm
    # projection follow the drawing. Use 0.30 mm stock and square ends.
    boss = cylinder(1.0, 1.0, -1.0, x=-2.40)
    sleeve = centered_box(1.2, 0.30, 3.0, -3.0, x=0.90, y=2.25)
    ring = centered_box(1.2, 0.30, 3.0, -3.0, x=0.90, y=-2.25)
    tip = centered_box(0.30, 1.2, 3.0, -3.0, x=2.30)
    add(jack, [
        ("PBT_housing_and_smooth_nose", body, BLACK), ("Locating_boss_proxy", boss, BLACK),
        ("S_1_sleeve_lead", sleeve, CONTACT), ("R_2_ring_lead", ring, CONTACT),
        ("T_3_tip_lead", tip, CONTACT),
    ])
    leads = [(0.90, 2.25, -1.5), (0.90, -2.25, -1.5), (2.30, 0, -1.5)]
    return jack, (-3.0, 3.0, -4.0, 4.0, -3.0, 14.5), leads, (-2.4, 0, -0.5)


def same_sky_normalled():
    jack = cq.Assembly(name="Same_Sky_SJ3_35053D")
    # The two molded corners are illustrated in the drawing but their bevel
    # is not dimensioned. The shoulder and smooth thread major diameter give
    # the drawing's seating and mating envelopes. No nut is modeled.
    profile = [(-5.6, -4.5), (4.25, -4.5), (5, -3), (5, 3), (4.25, 4.5), (-5.6, 4.5)]
    housing = cq.Workplane("XY").polyline(profile).close().extrude(13.0).val()
    bore = cylinder(3.60, 14.1, 3.5)
    housing = housing.cut(bore)
    bushing = cylinder(8.0, 4.5, 13.0).cut(bore)

    # Leads are simplified rectangular envelopes at the drawing's pad centers.
    # The manufacturer specifies a 2.00 mm blade width and 4.5 mm projection.
    sleeve = centered_box(2.0, 0.25, 4.5, -4.5, x=0.60, y=-3.50)
    tip = centered_box(0.25, 2.0, 4.5, -4.5, x=-4.30)
    ring = centered_box(0.30, 2.0, 4.5, -4.5, x=3.80)
    tip_normal = centered_box(2.0, 0.40, 4.5, -4.5, x=-1.90, y=3.50)
    ring_normal = centered_box(2.0, 0.30, 4.5, -4.5, x=1.75, y=3.50)
    add(jack, [
        ("PBT_housing", housing, BLACK), ("M8_thread_major_diameter_envelope", bushing, NICKEL),
        ("S_1_sleeve_lead", sleeve, CONTACT), ("T_2_tip_lead", tip, CONTACT),
        ("R_3_ring_lead", ring, CONTACT), ("TN_4_tip_normal_lead", tip_normal, CONTACT),
        ("RN_5_ring_normal_lead", ring_normal, CONTACT),
    ])
    leads = [(0.60, -3.50, -2.25), (-4.30, 0, -2.25), (3.80, 0, -2.25),
             (-1.90, 3.50, -2.25), (1.75, 3.50, -2.25)]
    return jack, (-5.6, 5.0, -4.5, 4.5, -4.5, 17.5), leads, None


def same_sky_isolated():
    """Model the side-entry jack from the front face of the housing."""
    jack = cq.Assembly(name="Same_Sky_SJ3_35063BG")
    axis = cq.Vector(1, 0, 0)
    nose = cq.Solid.makeCylinder(3.0, 3.0, cq.Vector(-3, 0, 2.25), axis)
    mouth = cq.Solid.makeCylinder(1.8, 13.5, cq.Vector(-3.05, 0, 2.25), axis)
    body = centered_box(11, 9, 4.5, x=5.5, y=0.2).fuse(nose).cut(mouth)
    add(jack, [("PBT_housing_and_nose", body, BLACK)])
    pin_centers = (
        (2.4, 0, 0.2, 0.8),
        (10.5, 1.6, 0.8, 0.2),
        (7.4, -3.6, 0.8, 0.25),
        (10.5, -1.6, 0.8, 0.2),
        (8.5, 3.1, 0.8, 0.2),
        (10.5, 4.5, 0.8, 0.2),
    )
    leads = []
    for pin, (x, y, width, length) in enumerate(pin_centers, start=1):
        lead = centered_box(width, length, 2, -2, x=x, y=y)
        add(jack, [(f"Contact_{pin}", lead, CONTACT)])
        leads.append((x, y, -1))
    for pin, (x, y) in enumerate(((3.5, 3.5), (3.5, -3)), start=1):
        add(jack, [(f"Locating_boss_{pin}", cylinder(1, 1, -1, x, y), BLACK)])
    return jack, (-3, 11, -4.3, 4.7, -2, 5.25), leads, (3.5, 3.5, -0.5)


def export_and_check(output_dir, filename, model):
    assembly, bounds, leads, locator = model
    path = output_dir / filename
    assembly.export(str(path))
    path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")
    result = cq.importers.importStep(str(path)).val()
    box = result.BoundingBox()
    exported_bounds = (box.xmin, box.xmax, box.ymin, box.ymax, box.zmin, box.zmax)
    if not all(abs(got - expected) < 1e-5 for got, expected in zip(exported_bounds, bounds)):
        raise ValueError(f"Unexpected STEP bounds for {filename} {exported_bounds}")

    solids = result.Solids()
    if not result.isValid() or len(solids) != len(assembly.children):
        raise ValueError(f"STEP did not preserve the named solids for {filename}")
    matched_leads = [next(index for index, solid in enumerate(solids) if solid.isInside(cq.Vector(*point)))
                     for point in leads]
    if len(set(matched_leads)) != len(leads):
        raise ValueError(f"STEP leads failed the separate pad checks for {filename}")
    if locator is not None and not any(solid.isInside(cq.Vector(*locator)) for solid in solids):
        raise ValueError(f"STEP missing the locating boss for {filename}")
    print(f"{filename} {len(solids)} solids, bounds {tuple(round(v, 3) for v in exported_bounds)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    export_and_check(args.output_dir, "Qingpu_WQP518MA.step", qingpu())
    export_and_check(args.output_dir, "Same-Sky_SJ3-350103A.step", same_sky())
    export_and_check(args.output_dir, "Same-Sky_SJ3-35053D.step", same_sky_normalled())
    export_and_check(args.output_dir, "Same-Sky_SJ3-35063BG.step", same_sky_isolated())


if __name__ == "__main__":
    main()
