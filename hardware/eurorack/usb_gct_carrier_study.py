#!/usr/bin/env python3
"""Check the perpendicular GCT USB4085 carrier on both fixed-opening panels."""

import argparse
import json
from pathlib import Path

import cadquery as cq

from usb_amphenol_harness_study import VARIANTS, check_harness, export_assembly
from usb_j1_stack_study import FACE_BACK, IO_BACK, IO_FRONT, board_pair, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, WITHDRAWAL, checked_clear, seat_parts


# KiCad's USB4085 model has the front normal along -Y and its seating plane at Z=0.
# The 120-degree rotation maps local X to panel -Y, local Y to depth, local Z to panel -X.
GCT_NOSE = (2.975, -8.61, 1.87)
CARRIER_THICKNESS = 0.80
CARRIER_SEAT_X = GCT_NOSE[2] + 0.02  # KiCad shell details dip 0.01 mm under its board datum
CARRIER_Y = (6.90, 17.60)
CARRIER_FRONT = 2.51
TABS_Y = ((8.60, 9.90), (15.55, 17.05))
TAB_BACK = 13.80
OPENING_HEIGHT = 9.55


def gct_pose(part, x, y):
    model_x, model_y, model_z = GCT_NOSE
    return part.rotate((0, 0, 0), (1, -1, -1), 120).translate(
        (x + model_z, y + model_x, -model_y)
    )


def tail_solder_space(x, y):
    """Signal-tail and rear-stake solder working space near the right panel edge."""
    return box(x + 2.65, x + 4.20, y - 4.75, y + 4.75, 6.45, 9.00)


def carrier_and_slots(x, y):
    seat = x + CARRIER_SEAT_X

    def card(a, b, z0, z1):
        return box(seat, seat + CARRIER_THICKNESS, a, b, z0, z1)

    pcb = card(*CARRIER_Y, CARRIER_FRONT, IO_FRONT)
    pcb = pcb.fuse(*(card(a, b, IO_FRONT, TAB_BACK) for a, b in TABS_Y))
    drills = [
        cq.Solid.makeCylinder(
            0.20, CARRIER_THICKNESS + 0.20,
            cq.Vector(seat - 0.10, y + GCT_NOSE[0] - row * 0.85, 8.61 - setback),
            cq.Vector(1, 0, 0),
        )
        for row in range(8) for setback in (0, 1.35)
    ]
    # Rectangular slot envelopes for the four GCT shell stakes.
    for loc_x in (-1.35, 7.30):
        slot_y = y + GCT_NOSE[0] - loc_x
        for setback, length in ((0.98, 2.10), (4.36, 1.40)):
            slot_z = 8.61 - setback
            drills.append(box(seat - 0.10, seat + CARRIER_THICKNESS + 0.10,
                              slot_y - 0.30, slot_y + 0.30,
                              slot_z - length / 2, slot_z + length / 2))
    substrate = pcb.cut(*drills)
    io_slots = [
        box(seat - 0.15, seat + CARRIER_THICKNESS + 0.15,
            a - 0.15, b + 0.15, IO_FRONT - 0.10, IO_BACK + 0.10)
        for a, b in TABS_Y
    ]
    return substrate, io_slots


def joint_envelopes(x):
    seat = x + CARRIER_SEAT_X
    # Accessible corner fillets are in front of the I/O PCB, across seven 1.27 mm lands.
    lands = cq.Compound.makeCompound([
        box(seat - 0.85, seat, y - 0.32, y + 0.32, IO_FRONT - 0.85, IO_FRONT)
        for y in (8.45 + n * 1.27 for n in range(7))
    ])
    # Reserve separate structural solder/retention at the through-board tongue ends.
    anchors = cq.Compound.makeCompound([
        box(seat - 0.55, seat + CARRIER_THICKNESS + 0.55, a - 0.15, b + 0.15, IO_BACK, 14.15)
        for a, b in TABS_Y
    ])
    return lands, anchors


def check_variant(filename, layout, name, seed_step, gct_step, output):
    width, parts = panel_geometry(filename, layout)
    usb, display, selector = (parts[k] for k in ("usb", "display", "pot_preset"))
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, seed_pcb, stack, _, _, _ = seat_parts(width, usb, display, selector, seed_step)
    gct = gct_pose(gct_step, x, y)
    art_gap = gct.distance(stack["faceplate"])
    checked_clear(gct, "GCT in the nominal sketch opening", {"faceplate": stack["faceplate"]})
    cutout = centered(x, y, 4.0, OPENING_HEIGHT, -0.10, FACE_BACK + 0.10)
    stack["faceplate"] = stack["faceplate"].cut(cutout)

    carrier, io_slots = carrier_and_slots(x, y)
    stack["I/O PCB"] = board_pair(width, x, 121)[0].cut(*io_slots)
    checked_clear(gct, "GCT receptacle", stack)
    checked_clear(carrier, "GCT daughterboard", stack)
    checked_clear(gct, "GCT body/terminals in daughterboard drills", {"daughterboard": carrier})
    lands, anchors = joint_envelopes(x)
    inlet = {"GCT receptacle": gct, "USB daughterboard": carrier,
             "USB solder working space": tail_solder_space(x, y), "90-degree solder lands": lands,
             "structural joint keepout": anchors}
    for label, feature in inlet.items():
        checked_clear(feature, label, stack)
    installed_inlet = cq.Compound.makeCompound(list(inlet.values()))
    ext = installed_inlet.BoundingBox()
    if ext.xmin < 0 or ext.xmax > width:
        raise ValueError("The inlet protrudes past a panel side")

    summary = check_harness(width, usb, display, name, output, seed_x, seed_pcb, stack, inlet,
                            "gct", "structural joint keepout")
    summary["inline_female_to_female_screen"] = inline_coupler_screen(
        width, x, y, seed_x, gct, stack, output / f"{name}-gct-inline-coupler.step"
    )
    summary.update({
        "receptacle_depth_mm": gct.BoundingBox().zmax,
        "inlet_joint_depth_mm": ext.zmax,
        "inlet_clearance_mm": {k: min(s.distance(stack[k]) for s in inlet.values())
                               for k in ("display carrier", "J1", "rail bands")},
        "inlet_to_right_edge_mm": width - ext.xmax,
        "shell_to_original_cutout_mm": art_gap,
        "shell_to_trial_cutout_mm": gct.distance(stack["faceplate"]),
    })
    export_assembly(output / f"{name}-gct-carrier-detail.step", (
        ((0.33, 0.55, 0.49), {"USB daughterboard": carrier}),
        ((0.74, 0.77, 0.81), {"GCT receptacle": gct}),
        ((0.75, 0.47, 0.16), {"90-degree solder lands": lands, "structural anchors": anchors}),
    ))
    return summary


def inline_coupler_screen(width, x, y, seed_x, front_socket, stack, output):
    """Screen a second socket with a straight rear plug, using only rigid envelopes."""
    body_depth = front_socket.BoundingBox().zmax
    compact_mouth = 2 * body_depth + 0.50
    separated_mouth = IO_BACK + 0.50 + body_depth

    def rear_socket(mouth):
        pivot_z = mouth / 2
        return front_socket.rotate((x, y, pivot_z), (x + 1, y, pivot_z), 180)

    # The GCT mating drawing shows 2.10 mm of plug shell exposed. Use the
    # SparkFun ACCA-2517 P2 outline as a representative straight overmold.
    def rear_plug(mouth):
        shoulder = mouth + 2.10
        nose = centered(x, y, 2.40, 8.25, mouth - 4.55, shoulder)
        boot = centered(x, y, 7.40, 12.40, shoulder, shoulder + 22)
        return nose, boot

    compact_rear = rear_socket(compact_mouth)
    _, compact_boot = rear_plug(compact_mouth)
    compact_overlaps = {
        "I/O PCB": compact_rear.intersect(stack["I/O PCB"]).Volume(),
        "processor PCB": compact_boot.intersect(stack["processor PCB"]).Volume(),
    }
    if any(volume <= 0 for volume in compact_overlaps.values()):
        raise ValueError("The compact inline trial should reproduce both board overlaps")

    seat = x + CARRIER_SEAT_X
    extension = box(seat, seat + CARRIER_THICKNESS, *CARRIER_Y,
                    CARRIER_FRONT, separated_mouth - CARRIER_FRONT)
    passage = box(seat - 0.15, seat + CARRIER_THICKNESS + 0.15,
                  CARRIER_Y[0] - 0.15, CARRIER_Y[1] + 0.15, IO_FRONT - 0.10, IO_BACK + 0.10)
    surrounding = {key: stack[key] for key in
                   ("faceplate", "I/O PCB", "processor PCB", "rail bands", "display carrier", "J1")}
    surrounding["I/O PCB"] = surrounding["I/O PCB"].cut(passage)
    rear = rear_socket(separated_mouth)
    nose, boot = rear_plug(separated_mouth)
    for label, feature in (("rear-facing receptacle", rear), ("rear plug nose", nose),
                           ("rear plug boot", boot), ("blade extension envelope", extension)):
        checked_clear(feature, label, surrounding)
    export_assembly(output, (
        ((0.40, 0.56, 0.50), surrounding),
        ((0.74, 0.77, 0.81), {"front socket": front_socket, "rear socket": rear}),
        ((0.14, 0.60, 0.51), {"carrier blade budget": extension}),
        ((0.91, 0.55, 0.19), {"example rear plug nose": nose, "example rear plug boot": boot}),
    ))
    return {
        "compact_rear_mouth_depth_mm": compact_mouth,
        "compact_overlaps_mm3": compact_overlaps,
        "screened_rear_mouth_depth_mm": separated_mouth,
        "rear_plug_cable_exit_depth_mm": boot.BoundingBox().zmax,
        "right_angle_plug_envelopes": right_angle_plug_screen(
            width, x, y, seed_x, separated_mouth,
            stack | surrounding | {"rear receptacle": rear, "coupler board budget": extension},
        ),
    }


def right_angle_plug_screen(width, x, y, seed_x, rear_mouth, obstacles):
    """Estimate the rigid ends only, using envelopes from the Adafruit cable photos."""
    # The observed flange width is about 12.4–12.9 mm, parallel to the long
    # axis of the USB shell. The ribbon leaves along the short shell axis.
    half_wide, exit_reach, far_shoulder = 6.45, 4.30, 3.20
    exposed_nose, mated_projection = 2.10, 7.00
    depth_limit, rear_travel = 39.80, 5.00

    rear = box(x - exit_reach, x + far_shoulder, y - half_wide, y + half_wide,
               rear_mouth + exposed_nose, rear_mouth + mated_projection)
    rear_sweep = box(x - exit_reach, x + far_shoulder, y - half_wide, y + half_wide,
                     rear_mouth + exposed_nose, rear_mouth + mated_projection + rear_travel)
    seed = box(seed_x - half_wide, seed_x + half_wide,
               PORT_Y - mated_projection, PORT_Y - exposed_nose,
               PORT_Z - exit_reach, PORT_Z + far_shoulder)
    seed_sweep = box(seed_x - half_wide, seed_x + half_wide,
                     PORT_Y - mated_projection - WITHDRAWAL, PORT_Y - exposed_nose,
                     PORT_Z - exit_reach, PORT_Z + far_shoulder)

    def screen(part):
        extent = part.BoundingBox()
        overlap = {}
        for name, obstacle in obstacles.items():
            volume = part.intersect(obstacle).Volume()
            if volume > 1e-6:
                overlap[name] = round(volume, 4)
        return {
            "depth_mm": extent.zmax,
            "depth_margin_mm": depth_limit - extent.zmax,
            "side_margin_mm": min(extent.xmin, width - extent.xmax),
            "overlaps_mm3": overlap,
        }

    return {
        "rear": screen(rear),
        "rear_withdrawal": screen(rear_sweep),
        "seed": screen(seed),
        "seed_withdrawal": screen(seed_sweep),
        "flipped_seed_ribbon_start_depth_mm": PORT_Z + exit_reach,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed-step", required=True, type=Path, help="official Daisy Seed3 Rev5 STEP")
    parser.add_argument("--gct-step", required=True, type=Path, help="KiCad USB4085 receptacle STEP")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seed = cq.importers.importStep(str(args.seed_step)).val()
    gct = cq.importers.importStep(str(args.gct_step)).val()
    results = {name: check_variant(file, layout, name, seed, gct, args.output)
               for file, layout, name in VARIANTS}
    (args.output / "measurements.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
