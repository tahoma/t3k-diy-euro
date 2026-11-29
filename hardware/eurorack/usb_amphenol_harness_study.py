#!/usr/bin/env python3
"""Export the fixed-opening Amphenol and removable Seed3 USB harness trial."""

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path

import cadquery as cq

from usb_j1_stack_study import FACE_BACK, IO_BACK, IO_FRONT, board_pair, box, centered, panel_geometry
from usb_seed_route_study import (
    PORT_Y, PORT_Z, WITHDRAWAL, X, Y, Z, checked_clear, external_plug,
    route as old_route, seat_parts,
)


VARIANTS = (
    ("mono-layout.json", "6hp-mono", "t3k-mono"),
    ("layout.json", "8hp-compact", "st3k-stereo"),
)
RADIUS, OD = 6.0, 3.2
HEADER_Y, HEADER_Z = 21.5, 17.0
BOOT_LENGTH, BOOT_HALF_WIDTH, BOOT_HALF_HEIGHT = 14.0, 5.5, 3.2


def round_sweep(start, tangent, edge):
    section = cq.Wire.makeCircle(OD / 2, start, tangent)
    return cq.Solid.sweep(section, [], cq.Wire.assembleEdges([edge]), True, False)


def straight(start, end):
    return round_sweep(start, (end - start).normalized(), cq.Edge.makeLine(start, end))


def elbow(start, tangent, turn):
    def point(angle):
        return start + RADIUS * (tangent * math.sin(angle) + turn * (1 - math.cos(angle)))

    return round_sweep(start, tangent, cq.Edge.makeThreePointArc(
        start, point(math.pi / 4), point(math.pi / 2)
    ))


def harness_route(header_exit, seed_x, withdrawal):
    first_bend = header_exit - Y * (withdrawal / 2)
    vertical = first_bend + (Z - Y) * RADIUS
    second_bend = cq.Vector(header_exit.x, vertical.y, PORT_Z - RADIUS)
    cross_lane = second_bend + (Z - X) * RADIUS
    third_bend = cq.Vector(seed_x + RADIUS, cross_lane.y, PORT_Z)
    return_lane = third_bend + (Y - X) * RADIUS
    seed_exit = cq.Vector(seed_x, PORT_Y - BOOT_LENGTH - withdrawal, PORT_Z)

    x_run = cross_lane.x - third_bend.x
    y_run = seed_exit.y - return_lane.y
    if min(x_run, y_run) <= 0:
        raise ValueError("The harness needs straight space between bends and plug bodies")
    pieces = [
        elbow(first_bend, -Y, Z), straight(vertical, second_bend),
        elbow(second_bend, Z, -X), straight(cross_lane, third_bend),
        elbow(third_bend, -X, Y), straight(return_lane, seed_exit),
    ]
    if withdrawal:
        pieces.insert(0, straight(header_exit, first_bend))
    free_length = (1.5 * math.pi * RADIUS + withdrawal / 2 +
                   second_bend.z - vertical.z + x_run + y_run)
    return cq.Compound.makeCompound(pieces), free_length


def export_assembly(path, groups):
    assembly = cq.Assembly(name=path.stem)
    for color, solids in groups:
        for name, part in solids.items():
            assembly.add(part, name=name.replace(" ", "_"), color=cq.Color(*color))
    assembly.export(str(path))


def check_variant(filename, layout, name, seed_step, output):
    width, parts = panel_geometry(filename, layout)
    usb, display, selector = (parts[key] for key in ("usb", "display", "pot_preset"))
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, seed_pcb, stack, _, _, _ = seat_parts(width, usb, display, selector, seed_step)
    trial_opening = centered(x, y, 4.0, 9.55, -0.1, FACE_BACK + 0.1)
    stack["faceplate"] = stack["faceplate"].cut(trial_opening)
    stack["I/O PCB"] = board_pair(width, x, 121)[0]

    mouth = centered(x, y, 3.60, 9.35, -0.55, FACE_BACK)
    body = centered(x, y, 6.74, 9.35, FACE_BACK, IO_FRONT)
    stakes = centered(x, y, 7.34, 9.90, IO_BACK, 14.15)
    inlet = {"Amphenol front shell": mouth, "Amphenol body": body, "Amphenol stakes": stakes}
    for label, feature in inlet.items():
        checked_clear(feature, label, stack)
    return check_harness(width, usb, display, name, output, seed_x, seed_pcb, stack, inlet,
                         "amphenol", "Amphenol stakes")


@dataclass
class HarnessConnection:
    label: str
    installed: cq.Shape
    withdrawal: cq.Shape
    cable_exit: cq.Vector


def io_harness_connection(inlet_x):
    """The rear I/O-board landing used by the Amphenol and first GCT trials."""
    x = inlet_x - 0.60
    return HarnessConnection(
        "keyed I/O connector",
        centered(x, HEADER_Y + 4, 9.4, 8, IO_BACK, 17.4),
        centered(x, HEADER_Y + 2, 9.4, 12, IO_BACK, 17.4),
        cq.Vector(x, HEADER_Y, HEADER_Z),
    )


def check_harness(width, usb, display, name, output, seed_x, seed_pcb, stack, inlet,
                  inlet_name, rear_inlet_feature, *, connection=None):
    x, y = usb["x_mm"], usb["y_mm"]
    if connection is None:
        connection = io_harness_connection(x)
    checked_clear(connection.installed, connection.label, stack | inlet)

    boot_sweep = box(
        seed_x - BOOT_HALF_WIDTH, seed_x + BOOT_HALF_WIDTH,
        PORT_Y - BOOT_LENGTH - WITHDRAWAL, PORT_Y - 0.20,
        PORT_Z - BOOT_HALF_HEIGHT, PORT_Z + BOOT_HALF_HEIGHT,
    )
    blade_sweep = box(seed_x - 4.125, seed_x + 4.125, PORT_Y - 0.30 - WITHDRAWAL,
                      PORT_Y + 6.65, PORT_Z - 1.20, PORT_Z + 1.20)
    jaws = cq.Compound.makeCompound([
        box(a, b, PORT_Y - WITHDRAWAL - 5.5, PORT_Y - 1.5, PORT_Z + 1.0, PORT_Z + 25)
        for a, b in ((seed_x - 8, seed_x - BOOT_HALF_WIDTH),
                     (seed_x + BOOT_HALF_WIDTH, seed_x + 8))
    ])
    # The keyed cable housing disconnects after unplugging the Seed end.
    checked_clear(connection.withdrawal, f"{connection.label} withdrawal envelope", stack | inlet)
    obstacles = stack | inlet | {connection.label: connection.installed}
    checked_clear(boot_sweep, "Seed boot withdrawal", obstacles)
    checked_clear(jaws, "rear Seed jaw access", obstacles)
    blade_obstacles = {key: part for key, part in obstacles.items()
                       if key not in ("Seed3", "Seed receptacle")}
    checked_clear(blade_sweep, "Seed blade withdrawal", blade_obstacles | {"Seed PCB": seed_pcb})
    front_boot, front_blade = external_plug(width, x, y, display)

    minimum = {label: math.inf for label in ("processor PCB", "J1", "rail bands", rear_inlet_feature)}
    summary = {"inlet_xy": [x, y], "inlet_opening_xy_size": [4.0, 9.55], "poses": {}}
    _, reference_length = harness_route(connection.cable_exit, seed_x, 0)
    summary["free_cable_length_mm"] = reference_length
    for travel in (0, 2.5, 5, 7.5, WITHDRAWAL):
        cord, length = harness_route(connection.cable_exit, seed_x, travel)
        if not math.isclose(reference_length, length, abs_tol=1e-8):
            raise ValueError("Plug travel changes the free cable length")
        plug_y = PORT_Y - travel
        boot = box(seed_x - BOOT_HALF_WIDTH, seed_x + BOOT_HALF_WIDTH,
                   plug_y - BOOT_LENGTH, plug_y - 0.20,
                   PORT_Z - BOOT_HALF_HEIGHT, PORT_Z + BOOT_HALF_HEIGHT)
        blade = box(seed_x - 4.125, seed_x + 4.125, plug_y - 0.30,
                    plug_y + 6.65, PORT_Z - 1.20, PORT_Z + 1.20)
        checked_clear(cord, f"{name} harness at {travel:g} mm", obstacles | {
            "Seed boot": boot, "Seed blade": blade, "tool jaws": jaws,
        })
        extent = cord.BoundingBox()
        if extent.xmin < 0 or extent.xmax > width:
            raise ValueError("The harness extends past a panel side")
        for label, gap in minimum.items():
            minimum[label] = min(gap, cord.distance(obstacles[label]), boot.distance(obstacles[label]))
        depth = max(extent.zmax, boot.BoundingBox().zmax)
        old_depth = old_route(x, y, seed_x, travel)[0].BoundingBox().zmax
        summary["poses"][str(travel)] = {"depth_mm": depth, "adt_link_depth_mm": old_depth,
                                          "saving_mm": old_depth - depth}
        if travel in (0, WITHDRAWAL):
            label = "seated" if travel == 0 else "withdrawn"
            export_assembly(output / f"{name}-{inlet_name}-{label}.step", (
                ((0.40, 0.56, 0.50), stack),
                ((0.53, 0.55, 0.59), inlet),
                ((0.11, 0.64, 0.57), {connection.label: connection.installed, "cable": cord,
                                       "Seed plug boot": boot, "Seed plug blade": blade}),
            ))
    summary["minimum_clearance_mm"] = minimum
    export_assembly(output / f"{name}-{inlet_name}-travel.step", (
        ((0.91, 0.55, 0.19), {"Seed boot sweep": boot_sweep, "Seed blade sweep": blade_sweep,
                              "rear jaw reach": jaws, f"{connection.label} travel": connection.withdrawal,
                              "host boot sweep": front_boot, "host blade sweep": front_blade}),
    ))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed-step", required=True, type=Path, help="Daisy Seed3 Rev5 STEP")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seed_step = cq.importers.importStep(str(args.seed_step)).val()
    results = {name: check_variant(file, layout, name, seed_step, args.output)
               for file, layout, name in VARIANTS}
    (args.output / "measurements.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
