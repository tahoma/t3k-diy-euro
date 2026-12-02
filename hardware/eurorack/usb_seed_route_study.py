#!/usr/bin/env python3
"""Check and export the USB-C extender, Seed3, and service envelopes for both panels."""

import argparse
import json
import math
from pathlib import Path

import cadquery as cq

from usb_j1_stack_study import (
    CLEARANCE_EPS, CORE_BACK, CORE_FRONT, FACE_BACK, IO_BACK, IO_FRONT,
    SLEEVE_END, SLEEVE_START, board_pair, box, centered, front_plate, panel_geometry,
)


# Coordinates are from the top-left of the visible panel, with +z into the rack.
RADIUS = 6.0
RIBBON_WIDTH, RIBBON_THICKNESS = 8.0, 1.5
FREE_RIBBON = 88.0
TWIST_SPAN = 24.0
WITHDRAWAL = 10.0
PORT_Y = 42.0
SEED_UNDERSIDE = CORE_BACK + 8.5
PORT_Z = SEED_UNDERSIDE + 3.28055
SEED_LENGTH = 51.15
MALE_EXIT_X, MALE_EXIT_Y, MALE_EXIT_Z = 0.0053, -1.17170, 22.02516
FEMALE_EXIT_X = -1.09805
X, Y, Z = cq.Vector(1, 0, 0), cq.Vector(0, 1, 0), cq.Vector(0, 0, 1)


def ribbon_section(point, tangent, width_axis):
    wide = width_axis * (RIBBON_WIDTH / 2)
    thick = tangent.cross(width_axis) * (RIBBON_THICKNESS / 2)
    corners = [point - wide - thick, point + wide - thick,
               point + wide + thick, point - wide + thick]
    return cq.Wire.makePolygon(corners, close=True)


def straight(start, end, width_axis):
    tangent = (end - start).normalized()
    return cq.Solid.makeLoft([ribbon_section(p, tangent, width_axis) for p in (start, end)])


def bend(start, tangent, turn, width_axis):
    """Make an easy-axis quarter bend with a fixed wide axis."""
    sections = []
    for i in range(9):
        theta = i * math.pi / 16
        rotation_tangent = tangent * math.cos(theta) + turn * math.sin(theta)
        location = start + (tangent * math.sin(theta) + turn * (1 - math.cos(theta))) * RADIUS
        sections.append(ribbon_section(location, rotation_tangent, width_axis))
    return cq.Solid.makeLoft(sections)


def twist(start):
    sections = []
    for i in range(13):
        fraction = i / 12
        angle = fraction * math.pi / 2
        wide = Y * math.cos(angle) + X * math.sin(angle)
        sections.append(ribbon_section(start + Z * (TWIST_SPAN * fraction), Z, wide))
    return cq.Solid.makeLoft(sections)


def route(inlet_x, inlet_y, seed_x, withdrawal):
    head_x = inlet_x + FEMALE_EXIT_X
    tail_x = seed_x + MALE_EXIT_X
    tail_y = PORT_Y + MALE_EXIT_Y - withdrawal
    tail_z = PORT_Z + MALE_EXIT_Z

    x_run = head_x - tail_x - 2 * RADIUS
    y_run = tail_y - inlet_y - 2 * RADIUS
    twist_z = SLEEVE_END + 2 * RADIUS
    # During withdrawal the y span loses d; each depth leg grows by d/2.
    arc_length = 2 * math.pi * RADIUS
    turnaround_z = (FREE_RIBBON - arc_length - x_run - y_run + twist_z + tail_z) / 2
    if min(x_run, y_run, turnaround_z - tail_z, turnaround_z - twist_z - TWIST_SPAN) <= 0:
        raise ValueError("the chosen free length cannot accommodate the bend and twist")

    a = cq.Vector(head_x, inlet_y, SLEEVE_END)
    b = a + (Z - X) * RADIUS
    c = b - X * x_run
    d = c + (Z - X) * RADIUS
    e = d + Z * TWIST_SPAN
    f = cq.Vector(tail_x, inlet_y, turnaround_z)
    g = f + (Z + Y) * RADIUS
    h = g + Y * y_run
    i = h + (Y - Z) * RADIUS
    j = cq.Vector(tail_x, tail_y, tail_z)
    pieces = [bend(a, Z, -X, Y), straight(b, c, Y), bend(c, -X, Z, Y), twist(d),
              straight(e, f, X), bend(f, Z, Y, X), straight(g, h, X),
              bend(h, Y, -Z, X), straight(i, j, X)]
    lengths = arc_length + x_run + y_run + TWIST_SPAN + (f - e).Length + (i - j).Length
    if not math.isclose(lengths, FREE_RIBBON, abs_tol=1e-8):
        raise ValueError("service pose changes the cable length")
    return cq.Compound.makeCompound(pieces), [tuple(p.toTuple()) for p in (a,b,c,d,e,f,g,h,i,j)]


def checked_clear(part, part_name, obstacles):
    for name, obstacle in obstacles.items():
        if part.intersect(obstacle).Volume() > CLEARANCE_EPS:
            raise ValueError(f"{part_name} intersects {name}")


def seat_parts(width, usb, display, selector, seed_step):
    x, y = usb["x_mm"], usb["y_mm"]
    dx, dy = display["x_mm"], display["y_mm"]
    left = (width - 28) / 2
    seed_x = left + 10.5
    seed_y = PORT_Y + 1.28
    shell = centered(x, y, 3.16, 8.94, 0, SLEEVE_START)
    sleeve = centered(x, y, 4, 10.5, SLEEVE_START, SLEEVE_END)
    face = front_plate(width, x, y, dx, dy, 128.5)
    _, _, io, core = board_pair(width, x, 121)
    seed_pcb = box(seed_x - 9, seed_x + 9, seed_y, seed_y + SEED_LENGTH,
                   SEED_UNDERSIDE, SEED_UNDERSIDE + 1.60055)
    seed = seed_step.translate((seed_x - 9, seed_y, SEED_UNDERSIDE)) if seed_step else seed_pcb
    sockets = cq.Compound.makeCompound([
        box(c - 1.53, c + 1.53, seed_y + 0.175, seed_y + 50.975,
            CORE_BACK, SEED_UNDERSIDE) for c in (seed_x - 7.62, seed_x + 7.62)
    ])
    receiver = box(seed_x - 5.65, seed_x + 5.65, PORT_Y, PORT_Y + 7.7,
                   SEED_UNDERSIDE + 0.97555, SEED_UNDERSIDE + 4.86093)
    display_carrier = centered(dx, dy, 20, 10, FACE_BACK, 10)
    rail = cq.Compound.makeCompound([box(0, width, 0, 6, FACE_BACK, CORE_FRONT),
                                     box(0, width, 122.5, 128.5, FACE_BACK, CORE_FRONT)])
    j1 = centered(left + 10.5, 13, 19, 8, IO_BACK, CORE_FRONT)
    j2 = centered(width / 2, 116, 20.5, 8, IO_BACK, CORE_FRONT)

    # A front split collar and two thin rails reserve a load path to the rear stop.
    # The fork bears only on the two outer ends of a suitable rigid sleeve shoulder.
    collar = centered(x, y, 6.6, 11.5, FACE_BACK, 7).cut(
        centered(x, y, 3.36, 9.14, FACE_BACK - 0.1, SLEEVE_START)).cut(
            centered(x, y, 4, 10.5, SLEEVE_START, 7.1))
    rails = [
        box(a, b, y - 5.25, y + 5.25, 7, SLEEVE_END + 0.4)
        for a, b in ((x - 2.3, x - 2.0), (x + 2.0, x + 2.3))
    ]
    stop = [
        box(x - 2.3, x + 2.3, a, b, SLEEVE_END, SLEEVE_END + 0.4)
        for a, b in ((y - 5.25, y - 4.15), (y + 4.15, y + 5.25))
    ]
    # The foot is reserved for fasteners in the I/O PCB below the notch, with
    # load returned to the faceplate through the I/O board standoffs.
    foot = box(x - 1.7, x + 1.7, y + 5.5, 24, 3, IO_FRONT)
    retainer = collar.fuse(foot, *rails, *stop)
    if len(retainer.Solids()) != 1:
        raise ValueError("USB retainer segments are disconnected")
    selector_body = centered(selector["x_mm"], selector["y_mm"], 13, 14, FACE_BACK, IO_FRONT)
    items = {"faceplate": face, "I/O PCB": io, "processor PCB": core, "J1": j1, "J2": j2,
             "display carrier": display_carrier, "rail bands": rail, "Seed3": seed,
             "Seed socket pair": sockets, "SELECT body": selector_body}
    if seed_step is None:
        items["Seed receptacle"] = receiver
    checked_clear(retainer, "USB retainer budget", items)
    checked_clear(sleeve, "USB sleeve", items)
    checked_clear(shell, "USB receptacle", items)
    return seed_x, seed_pcb, items, retainer, sleeve, shell


def seed_plug(seed_x, d):
    y = PORT_Y - d
    rigid = box(seed_x - 4.85, seed_x + 4.85, y - 3.08, y - 0.36,
                PORT_Z - 1.95, PORT_Z + MALE_EXIT_Z)
    blade = box(seed_x - 4.125, seed_x + 4.125, y - 2.70, y + 6.65,
                PORT_Z - 1.20, PORT_Z + 1.20)
    return rigid, blade


def external_plug(width, x, y, display):
    # Representative slim external plug, with the user's hand outside the rack.
    boot = centered(x, y, 8.0, 14.0, -22.0 - WITHDRAWAL, -0.2)
    dx, dy = display["x_mm"], display["y_mm"]
    display_window = centered(dx, dy, 16, 6.5, -1, 0)
    nose_sweep = centered(x, y, 2.4, 8.25, -WITHDRAWAL, 6.65)
    checked_clear(boot, "external boot", {"front display opening": display_window})
    if boot.BoundingBox().xmax > width:
        raise ValueError("external plug overmold crosses the panel edge")
    return boot, nose_sweep


def export_variant(width, usb, display, selector, name, output, seed_step):
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, seed_pcb, items, retainer, sleeve, shell = seat_parts(width, usb, display, selector, seed_step)
    outer_boot, outer_nose = external_plug(width, x, y, display)

    # The plug's shell sliding inside the receptacle is an intentional mating intersection.
    # Check its penetration against the Seed PCB and its sweep against the rest of the stack.
    sweep = box(seed_x - 4.85, seed_x + 4.85, PORT_Y - 3.08 - WITHDRAWAL, PORT_Y - 0.36,
                PORT_Z - 1.95, PORT_Z + MALE_EXIT_Z)
    checked_clear(sweep, "internal rigid plug withdrawal", items)
    checked_clear(box(seed_x - 4.125, seed_x + 4.125, PORT_Y - 2.70 - WITHDRAWAL,
                      PORT_Y + 6.65, PORT_Z - 1.2, PORT_Z + 1.2),
                  "internal blade sweep", {"Seed PCB": seed_pcb, **{n: p for n, p in items.items()
                                                                    if n not in ("Seed3", "Seed receptacle")}})
    # Side jaws approach from the open rear. They grip the rigid boot, above the port.
    grip = cq.Compound.makeCompound([
        box(a, b, PORT_Y - WITHDRAWAL - 6.5, PORT_Y - 0.3, PORT_Z + 4, 80)
        for a, b in ((seed_x - 8, seed_x - 4.85), (seed_x + 4.85, seed_x + 8))
    ])
    checked_clear(grip, "rear tool approach", items)

    poses = {}
    for travel in (0, 2.5, 5, 7.5, WITHDRAWAL):
        ribbon, joints = route(x, y, seed_x, travel)
        rigid, blade = seed_plug(seed_x, travel)
        obstacle_set = {**items, "female sleeve": sleeve, "panel retainer": retainer,
                        "internal plug": rigid, "rear tool approach": grip}
        checked_clear(ribbon, f"USB ribbon at {travel:g} mm withdrawal", obstacle_set)
        if ribbon.BoundingBox().xmin < 0 or ribbon.BoundingBox().xmax > width:
            raise ValueError("ribbon leaves side bounds")
        poses[travel] = (ribbon, rigid, blade, joints)

    colors = {"faceplate": (0.26, 0.30, 0.36), "display carrier": (0.37, 0.61, 0.84),
              "J1": (0.75, 0.48, 0.2), "J2": (0.75, 0.48, 0.2)}
    summary = {"inlet": [x, y], "seed_mouth": [seed_x, PORT_Y, PORT_Z], "poses": {}}
    for travel, pose_name in ((0, "seated"), (WITHDRAWAL, "withdrawn")):
        ribbon, rigid, blade, joints = poses[travel]
        assembly = cq.Assembly(name=f"{name}-usb-{pose_name}")
        for kind, part in items.items():
            rgb = colors.get(kind, (0.40, 0.58, 0.47))
            assembly.add(part, name=kind.replace(" ", "_"), color=cq.Color(*rgb))
        for kind, part in (("panel_USB_shell", shell), ("panel_USB_sleeve", sleeve),
                           ("retainer_trial", retainer), ("ribbon", ribbon),
                           ("Seed_plug_boot", rigid), ("Seed_plug_blade", blade)):
            assembly.add(part, name=kind, color=cq.Color(0.09, 0.66, 0.59))
        assembly.export(str(output / f"{name}-usb-{pose_name}.step"))
        summary["poses"][pose_name] = {"joints": joints, "depth": ribbon.BoundingBox().zmax,
                                        "grip_axes": [seed_x - 8, seed_x + 8],
                                        "plug_bounds": [rigid.BoundingBox().ymin, rigid.BoundingBox().ymax]}
    service = cq.Assembly(name=f"{name}-USB-travel")
    for kind, part in (("Seed_plug_sweep", sweep), ("rear_tool_approach", grip),
                       ("external_boot_sweep", outer_boot), ("external_nose_sweep", outer_nose)):
        service.add(part, name=kind, color=cq.Color(0.90, 0.54, 0.16))
    service.export(str(output / f"{name}-usb-travel.step"))
    print(f"{name}: seated {summary['poses']['seated']['depth']:.2f} mm, "
          f"withdrawn {summary['poses']['withdrawn']['depth']:.2f} mm; "
          f"{FREE_RIBBON:g} mm free length, R{RADIUS:g}, twist over {TWIST_SPAN:g} mm")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--seed-step", type=Path, help="official Seed3 Rev5 CAD in vendor coordinates")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    seed_step = cq.importers.importStep(str(args.seed_step)).val() if args.seed_step else None
    summary = {}
    for filename, layout_id, name in (("mono-layout.json", "6hp-mono", "t3k-mono"),
                                       ("layout.json", "8hp-compact", "st3k-stereo")):
        width, placements = panel_geometry(filename, layout_id)
        summary[name] = export_variant(width, placements["usb"], placements["display"],
                                       placements["pot_preset"], name, args.output_dir, seed_step)
    (args.output_dir / "usb-route-dimensions.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
