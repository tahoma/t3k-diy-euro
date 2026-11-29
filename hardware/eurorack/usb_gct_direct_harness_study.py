#!/usr/bin/env python3
"""Fit the through-hole GCT carrier and a direct Seed3 harness on both panels."""

import argparse
import json
from pathlib import Path

import cadquery as cq

from usb_amphenol_harness_study import HarnessConnection, VARIANTS, check_harness, export_assembly
from usb_gct_carrier_study import (
    CARRIER_SEAT_X, CARRIER_THICKNESS, OPENING_HEIGHT, carrier_and_slots, gct_pose,
    joint_envelopes, tail_solder_space,
)
from usb_j1_stack_study import FACE_BACK, IO_BACK, IO_FRONT, board_pair, box, centered, panel_geometry
from usb_seed_route_study import checked_clear, seat_parts


# DF13 7-position through-hole header and mating socket. Use the vendor body
# dimensions and conservative envelopes for the socket position and wire breakout.
EXIT_Y, EXIT_Z = 22.0, 17.55
HEADER_Y, HEADER_LENGTH, HEADER_HEIGHT = 27.40, 5.40, 3.60
CONTACT_HEIGHT, ROW_WIDTH = 2.35, 10.40
SOCKET_FRONT_Y, SOCKET_LENGTH = 26.30, 4.0
CARRIER_WITHDRAWAL = 4.0
ARM_START_Y, ARM_END_Y, ARM_BACK = 17.65, 33.15, 22.60
POCKET_X = (-2.00, 2.99)
POCKET_Y = (17.65, 33.45)
SCALLOP_Y, SCALLOP_FRONT = (17.75, 27.25), 12.0
SIDE_NOTCH_Y = (21.85, 26.85)
PICKUP_Y, PICKUP_Z = 26.05, 18.85
PICKUP_RADIUS, TOOL_PIN_RADIUS = 0.55, 0.40


def df13_pin_holes(seat):
    # The pin row is along depth, 4.50 mm behind the mating face.
    return [
        cq.Solid.makeCylinder(
            0.30, CARRIER_THICKNESS + 0.20,
            cq.Vector(seat - 0.10, HEADER_Y + 4.50, EXIT_Z + i * 1.25),
            cq.Vector(1, 0, 0),
        )
        for i in range(-3, 4)
    ]


def daughterboard_and_io_pockets(x, y):
    first_card, slots = carrier_and_slots(x, y)
    seat = x + CARRIER_SEAT_X
    arm = box(seat, seat + CARRIER_THICKNESS, ARM_START_Y, ARM_END_Y, 8.75, ARM_BACK)
    bridge = box(seat, seat + CARRIER_THICKNESS, 17.45, 18.0, 8.75, IO_FRONT)
    scallop = box(seat - 0.1, seat + CARRIER_THICKNESS + 0.1,
                  *SCALLOP_Y, SCALLOP_FRONT, ARM_BACK + 0.10)
    card = first_card.fuse(bridge, arm).cut(scallop, *df13_pin_holes(seat))
    if len(card.Solids()) != 1:
        raise ValueError("Direct harness carrier must be a single PCB")
    pocket = box(x + POCKET_X[0], x + POCKET_X[1], *POCKET_Y, IO_FRONT - 0.10, IO_BACK + 0.10)
    return card, slots, pocket


def breakout_envelopes(x):
    # The jacket starts round. Flatten the individual wires before spreading
    # them along the contact row so the breakout stays clear of SELECT's pads.
    sections = ((EXIT_Y, 1.65, 1.65), (23.0, 0.90, 1.75), (SOCKET_FRONT_Y, 0.75, 4.20))
    profiles = [
        cq.Wire.makePolygon(
            [cq.Vector(x + dx, y, EXIT_Z + dz)
             for dx, dz in ((-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz))],
            close=True,
        )
        for y, hx, hz in sections
    ]
    fanout = cq.Solid.makeLoft(profiles, ruled=True)
    spans = []
    for (y0, hx0, hz0), (y1, hx1, hz1) in zip(sections, sections[1:]):
        hx, hz = max(hx0, hx1), max(hz0, hz1)
        spans.append(box(x - hx, x + hx, y0 - CARRIER_WITHDRAWAL, y1, EXIT_Z - hz, EXIT_Z + hz))
    return fanout, spans[0].fuse(*spans[1:])


def plug_pickup(x):
    # A nonconductive saddle on the exposed cable-entry lip of the rigid plug.
    # The coupling to the plug is an envelope, pending a physical grip sample.
    latch = box(x + 0.55, x + 4.15, 25.05, 27.05, 17.50, 20.20)
    hole = cq.Solid.makeCylinder(
        PICKUP_RADIUS, 1.55, cq.Vector(x + 2.75, PICKUP_Y, PICKUP_Z), cq.Vector(1, 0, 0)
    )
    return latch.cut(hole)


def df13_connection(x):
    seat = x + CARRIER_SEAT_X
    cx = seat - CONTACT_HEIGHT
    z0, z1 = EXIT_Z - ROW_WIDTH / 2, EXIT_Z + ROW_WIDTH / 2
    header = box(seat - HEADER_HEIGHT, seat, HEADER_Y, HEADER_Y + HEADER_LENGTH, z0, z1)
    # The coupling of socket and header is intentional; use outer envelopes.
    socket = box(cx - 1.30, cx + 2.00, SOCKET_FRONT_Y, SOCKET_FRONT_Y + SOCKET_LENGTH, z0, z1)
    fanout, fanout_sweep = breakout_envelopes(cx)
    grip = plug_pickup(x)
    installed = header.fuse(socket, fanout, grip)
    pickup_sweep = box(x + 0.55, x + 4.15, 25.05 - CARRIER_WITHDRAWAL, 27.05, 17.50, 20.20)
    socket_sweep = box(cx - 1.30, cx + 2.00, SOCKET_FRONT_Y - CARRIER_WITHDRAWAL,
                       SOCKET_FRONT_Y + SOCKET_LENGTH, z0, z1)
    connection = HarnessConnection(
        "carrier DF13 mated envelope", installed, socket_sweep.fuse(fanout_sweep, pickup_sweep),
        cq.Vector(cx, EXIT_Y, EXIT_Z),
    )
    # Keepout for the 2.30 mm through-hole tails and their solder fillets on the outer face.
    pin_tails = box(seat + CARRIER_THICKNESS, seat + 2.50,
                    HEADER_Y + 4.05, HEADER_Y + 4.95, EXIT_Z - 4.20, EXIT_Z + 4.20)
    return connection, pin_tails, header, {"released plug": socket, "released breakout": fanout,
                                          "service saddle": grip}


def side_service(width, x, fixed, moving_parts, output):
    """Check an insulated pin reaching the saddle, then sliding the plug out of the module."""
    axis = cq.Vector(1, 0, 0)
    x_tip, x_handle, outside = x + 2.88, x + 4.30, width + 8.0
    tool_pin = cq.Solid.makeCylinder(
        TOOL_PIN_RADIUS, x_handle - x_tip, cq.Vector(x_tip, PICKUP_Y, PICKUP_Z), axis
    )
    tool_handle = box(x_handle, outside, PICKUP_Y - 0.80, PICKUP_Y + 0.80,
                      PICKUP_Z - 0.75, PICKUP_Z + 0.75)
    tool_sweep = box(x_tip, outside, PICKUP_Y - CARRIER_WITHDRAWAL - 0.80, PICKUP_Y + 0.80,
                     PICKUP_Z - 0.75, PICKUP_Z + 0.75)
    checked_clear(tool_sweep, "side tool through axial withdrawal", fixed)
    # The peg fits the hole throughout the tool/plug motion. Keep the grip on the
    # saddle and allow only axial travel until the plug is clear of its header.
    tool = cq.Compound.makeCompound([tool_pin, tool_handle])
    for label, feature in moving_parts.items():
        checked_clear(tool, "engaged side tool", {label: feature})
    removed = {key: part.translate((0, -CARRIER_WITHDRAWAL, 0)) for key, part in moving_parts.items()}
    side_sweeps = {}
    for label, feature in removed.items():
        bounds = feature.BoundingBox()
        sweep = box(bounds.xmin, outside, bounds.ymin, bounds.ymax, bounds.zmin, bounds.zmax)
        checked_clear(sweep, f"{label} after axial release, moved sideways", fixed)
        side_sweeps[label] = sweep

    export_assembly(output, (
        ((0.42, 0.53, 0.59), fixed),
        ((0.14, 0.67, 0.55), removed),
        ((0.88, 0.60, 0.21), {"side access with tool": tool_sweep}),
        ((0.59, 0.44, 0.77), {f"{label} lateral sweep": part for label, part in side_sweeps.items()}),
    ))
    return {
        "tool_sweep_to_carrier_mm": tool_sweep.distance(fixed["USB daughterboard"]),
        "side_plug_to_io_mm": side_sweeps["released plug"].distance(fixed["I/O PCB"]),
        "side_plug_to_processor_mm": side_sweeps["released plug"].distance(fixed["processor PCB"]),
        "side_sweep_to_carrier_mm": min(sweep.distance(fixed["USB daughterboard"]) for sweep in side_sweeps.values()),
    }


def check_variant(filename, layout, name, seed_step, gct_step, output):
    width, parts = panel_geometry(filename, layout)
    usb, display, selector = (parts[k] for k in ("usb", "display", "pot_preset"))
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, seed_pcb, stack, _, _, _ = seat_parts(width, usb, display, selector, seed_step)
    opening = centered(x, y, 4.0, OPENING_HEIGHT, -0.10, FACE_BACK + 0.10)
    stack["faceplate"] = stack["faceplate"].cut(opening)
    card, slots, pocket = daughterboard_and_io_pockets(x, y)
    # Open the outer wall only where an already-disconnected housing slides sideways.
    side_notch = box(x + POCKET_X[1] - 0.15, width, *SIDE_NOTCH_Y, IO_FRONT - 0.10, IO_BACK + 0.10)
    stack["I/O PCB"] = board_pair(width, x, 121)[0].cut(*slots, pocket, side_notch)
    # Screen the projected pad zone behind SELECT and the first parameter row as well.
    stack["SELECT rear pins budget"] = centered(selector["x_mm"], selector["y_mm"], 13.0, 14.0,
                                                IO_BACK, 15.60)
    for key in ("pot_drive", "pot_noise_gate", "pot_level", "pot_bass", "pot_mid", "pot_treble"):
        pot = parts[key]
        stack[f"{key} body and tails budget"] = centered(pot["x_mm"], pot["y_mm"], 12.50, 11.35,
                                                          FACE_BACK, 15.60)
    gct = gct_pose(gct_step, x, y)
    checked_clear(gct, "GCT receptacle in its carrier", {"carrier PCB": card})
    _, anchors = joint_envelopes(x)
    connection, pin_tails, header, moving_parts = df13_connection(x)
    inlet = {
        "GCT receptacle": gct, "USB daughterboard": card, "GCT solder space": tail_solder_space(x, y),
        "mechanical tab retention": anchors, "DF13 solder tail space": pin_tails,
    }
    for label, feature in inlet.items():
        checked_clear(feature, label, stack)
    extent = cq.Compound.makeCompound([*inlet.values(), connection.installed]).BoundingBox()
    if extent.xmin < 0 or extent.xmax > width:
        raise ValueError("The carrier or connection protrudes past a panel side")
    summary = check_harness(width, usb, display, name, output, seed_x, seed_pcb, stack, inlet,
                            "gct-direct", "mechanical tab retention", connection=connection)
    # The cable is free after disconnecting the Seed first. Check rigid plug parts
    # and the short breakout against the rest of the assembled module.
    summary["assembled_service"] = side_service(
        width, x, stack | inlet | {"fixed DF13 header": header}, moving_parts,
        output / f"{name}-gct-direct-side-service.step",
    )
    summary.update({
        "carrier_cable_exit_xyz_mm": list(connection.cable_exit.toTuple()),
        "carrier_plug_withdrawal_mm": CARRIER_WITHDRAWAL,
        "connection_to_processor_mm": connection.installed.distance(stack["processor PCB"]),
        "connection_to_io_mm": connection.installed.distance(stack["I/O PCB"]),
        "connection_to_select_rear_mm": connection.installed.distance(stack["SELECT rear pins budget"]),
        "carrier_to_display_mm": min(s.distance(stack["display carrier"]) for s in inlet.values()),
        "carrier_and_connection_to_j1_mm": min(s.distance(stack["J1"])
                                               for s in (*inlet.values(), connection.installed)),
        "plug_sweep_to_io_mm": connection.withdrawal.distance(stack["I/O PCB"]),
        "plug_sweep_to_select_rear_mm": connection.withdrawal.distance(stack["SELECT rear pins budget"]),
        "right_edge_gap_mm": width - extent.xmax,
        "io_pocket_xy_size_mm": [POCKET_X[1] - POCKET_X[0], POCKET_Y[1] - POCKET_Y[0]],
    })
    export_assembly(output / f"{name}-gct-direct-carrier-detail.step", (
        ((0.40, 0.56, 0.50), {"USB daughterboard": card}),
        ((0.73, 0.77, 0.81), {"front USB receptacle": gct}),
        ((0.12, 0.66, 0.55), {connection.label: connection.installed}),
        ((0.86, 0.60, 0.25), {"mechanical tab retention": anchors, "DF13 solder tail space": pin_tails}),
    ))
    return summary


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
