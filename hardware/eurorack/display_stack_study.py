#!/usr/bin/env python3
"""Screen two actual two-digit display packages in the current panel stack."""

import argparse
import json
import math
from pathlib import Path

import cadquery as cq

from usb_amphenol_harness_study import (
    BOOT_HALF_HEIGHT, BOOT_HALF_WIDTH, BOOT_LENGTH, VARIANTS, export_assembly, harness_route,
)
from usb_gct_carrier_study import (
    OPENING_HEIGHT, gct_pose, joint_envelopes, tail_solder_space,
)
from usb_gct_direct_harness_study import (
    POCKET_X, SIDE_NOTCH_Y, daughterboard_and_io_pockets, df13_connection,
)
from usb_j1_stack_study import (
    CLEARANCE_EPS, FACE_BACK, IO_BACK, IO_FRONT, board_pair, box, centered, panel_geometry,
)
from usb_seed_route_study import PORT_Y, PORT_Z, WITHDRAWAL, seat_parts


DISPLAY_FACE = 1.75
WINDOW_HEIGHT = 6.50
KINGBRIGHT_LAND_SPAN = 12.80
BOARD_EDGE_MARGIN = 0.50
HOUKEM_BODY_HEIGHT = 7.0
HOUKEM_BODY_DEPTH = 6.50
HOUKEM_DIGIT_HEIGHT = 6.0
TAIL_PROJECTION = 0.50


def kingbright(x, y):
    # Manufacturer drawing p.1. The visible reflector and rear castellation
    # substrate have different plan dimensions. Use full recommended lands.
    board_z = DISPLAY_FACE + 3.10
    features = {
        "14.1 x 8 reflector": centered(x, y, 14.1, 8, DISPLAY_FACE, board_z - 0.80),
        "14.1 x 10 terminal substrate": centered(x, y, 14.1, 10, board_z - 0.80, board_z),
        "provisional carrier PCB": centered(
            x, y, 18.80, KINGBRIGHT_LAND_SPAN + 2 * BOARD_EDGE_MARGIN, board_z, board_z + 0.80
        ),
        "recommended solder lands": cq.Compound.makeCompound([
            centered(x + col * 1.44, y + row, 0.90, 2.80, board_z - 0.025, board_z)
            for row in (-5.00, 5.00) for col in (-4.5, -3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5, 4.5)
        ]),
    }
    return features, 5.08


def houkem_lead_positions(x, y):
    return [
        (x + col * 2.54, y + row * 1.27)
        for row in (-1, 1) for col in range(-2, 3)
        if (row, col) != (1, 2)
    ]


def houkem_body(x, y, recess):
    return centered(x, y, 12.0, HOUKEM_BODY_HEIGHT, recess, recess + HOUKEM_BODY_DEPTH)


def houkem(x, y, recess=DISPLAY_FACE):
    # Drawing specifies pitch and diameter, but no free lead length.
    board_z, thickness = recess + HOUKEM_BODY_DEPTH, 0.80
    rear = board_z + thickness
    positions = houkem_lead_positions(x, y)
    through_holes = [
        cq.Solid.makeCylinder(0.35, thickness + 0.2, cq.Vector(px, py, board_z - 0.10))
        for px, py in positions
    ]
    return {
        "12 x 7 through-hole display": houkem_body(x, y, recess),
        "provisional 18.8 x 9 carrier": centered(x, y, 18.8, 9, board_z, rear).cut(*through_holes),
        "through-hole leads and solder envelopes": cq.Compound.makeCompound([
            shape for px, py in positions
            for shape in (
                cq.Solid.makeCylinder(0.225, thickness + TAIL_PROJECTION, cq.Vector(px, py, board_z)),
                cq.Solid.makeCylinder(0.65, TAIL_PROJECTION, cq.Vector(px, py, rear)),
            )
        ]),
        "rear mechanical guide budgets": cq.Compound.makeCompound([
            centered(x + offset, y, 1.40, 3.20, rear, IO_FRONT) for offset in (-8.05, 8.05)
        ]),
        "optional display lead landing on I/O": box(x - 9.4, x - 3.45, y + 5.50, y + 11.9,
                                                   IO_FRONT - 3.0, IO_FRONT),
        "display wire exit budget": box(x - 7.65, x - 3.95, y + 3.7, y + 5.50, rear, rear + 0.70),
    }, HOUKEM_DIGIT_HEIGHT


def stack_for_display(width, parts, seed_step, gct_step):
    usb, display, selector = (parts[k] for k in ("usb", "display", "pot_preset"))
    ux, uy = usb["x_mm"], usb["y_mm"]
    seed_x, _, stack, _, _, _ = seat_parts(width, usb, display, selector, seed_step)
    stack.pop("display carrier")
    opening = centered(ux, uy, 4.0, OPENING_HEIGHT, -0.1, FACE_BACK + 0.1)
    stack["faceplate"] = stack["faceplate"].cut(opening)
    card, slots, pocket = daughterboard_and_io_pockets(ux, uy)
    notch = box(ux + POCKET_X[1] - 0.15, width, *SIDE_NOTCH_Y, IO_FRONT - 0.10, IO_BACK + 0.10)
    stack["I/O PCB"] = board_pair(width, ux, 121)[0].cut(*slots, pocket, notch)
    harness, pin_tails, _, _ = df13_connection(ux)
    usb_inlet = cq.Compound.makeCompound([
        gct_pose(gct_step, ux, uy), card, joint_envelopes(ux)[1],
        tail_solder_space(ux, uy), harness.installed, pin_tails,
    ])
    stack["front USB and carrier"] = usb_inlet
    return stack, harness, seed_x


def usb_sweeps(harness, seed_x):
    sweeps = {"carrier DF13 plug withdrawal": harness.withdrawal}
    for travel in (0, 2.5, 5, 7.5, WITHDRAWAL):
        wire, _ = harness_route(harness.cable_exit, seed_x, travel)
        port_y = PORT_Y - travel
        boot = box(seed_x - BOOT_HALF_WIDTH, seed_x + BOOT_HALF_WIDTH,
                   port_y - BOOT_LENGTH, port_y - 0.20,
                   PORT_Z - BOOT_HALF_HEIGHT, PORT_Z + BOOT_HALF_HEIGHT)
        sweeps[f"USB harness at {travel:g} mm"] = cq.Compound.makeCompound([wire, boot])
    return sweeps


def check_variant(filename, layout, name, seed, gct, output):
    width, parts = panel_geometry(filename, layout)
    x, y = (parts["display"][key] for key in ("x_mm", "y_mm"))
    stack, harness, seed_x = stack_for_display(width, parts, seed, gct)
    sweeps = usb_sweeps(harness, seed_x)
    results = {}
    for label, make_parts in (("kingbright", kingbright), ("houkem-2521", houkem)):
        display, glyph_height = make_parts(x, y)
        collisions = intersections(display, stack | sweeps)
        clearances = {
            key: min(part.distance(stack[key]) for part in display.values())
            for key in ("J1", "rail bands", "SELECT body", "front USB and carrier")
        }
        rear = max(part.BoundingBox().zmax for part in display.values())
        ray_limit = vertical_half_angle(WINDOW_HEIGHT, DISPLAY_FACE, glyph_height)
        result = {"opening_center_mm": [x, y], "collisions_mm3": collisions,
                  "clearances_mm": clearances, "deepest_budget_mm": rear,
                  "nominal_vertical_full_glyph_half_angle_deg": ray_limit}
        if label == "kingbright":
            outer = y - (KINGBRIGHT_LAND_SPAN / 2 + BOARD_EDGE_MARGIN)
            result["carrier_rail_intrusion_mm"] = stack["rail bands"].Solids()[0].BoundingBox().ymax - outer
            result["top_lands_rail_intrusion_mm"] = result["carrier_rail_intrusion_mm"] - BOARD_EDGE_MARGIN
            if set(collisions) != {"provisional carrier PCB → rail bands", "recommended solder lands → rail bands"}:
                raise ValueError(f"Unexpected Kingbright package screen for {name}: {collisions}")
        elif collisions:
            raise ValueError(f"The Houkem mockup collides on {name}: {collisions}")
        results[label] = result
        export_assembly(output / f"{name}-{label}-display.step", (
            ((0.40, 0.55, 0.55), stack),
            ((0.18, 0.61, 0.64), {"package": next(iter(display.values()))}),
            ((0.97, 0.61, 0.29), dict(list(display.items())[1:])),
        ))
    return results



def intersections(parts, obstacles):
    return {
        f"{part_name} → {obstacle_name}": overlap
        for part_name, part in parts.items()
        for obstacle_name, obstacle in obstacles.items()
        if (overlap := part.intersect(obstacle).Volume()) > CLEARANCE_EPS
    }


def vertical_half_angle(height, recess, glyph_height, edge_budget=0.0):
    return math.degrees(math.atan(((height - glyph_height) / 2 - edge_budget) / recess))


def evaluate_viewing_options(filename, layout, name, seed, gct, output):
    width, parts = panel_geometry(filename, layout)
    x, y = (parts["display"][key] for key in ("x_mm", "y_mm"))
    stack, harness, seed_x = stack_for_display(width, parts, seed, gct)
    sweeps = usb_sweeps(harness, seed_x)
    results = {}
    configurations = (
        ("baseline", 6.50, 1.75),
        ("shallow-stock-window", 6.50, 0.75),
        ("tall-window", 8.50, 1.75),
        ("tall-and-shallow", 8.50, 0.75),
        ("maximum-window-trial", 9.00, 1.75),
    )
    for option, height, recess in configurations:
        window_cut = centered(x, y, 16.0, height, -0.1, FACE_BACK + 0.1)
        trial_stack = stack | {"faceplate": stack["faceplate"].cut(window_cut)}
        display, glyph_height = houkem(x, y, recess)
        collisions = intersections(display, trial_stack | sweeps)
        expected = {"12 x 7 through-hole display → faceplate"} if option == "shallow-stock-window" else set()
        if set(collisions) != expected:
            raise ValueError(f"Unexpected trial collisions on {name} {option}: {collisions}")

        results[option] = {
            "window_height_mm": height,
            "display_recess_mm": recess,
            "collisions_mm3": collisions,
            "clearances_mm": {
                key: min(part.distance(trial_stack[key]) for part in display.values())
                for key in ("J1", "rail bands", "SELECT body", "front USB and carrier")
            },
            "nominal_vertical_half_angle_deg": vertical_half_angle(height, recess, glyph_height),
            "illustrative_vertical_half_angle_deg": vertical_half_angle(
                height, recess + 0.25, glyph_height, edge_budget=0.25
            ),
            "body_clearance_per_window_edge_mm": (height - HOUKEM_BODY_HEIGHT) / 2,
        }
        if option in ("tall-window", "tall-and-shallow"):
            export_assembly(output / f"{name}-{option}-display.step", (
                ((0.40, 0.55, 0.55), trial_stack),
                ((0.18, 0.61, 0.64), {"package": next(iter(display.values()))}),
                ((0.97, 0.61, 0.29), dict(list(display.items())[1:])),
            ))

    direct = {}
    for recess in (1.75, 0.75):
        body_back = recess + HOUKEM_BODY_DEPTH
        # Treat J1 as its full provisional rear keepout, including where solder
        # would project after nine direct I/O mounting holes are drilled.
        tails = {
            f"display pin {i}": cq.Solid.makeCylinder(
                0.225, TAIL_PROJECTION, cq.Vector(px, py, IO_BACK)
            )
            for i, (px, py) in enumerate(houkem_lead_positions(x, y), start=1)
        }
        conflicts = intersections(tails, {"J1": stack["J1"]})
        if not conflicts:
            raise ValueError(f"Expected a direct-mount J1 conflict on {name}")
        direct[f"{recess:.2f} mm setback"] = {
            "body_to_IO_front_gap_mm": IO_FRONT - body_back,
            "lead_required_from_body_mm": IO_BACK + TAIL_PROJECTION - body_back,
            "pins_inside_J1_keepout": len(conflicts),
        }
    results["direct_to_io"] = direct
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed-step", required=True, type=Path, help="official Daisy Seed3 Rev5 STEP")
    parser.add_argument("--gct-step", required=True, type=Path, help="KiCad USB4085 receptacle STEP")
    parser.add_argument("--viewing-trial", action="store_true", help="compare Houkem window and recess options")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seed = cq.importers.importStep(str(args.seed_step)).val()
    gct = cq.importers.importStep(str(args.gct_step)).val()
    evaluate = evaluate_viewing_options if args.viewing_trial else check_variant
    results = {name: evaluate(file, layout, name, seed, gct, args.output)
               for file, layout, name in VARIANTS}
    (args.output / "measurements.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
