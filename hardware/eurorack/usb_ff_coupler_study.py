#!/usr/bin/env python3
"""Model the 75 mm dual-angle ribbon in the passive PROG coupler stack.

Requires CadQuery, NumPy and SciPy. Millimetres from the top-left of the
visible panel; +Z is depth. The stock lead's body, free length and bend
allowances are estimates for this fit study, pending part measurements.
"""

import argparse
import json
import math
from pathlib import Path

import cadquery as cq
import numpy as np
from scipy.interpolate import BSpline

from usb_amphenol_harness_study import VARIANTS, export_assembly
from usb_gct_carrier_study import CARRIER_SEAT_X, OPENING_HEIGHT, gct_pose
from usb_j1_stack_study import FACE_BACK, IO_BACK, IO_FRONT, board_pair, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, seat_parts


REAR_Y, REAR_Z = 12.25, 31.60
DEPTH_LIMIT = 39.80
FREE_LENGTH = 62.0
# Tolerance of the numerical screening model, not a cable manufacturing spec.
LENGTH_WINDOW = 0.10
RIBBON_WIDTH, RIBBON_THICKNESS = 5.70, 1.50
PLUG_HALF_WIDTH = 6.45
PLUG_EXIT, PLUG_BACK = 4.30, 3.20
SHOULDER, ELBOW_DEPTH = 2.10, 7.00
INSERTION, TRAVEL = 4.55, 5.00
CLASH_LIMIT = 1e-6
# Proposed card outside edge (Y, Z) from the KiCad fit study. Hole openings do
# not shrink this conservative cable/plug obstacle.
CARRIER_PROFILE = (
    (17.60, 2.51), (6.90, 2.51), (6.90, 23.80), (10.40, 23.80),
    (10.40, 24.95), (14.76, 24.95), (14.76, 36.95), (22.55, 36.95),
    (22.55, 24.95), (17.60, 24.95),
)


def stack_geometry(filename, layout, seed_model, gct_model):
    width, parts = panel_geometry(filename, layout)
    usb, display, selector = (parts[k] for k in ("usb", "display", "pot_preset"))
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, seed_board, stack, *_ = seat_parts(width, usb, display, selector, seed_model)
    stack["faceplate"] = stack["faceplate"].cut(
        centered(x, y, 4.00, OPENING_HEIGHT, -0.10, FACE_BACK + 0.10)
    )
    seat = x + CARRIER_SEAT_X
    passage = box(seat - 0.15, seat + 0.95, 6.75, 17.75, IO_FRONT - 0.10, IO_BACK + 0.10)
    stack["I/O PCB"] = board_pair(width, x, 121)[0].cut(passage)
    stack["SEL pins"] = centered(selector["x_mm"], selector["y_mm"], 13, 14, IO_BACK, 15.60)
    outline = cq.Wire.makePolygon([cq.Vector(seat, y, z) for y, z in CARRIER_PROFILE], close=True)
    front = gct_pose(gct_model, x, y)
    stack.update({
        "carrier PCB": cq.Solid.extrudeLinear(outline, [], cq.Vector(0.80, 0, 0)),
        "front GCT": front,
        "rear GCT": front.rotate((x, y, 0), (x + 1, y, 0), -90).translate((0, REAR_Y - y, REAR_Z)),
    })
    return width, x, seed_x, seed_board, stack


def plug(x, seed_x, side, travel=0.0, sweep=False):
    """Return the overmold and shell envelope, or their continuous axial sweep."""
    start = 0.0 if sweep else travel
    if side == "carrier":
        center = REAR_Y
        boot = box(x - PLUG_EXIT, x + PLUG_BACK, center - ELBOW_DEPTH - travel,
                   center - SHOULDER - start, REAR_Z - PLUG_HALF_WIDTH, REAR_Z + PLUG_HALF_WIDTH)
        shell = box(x - 1.20, x + 1.20, center - SHOULDER - travel,
                    center + INSERTION - start, REAR_Z - 4.125, REAR_Z + 4.125)
    else:
        boot = box(seed_x - PLUG_HALF_WIDTH, seed_x + PLUG_HALF_WIDTH, PORT_Y - ELBOW_DEPTH - travel,
                   PORT_Y - SHOULDER - start, PORT_Z - PLUG_EXIT, PORT_Z + PLUG_BACK)
        shell = box(seed_x - 4.125, seed_x + 4.125, PORT_Y - SHOULDER - travel,
                    PORT_Y + INSERTION - start, PORT_Z - 1.20, PORT_Z + 1.20)
    return boot, shell


def ribbon_sections(control, rolls, stations=241):
    """Return a rectangular ribbon with rotation-minimizing framing and endpoint roll."""
    knots = np.r_[[0] * 3, np.linspace(0, 1, len(control) - 2), [1] * 3]
    path = BSpline(knots, control, 3)
    u = np.linspace(0, 1, stations)
    points, velocity, acceleration = (path(u, nu=i) for i in range(3))
    speed = np.linalg.norm(velocity, axis=1)
    tangent = velocity / speed[:, None]
    curvature = (acceleration - tangent * np.sum(acceleration * tangent, axis=1)[:, None]) / speed[:, None] ** 2

    wide = np.empty_like(tangent)
    wide[0] = [0, 0, 1]
    for index in range(1, len(tangent)):
        direction = tangent[index]
        projected = wide[index - 1] - direction * np.dot(wide[index - 1], direction)
        wide[index] = projected / np.linalg.norm(projected)
    seed_width_axis = np.array([1, 0, 0])
    end_angle = math.atan2(np.dot(np.cross(wide[-1], seed_width_axis), tangent[-1]),
                           np.dot(wide[-1], seed_width_axis))
    distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))]
    fraction = distance / distance[-1]
    phase = end_angle * fraction + sum(c * np.sin(i * math.pi * fraction) for i, c in enumerate(rolls, 1))
    wide = wide * np.cos(phase)[:, None] + np.cross(tangent, wide) * np.sin(phase)[:, None]
    thickness = np.cross(tangent, wide) * RIBBON_THICKNESS / 2
    width = wide * RIBBON_WIDTH / 2
    corners = np.stack((points - width - thickness, points + width - thickness,
                        points + width + thickness, points - width + thickness), axis=1)
    stats = {
        "length_mm": float(np.trapezoid(speed, u)),
        "bend_radius_mm": float(1 / np.max(np.linalg.norm(curvature, axis=1))),
        "edgewise_radius_mm": float(1 / np.max(np.abs(np.sum(curvature * wide, axis=1)))),
        "width_end_roll_deg": math.degrees(end_angle),
        "maximum_roll_rate_deg_per_mm": float(np.max(np.abs(np.gradient(np.degrees(phase), distance)))),
        "extents_mm": [corners.min((0, 1)).tolist(), corners.max((0, 1)).tolist()],
    }
    return points, corners, stats


def ribbon_solids(sections):
    wires = [cq.Wire.makePolygon([cq.Vector(*point) for point in section], close=True) for section in sections]
    return [cq.Solid.makeLoft(wires[i:i + 13], ruled=True) for i in range(0, len(wires) - 1, 12)]


def bounds(shape):
    b = shape.BoundingBox()
    return (b.xmin, b.ymin, b.zmin), (b.xmax, b.ymax, b.zmax)


def box_distance(a, b):
    low, high = a
    other_low, other_high = b
    return math.sqrt(sum(max(0, l - oh, ol - h) ** 2 for l, h, ol, oh in zip(low, high, other_low, other_high)))


def clearance(shape, obstacles):
    result = {}
    extent = bounds(shape)
    for name, body in obstacles.items():
        lower_bound = box_distance(extent, bounds(body))
        if lower_bound > 1.0:
            result[name] = {"lower_bound_mm": lower_bound, "clash_mm3": 0.0}
        else:
            result[name] = {"distance_mm": shape.distance(body), "clash_mm3": shape.intersect(body).Volume()}
    return result


def self_intersections(sections):
    collisions = []
    extents = [bounds(piece) for piece in sections]
    # Adjacent chunks intentionally share the boundary cross-section.
    for i, first in enumerate(sections):
        for j in range(i + 2, len(sections)):
            if box_distance(extents[i], extents[j]) < CLASH_LIMIT:
                volume = first.intersect(sections[j]).Volume()
                if volume > CLASH_LIMIT:
                    collisions.append([i, j, volume])
    return collisions


def fits_panel(extents, width):
    low, high = extents
    return bool(low[0] >= 0 and high[0] <= width and high[2] <= DEPTH_LIMIT)


def service_sweeps(width, x, seed_x, seed_board, stack):
    sweeps = {}
    for side, own_socket, other in (("carrier", "rear GCT", "seed"), ("seed", "Seed3", "carrier")):
        boot, shell = plug(x, seed_x, side, TRAVEL, sweep=True)
        other_boot, other_shell = plug(x, seed_x, other)
        surroundings = stack | {"opposite elbow": other_boot, "opposite shell": other_shell}
        remaining = {name: body for name, body in surroundings.items() if name != own_socket}
        if side == "seed":
            remaining["Seed board"] = seed_board
        sweeps[side] = {
            "boot": clearance(boot, surroundings),
            # The shell is intentionally inside its own socket in seated poses.
            "shell": clearance(shell, remaining),
            "boot_depth_mm": boot.BoundingBox().zmax,
            "extents_mm": {"boot": bounds(boot), "shell": bounds(shell)},
            "within_panel_width_and_depth": all(fits_panel(bounds(part), width) for part in (boot, shell)),
            "unmated_axial_gap_mm": TRAVEL - INSERTION,
        }
    return sweeps


def poses(routes, travel_step):
    seated = np.asarray(routes["seated"]["control"]), np.asarray(routes["seated"]["roll"])
    yield "seated", 0.0, *seated
    steps = math.ceil(TRAVEL / travel_step)
    for side in ("carrier", "seed"):
        for distance in np.linspace(0, TRAVEL, steps + 1)[1:]:
            earlier = math.ceil(distance) - 1
            first = routes[f"{side}-{earlier}"] if earlier else routes["seated"]
            second = routes[f"{side}-{earlier + 1}"]
            f = distance - earlier
            vectors = tuple((1 - f) * np.asarray(first[key]) + f * np.asarray(second[key])
                            for key in ("control", "roll"))
            yield side, distance, *vectors


def dense_geometry(routes, width):
    """Screen bending and the envelope at finer spacing than the CAD clash checks."""
    travel_step, cross_sections = 0.025, 961
    samples = [ribbon_sections(control, roll, cross_sections)[2]
               for _, _, control, roll in poses(routes, travel_step)]
    dimensions = {}
    for key in ("length_mm", "bend_radius_mm", "edgewise_radius_mm", "width_end_roll_deg",
                "maximum_roll_rate_deg_per_mm"):
        values = [sample[key] for sample in samples]
        dimensions[key] = [min(values), max(values)]
    extents = [sample["extents_mm"] for sample in samples]
    limits = (np.min([b[0] for b in extents], axis=0).tolist(),
              np.max([b[1] for b in extents], axis=0).tolist())
    minimum, maximum = dimensions["length_mm"]
    return {
        "withdrawal_step_mm": travel_step,
        "cross_sections_per_pose": cross_sections,
        "min_max": dimensions,
        "extents_mm": limits,
        "length_window_mm": [FREE_LENGTH - LENGTH_WINDOW, FREE_LENGTH + LENGTH_WINDOW],
        "within_length_window": FREE_LENGTH - LENGTH_WINDOW <= minimum <= maximum <= FREE_LENGTH + LENGTH_WINDOW,
        "within_panel_width_and_depth": fits_panel(limits, width),
    }


def check_variant(filename, layout, name, routes, seed_model, gct_model, output, travel_step, save_step):
    width, usb_x, seed_x, seed_board, stack = stack_geometry(filename, layout, seed_model, gct_model)
    sweeps = service_sweeps(width, usb_x, seed_x, seed_board, stack)
    dense = dense_geometry(routes, width)
    report = {"rigid_sweeps": sweeps, "dense_ribbon_geometry": dense, "ribbon": {}}
    preview = {}
    for moving_side, travel, control, roll in poses(routes, travel_step):
        points, corners, stats = ribbon_sections(control, roll)
        cable_pieces = ribbon_solids(corners)
        cable = cq.Compound.makeCompound(cable_pieces)
        plugs = {side: plug(usb_x, seed_x, side, travel if side == moving_side else 0.0)
                 for side in ("carrier", "seed")}
        obstacles = stack | {f"{side} {part}": shape for side, pieces in plugs.items()
                             for part, shape in zip(("elbow", "shell"), pieces)}
        stats["clearance"] = clearance(cable, obstacles)
        stats["self_clashes_mm3"] = self_intersections(cable_pieces)
        stats["within_panel_width_and_depth"] = fits_panel(stats["extents_mm"], width)
        key = f"{moving_side}-{travel:g}" if travel else "seated"
        report["ribbon"][key] = stats
        print(f"{name} {key}: R={stats['bend_radius_mm']:.3f} mm, "
              f"PCB gap={stats['clearance']['processor PCB']['distance_mm']:.3f} mm", flush=True)
        if not travel or math.isclose(travel, TRAVEL):
            preview[key] = points
            if save_step:
                export_assembly(output / f"{name}-ff-{key}.step", (
                    ((0.36, 0.43, 0.48), stack),
                    ((0.90, 0.59, 0.16), {"USB ribbon": cable}),
                    ((0.16, 0.21, 0.27), {f"{k} {part}": v[i] for k, v in plugs.items()
                                          for i, part in enumerate(("elbow", "shell"))}),
                ))
    failures = [f"{side} {part} / {obstacle}" for side, results in sweeps.items() for part in ("boot", "shell")
                for obstacle, result in results[part].items() if result["clash_mm3"] > CLASH_LIMIT]
    failures.extend(f"{side} rigid sweep extent" for side, results in sweeps.items()
                    if not results["within_panel_width_and_depth"])
    if not dense["within_length_window"] or not dense["within_panel_width_and_depth"]:
        failures.append("dense ribbon length or extent")
    failures.extend(f"{key} ribbon / {obstacle}" for key, stats in report["ribbon"].items()
                    for obstacle, result in stats["clearance"].items() if result["clash_mm3"] > CLASH_LIMIT)
    failures.extend(key for key, stats in report["ribbon"].items()
                    if stats["self_clashes_mm3"] or not stats["within_panel_width_and_depth"])
    report["collisions_or_limit_failures"] = failures
    return report, (width, preview)


def parse_args():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed-step", type=Path, default=root / "hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step")
    parser.add_argument("--gct-step", type=Path, required=True, help="KiCad USB_C_Receptacle_GCT_USB4085.step")
    parser.add_argument("--variant", choices=("mono", "stereo"))
    parser.add_argument("--travel-step", type=float, default=0.5, help="withdrawal sampling, in mm (default 0.5)")
    parser.add_argument("--step", action="store_true", help="also write STEP files at seated and withdrawn poses")
    args = parser.parse_args()
    if not 0 < args.travel_step <= 1:
        parser.error("--travel-step must be between 0 and 1 mm")
    return args


def write_preview(path, previews):
    """Draw seated and fully disengaged centerlines at the same scale."""
    colors = {"seated": "#166879", "carrier-5": "#b45309", "seed-5": "#704ab0"}
    labels = {"seated": "Seated", "carrier-5": "Carrier plug withdrawn 5 mm", "seed-5": "Seed plug withdrawn 5 mm"}
    figure = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="894" height="594" viewBox="0 0 894 594" role="img">',
        '<title>Stock 75 mm flat USB-C cable in the T3K and ST3K passive coupler</title>',
        '<desc>Front-plane and depth projections of the seated cable and each separately withdrawn plug.</desc>',
        '<defs><marker id="withdraw" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto">'
        '<path d="M0 0L6 3L0 6" fill="none" stroke="context-stroke" stroke-width="1.2"/></marker></defs>',
        '<rect width="894" height="594" fill="#f6f8fa"/>',
        '<g font-family="system-ui, sans-serif" fill="#223141">',
        '<text x="30" y="38" font-size="24" font-weight="650">PROG • one-board passive USB-C route</text>',
        '<text x="30" y="62" font-size="13">Adafruit stock 75 mm dual-angle lead • nominal 62 mm flex • model centerlines</text>',
    ]
    for legend_x, (key, color) in zip((31, 187, 493), colors.items()):
        figure.extend((f'<path d="M{legend_x} 92h24" stroke="{color}" stroke-width="3"/>',
                       f'<text x="{legend_x + 33}" y="96" font-size="13">{labels[key]}</text>'))
    for column, name in enumerate(("t3k-mono", "st3k-stereo")):
        if name not in previews:
            continue
        title = "T3K · 6 HP Mono" if name.endswith("mono") else "ST3K · 8 HP Stereo"
        width, paths = previews[name]
        left = 30 + column * 438
        factor, top, side = 5.8, 169, 428
        figure.extend((
            f'<rect x="{left}" y="116" width="395" height="415" rx="7" fill="white" stroke="#d4dde4"/>',
            f'<text x="{left + 20}" y="145" font-size="19" font-weight="650">{title}</text>',
            f'<text x="{left + 304}" y="145" font-size="12" fill="#526476">X/Y projection</text>',
            f'<rect x="{left + 20}" y="{top}" width="{width * factor:.1f}" height="244" fill="#f6f9fb" stroke="#d5dfe7"/>',
            f'<text x="{left + 22}" y="{top + 16}" font-size="10" fill="#526476">Top rail edge</text>',
            f'<text x="{left + 303}" y="{side - 12}" font-size="12" fill="#526476">Y/Z projection</text>',
        ))
        for z, label in ((24.8, "PCB 24.8"), (DEPTH_LIMIT, "Limit 39.8")):
            row = side + (z - 24.8) * factor
            figure.extend((f'<path d="M{left + 20} {row:.1f}h244" stroke="#a7b5c0" stroke-dasharray="3 3"/>',
                           f'<text x="{left + 273}" y="{row + 4:.1f}" font-size="11" fill="#526476">{label} mm</text>'))
        for i, (first, second, base, offset) in enumerate(((0, 1, top, 0), (1, 2, side, 24.8))):
            for key, color in colors.items():
                points = paths[key]
                coords = " ".join(f"{left + 20 + x * factor:.2f},{base + (y - offset) * factor:.2f}"
                                  for x, y in points[:, [first, second]])
                dash = ' stroke-dasharray="5 4"' if key != "seated" else ""
                figure.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="2" fill="none"{dash}/>')
            for key, terminal in (("carrier-5", 0), ("seed-5", -1)):
                (x, y), (end_x, end_y) = paths["seated"][terminal, [first, second]], paths[key][terminal, [first, second]]
                figure.append(f'<path d="M{left + 20 + x * factor:.2f} {base + (y - offset) * factor:.2f}'
                              f'L{left + 20 + end_x * factor:.2f} {base + (end_y - offset) * factor:.2f}" '
                              f'stroke="{colors[key]}" stroke-width="1.8" marker-end="url(#withdraw)"/>')
            if i == 0:
                figure.append(f'<text x="{left + 282}" y="{top + 53}" font-size="12">Carrier (upper)</text>')
                figure.append(f'<text x="{left + 282}" y="{top + 227}" font-size="12">Seed3 (lower)</text>')
    figure.append('<text x="30" y="557" font-size="13" fill="#526476">Seed elbow peaks at 39.781 mm from the face. Values describe nominal geometry.</text>')
    figure.append('<text x="30" y="578" font-size="13" fill="#526476">Arrows show separate plug withdrawal directions. Grip access and flex durability require a physical trial.</text></g></svg>')
    path.write_text("\n".join(figure) + "\n")


def main():
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    routes = json.loads(Path(__file__).with_name("usb_ff_coupler_routes.json").read_text())
    seed = cq.importers.importStep(str(args.seed_step)).val()
    gct = cq.importers.importStep(str(args.gct_step)).val()
    reports, previews = {}, {}
    for filename, layout, name in VARIANTS:
        variant = name.rsplit("-", 1)[-1]
        if args.variant is None or variant == args.variant:
            reports[name], previews[name] = check_variant(filename, layout, name, routes[variant], seed, gct,
                                                         args.output, args.travel_step, args.step)
    (args.output / "usb-ff-coupler-report.json").write_text(json.dumps(reports, indent=2) + "\n")
    write_preview(args.output / "usb-ff-coupler-route.svg", previews)
    return int(any(report["collisions_or_limit_failures"] for report in reports.values()))


if __name__ == "__main__":
    raise SystemExit(main())
