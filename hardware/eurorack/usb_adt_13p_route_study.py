#!/usr/bin/env python3
"""Check the ADT-Link UT2D–UT4D clip, sleeve and 50 mm cable in the T3K stack.

Coordinates are millimetres from the top-left of the front panel; +Z is depth.
Run with the vendor UT2D–UT4D STEP and the repository's Daisy Seed3 model.
The manufacturer file supplies the terminal and heat-shrink geometry. Visible
ribbon length is configured independently, per the manufacturer's order guide.
"""

import argparse
import json
import math
from pathlib import Path

import cadquery as cq
import numpy as np
from scipy.interpolate import BSpline

from usb_adt_13p_clip_study import (
    BACK_SEAT, DEPTH_LIMIT, PROG_OPENING, VARIANTS, export_assembly, io_mounted_clip,
)
from usb_j1_stack_study import FACE_BACK, IO_BACK, box, centered, panel_geometry
from usb_seed_route_study import PORT_Y, PORT_Z, seat_parts


TRAVEL, INSERTION = 5.0, 4.55
RIBBON_WIDTH, RIBBON_THICKNESS = 8.62, 1.40
RIBBON_X, RIBBON_Z = 0.067482, 0.548955
FEMALE_OUTLET_Y, MALE_OUTLET_Y = 12.305007, -12.609803
BOARD_WINDOW_X, BOARD_WINDOW_Y = 5.20, (27.60, 40.10)
WINDOW_CORNER_RADIUS = 0.80
RETURN_Z, BEND_Z, BEND_RADIUS = 26.0, 19.25, 2.40
WIDTH_AT_FRONT, WIDTH_AT_SEED = np.array([0, 1, 0]), np.array([1, 0, 0])
CLASH_TOLERANCE = 1e-6
LENGTH_SCREEN_TOLERANCE = 0.10


def manufacturer_ends(cable, front_x, front_y, seed_x):
    """Separate straight stock CAD into terminal assemblies and exposed-span anchors."""
    solids = cable.Solids()
    female_shell = max((s.BoundingBox() for s in solids if s.BoundingBox().ymax > 35), key=lambda b: b.xlen)
    male_shell = max((s.BoundingBox() for s in solids if s.BoundingBox().zmax > 8), key=lambda b: b.xlen)
    # The translucent male heat shrink is an OPEN shell in the STEP. The
    # visible flex cannot be anchored at the shorter internal ribbon solid.
    male_sleeve = max((s for s in cable.Shells() if -13 < s.BoundingBox().ymax < -12),
                      key=lambda s: s.BoundingBox().ylen)
    male_shrink_edge = male_sleeve.BoundingBox().ymax
    front_offset = (front_x + (female_shell.zmin + female_shell.zmax) / 2,
                    front_y - (female_shell.xmin + female_shell.xmax) / 2,
                    female_shell.ymax)
    seed_offset = (seed_x - (male_shell.xmin + male_shell.xmax) / 2,
                   PORT_Y - male_shell.zmax + INSERTION,
                   PORT_Z + (male_shell.ymin + male_shell.ymax) / 2)
    origin = (0, 0, 0)
    female = cable.intersect(box(-20, 20, FEMALE_OUTLET_Y, 36, -20, 20))
    female = female.rotate(origin, (1, 0, 0), -90).rotate(origin, (0, 0, 1), 90).translate(front_offset)
    male = cable.intersect(box(-20, 20, -35, male_shrink_edge, -20, 20))
    male = male.rotate(origin, (1, 0, 0), -90).translate(seed_offset)
    male_sleeve = male_sleeve.rotate(origin, (1, 0, 0), -90).translate(seed_offset)
    front_anchor = np.add(front_offset, [-RIBBON_Z, RIBBON_X, -FEMALE_OUTLET_Y])
    seed_anchor = np.add(seed_offset, [RIBBON_X, RIBBON_Z, -male_shrink_edge])
    return female, male, male_sleeve, front_anchor, seed_anchor


def setup_stack(filename, layout, seed, vendor_cable):
    width, parts = panel_geometry(filename, layout)
    usb, display, selector = (parts[key] for key in ("usb", "display", "pot_preset"))
    x, y = usb["x_mm"], usb["y_mm"]
    seed_x, _, stock, *_ = seat_parts(width, usb, display, selector, seed)
    female, male, sleeve, front, inlet = manufacturer_ends(vendor_cable, x, y, seed_x)
    stock["faceplate"] = stock["faceplate"].cut(centered(x, y, *PROG_OPENING, -.10, FACE_BACK + .10))
    base, keeper, screw_heads, drilled_io, _, throat, *_ = io_mounted_clip(x, y, stock["I/O PCB"])
    stock["I/O PCB"] = drilled_io
    stock["SEL pins"] = centered(selector["x_mm"], selector["y_mm"], 13, 14, IO_BACK, 15.60)
    # No product control terminal lands have been routed yet. Reserve conservative
    # solder-side blocks at the panel control centres where the cable can pass.
    for name in ("pot_drive", "pot_bass", "pot_noise_gate", "pot_level", "cv_preset"):
        part = parts.get(name)
        if part and 20 <= part["y_mm"] <= 52:
            stock[f"{name} terminal budget"] = centered(part["x_mm"], part["y_mm"], 10, 10, IO_BACK, 16.0)
    cut = box(seed_x - BOARD_WINDOW_X, seed_x + BOARD_WINDOW_X, *BOARD_WINDOW_Y, 23.0, 25.0)
    cut = cq.Workplane(obj=cut).edges("|Z").fillet(WINDOW_CORNER_RADIUS).val()
    relieved = stock | {"processor PCB": stock["processor PCB"].cut(cut),
                       "clip base": base, "clip keeper": keeper, "clip screws": screw_heads}
    return width, stock, relieved, seed_x, female, male, sleeve, front, inlet, bounds(throat)


def ribbon_points(control, rolls, bend, end, stations=241, hold_throat_roll=True):
    """Sample the three-dimensional span, followed by the easy-axis return through the board window."""
    knots = np.r_[[0] * 3, np.linspace(0, 1, len(control) - 2), [1] * 3]
    path = BSpline(knots, control, 3)
    u = np.linspace(0, 1, stations)
    p, velocity, acceleration = (path(u, nu=i) for i in range(3))
    speed = np.linalg.norm(velocity, axis=1)
    tangent = velocity / speed[:, None]
    curvature = np.cross(velocity, acceleration) / speed[:, None] ** 3
    wide = np.zeros_like(tangent)
    wide[0] = WIDTH_AT_FRONT
    for i in range(1, len(tangent)):
        projected = wide[i - 1] - tangent[i] * np.dot(wide[i - 1], tangent[i])
        wide[i] = projected / np.linalg.norm(projected)
    angle = math.atan2(np.dot(np.cross(wide[-1], WIDTH_AT_SEED), tangent[-1]), np.dot(wide[-1], WIDTH_AT_SEED))
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    fraction = arc / arc[-1]
    roll = angle * fraction + sum(first * np.sin(i * math.pi * fraction) for i, first in enumerate(rolls, 1))
    if hold_throat_roll:
        # The clip retains the ribbon's cross-section through its rear fork.
        # Ease into the free-span roll after the throat, without a step in twist rate.
        progress = np.clip((arc - 1.6) / 4.0, 0, 1)
        roll *= progress ** 2 * (3 - 2 * progress)
    wide = wide * np.cos(roll)[:, None] + np.cross(tangent, wide) * np.sin(roll)[:, None]
    main_radius = float(1 / np.linalg.norm(curvature, axis=1).max())
    bend_direction = np.cross(curvature, tangent)
    edgewise_radius = float(1 / np.max(np.abs(np.sum(bend_direction * wide, axis=1))))
    z_vertical = np.linspace(bend[2], BEND_Z, 19)[1:]
    arc_angles = np.linspace(0, math.pi, 49)[1:]
    z_final = np.linspace(BEND_Z, end[2], 4)[1:]
    extension = np.array([(bend[0], bend[1], z) for z in z_vertical] +
                         [(bend[0], bend[1] + BEND_RADIUS * (1 - math.cos(phi)), BEND_Z - BEND_RADIUS * math.sin(phi))
                          for phi in arc_angles] + [(end[0], end[1], z) for z in z_final])
    tail_tangent = np.array([(0, 0, -1)] * len(z_vertical) + [(0, math.sin(phi), -math.cos(phi))
                            for phi in arc_angles] + [(0, 0, 1)] * len(z_final))
    p = np.vstack((p, extension))
    tangent = np.vstack((tangent, tail_tangent))
    wide = np.vstack((wide, np.tile(WIDTH_AT_SEED, (len(extension), 1))))
    narrow = np.cross(tangent, wide) * RIBBON_THICKNESS / 2
    wide *= RIBBON_WIDTH / 2
    sections = np.stack((p - wide - narrow, p + wide - narrow, p + wide + narrow, p - wide + narrow), axis=1)
    length = np.trapezoid(speed, u) + bend[2] - BEND_Z + math.pi * BEND_RADIUS + end[2] - BEND_Z
    stats = {"length_mm": float(length), "main_min_bend_radius_mm": main_radius,
             "return_bend_radius_mm": BEND_RADIUS, "main_min_edgewise_radius_mm": edgewise_radius,
             "main_end_roll_deg": math.degrees(angle),
             "main_maximum_roll_rate_deg_per_mm": float(np.max(np.abs(np.gradient(np.degrees(roll), arc))))}
    return p, sections, stats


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


def self_intersections(sections):
    collisions = []
    extents = [bounds(piece) for piece in sections]
    # Adjacent chunks intentionally share the boundary cross-section.
    for i, first in enumerate(sections):
        for j in range(i + 2, len(sections)):
            if box_distance(extents[i], extents[j]) < CLASH_TOLERANCE:
                volume = first.intersect(sections[j]).Volume()
                if volume > CLASH_TOLERANCE:
                    collisions.append([i, j, volume])
    return collisions


def fits_panel(extents, width):
    low, high = extents
    return bool(low[0] >= 0 and high[0] <= width and high[2] <= DEPTH_LIMIT)


def check_male_sleeve(unmodified, relieved, sleeve, travel):
    positioned = sleeve.translate((0, -travel, 0))
    return {"travel_mm": travel, "sleeve_bounds_mm": bounds(positioned),
            "stock_processor_intersection_mm2": positioned.intersect(unmodified["processor PCB"]).Area(),
            "relieved_processor_intersection_mm2": positioned.intersect(relieved["processor PCB"]).Area(),
            "relieved_processor_gap_mm": positioned.distance(relieved["processor PCB"])}


def ribbon_clearance(pieces, obstacles):
    """Use neighboring lofts for exact distances and avoid remote boolean pairs."""
    result = {}
    envelopes = [bounds(piece) for piece in pieces]
    for name, obstacle in obstacles.items():
        box_extent = bounds(obstacle)
        near = sorted((box_distance(extent, box_extent), i) for i, extent in enumerate(envelopes))
        if near[0][0] > 1:
            result[name] = {"lower_bound_mm": near[0][0], "clash_mm3": 0.0}
            continue
        nearest, overlap = math.inf, 0.0
        for gap, i in near:
            if gap > nearest:
                break
            piece = pieces[i]
            separation = piece.distance(obstacle)
            nearest = min(nearest, separation)
            if gap <= CLASH_TOLERANCE:
                overlap += piece.intersect(obstacle).Volume()
        result[name] = {"distance_mm": nearest, "clash_mm3": overlap}
    return result


def route_pose(state, travel, front, inlet, stations=241):
    outlet = inlet - np.array([0, travel, 0])
    bend = np.array([outlet[0], outlet[1] - 2 * BEND_RADIUS, RETURN_Z])
    controls = np.array(state["control"], dtype=float)
    controls[0], controls[-1] = front, bend
    controls[1, :2], controls[-2, :2] = front[:2], bend[:2]
    return ribbon_points(controls, state["roll"], bend, outlet, stations,
                         hold_throat_roll=state.get("hold_throat_roll", True))


def dense_screen(routes, front, inlet, width, throat, nominal):
    """Screen interpolated envelopes; exact CAD covers seat, midpoint, and full travel."""
    samples, minima, maxima, throat_gaps = [], [], [], []
    throat_low, throat_high = np.array(throat)
    travel_values = sorted(float(travel) for travel in routes)
    for start, stop in zip(travel_values, travel_values[1:]):
        left, right = routes[f"{start:g}"], routes[f"{stop:g}"]
        for travel in np.linspace(start, stop, 6):
            blend = (travel - start) / (stop - start)
            pose = {key: (1 - blend) * np.asarray(left[key]) + blend * np.asarray(right[key])
                    for key in ("control", "roll")}
            _, corners, stats = route_pose(pose, travel, front, inlet, 481)
            points = corners.reshape(-1, 3)
            inside_z = (points[:, 2] >= BACK_SEAT) & (points[:, 2] <= BACK_SEAT + 1.2)
            near_front = np.abs(points[:, 1] - front[1]) < 7.0
            cross = points[inside_z & near_front, :2]
            throat_gaps.append(np.min(np.minimum(cross - throat_low[:2], throat_high[:2] - cross)))
            samples.append(stats)
            minima.append(points.min(axis=0))
            maxima.append(points.max(axis=0))
    dimensions = {}
    for key in samples[0]:
        values = [sample[key] for sample in samples]
        dimensions[key] = [min(values), max(values)]
    extents = np.min(minima, axis=0).tolist(), np.max(maxima, axis=0).tolist()
    low_len, high_len = dimensions["length_mm"]
    return {"approximate_travel_sample_mm": 0.10, "centerline_samples_per_span": 481,
            "min_max": dimensions, "ribbon_bounds_mm": extents,
            "minimum_throat_clearance_mm": float(min(throat_gaps)),
            "posed_width_and_depth_pass": fits_panel(extents, width),
            "length_screen_pass": nominal - LENGTH_SCREEN_TOLERANCE <= low_len <= high_len <= nominal + LENGTH_SCREEN_TOLERANCE}


def check_variant(filename, layout, name, seed, vendor, routes, output, export_step, nominal_length):
    width, stock, stack, seed_x, female, male, sleeve, front, inlet, throat = setup_stack(filename, layout, seed, vendor)
    chord = float(np.linalg.norm(inlet - front))
    chord_angle = math.acos((inlet[2] - front[2]) / chord)
    projection_loss = chord_angle - math.sin(chord_angle)
    sleeve_low, sleeve_high = bounds(sleeve)
    swept_sleeve = box(sleeve_low[0], sleeve_high[0], sleeve_low[1] - TRAVEL, sleeve_high[1],
                       sleeve_low[2], sleeve_high[2])
    swept_overlap = swept_sleeve.intersect(stack["processor PCB"]).Volume()
    report = {"front_anchor_mm": front.tolist(), "seed_anchor_mm": inlet.tolist(),
              "nominal_visible_length_mm": nominal_length,
              "seated_anchor_chord_mm": chord,
              "necessary_seated_length_with_2p4mm_radius_mm": chord + 2 * BEND_RADIUS * projection_loss,
              "necessary_seated_length_with_6mm_radius_mm": chord + 12 * projection_loss,
              "length_model_screen_mm": [nominal_length - LENGTH_SCREEN_TOLERANCE,
                                          nominal_length + LENGTH_SCREEN_TOLERANCE],
              "front_and_male_sleeve_depth_mm": [bounds(female)[1][2], bounds(sleeve)[1][2]],
              "exact_male_depth_mm": bounds(male)[1][2], "processor_window_x_half_mm": BOARD_WINDOW_X,
              "processor_window_y_mm": BOARD_WINDOW_Y, "manufacturer_STEP_visible_span_mm": FEMALE_OUTLET_Y - MALE_OUTLET_Y,
              "continuous_swept_sleeve_box_overlap_with_relieved_processor_mm3": swept_overlap,
              "unmated_axial_gap_mm": TRAVEL - INSERTION,
              "checks": []}
    scene = {}
    for travel in (0.0, 2.5, TRAVEL):
        result = check_male_sleeve(stock, stack, sleeve, travel)
        report["checks"].append(result)
        if f"{travel:g}" not in routes:
            continue
        state = routes[f"{travel:g}"]
        points, corners, stats = route_pose(state, travel, front, inlet)
        pieces = ribbon_solids(corners)
        cable = cq.Compound.makeCompound(pieces)
        moved_male = male.translate((0, -travel, 0))
        moved_sleeve = sleeve.translate((0, -travel, 0))
        cable_obstacles = stack | {"female terminal": female, "male terminal": moved_male}
        cable_hits = ribbon_clearance(pieces, cable_obstacles)
        sleeve_extent = bounds(moved_sleeve)
        sleeve_intersection = sum(piece.intersect(moved_sleeve).Area() for piece in pieces
                                  if box_distance(bounds(piece), sleeve_extent) < CLASH_TOLERANCE)
        within_envelope = all(fits_panel(bounds(part), width) for part in (cable, female, moved_male))
        within_length = abs(stats["length_mm"] - nominal_length) <= LENGTH_SCREEN_TOLERANCE
        strikes = [key for key, data in cable_hits.items() if data["clash_mm3"] > CLASH_TOLERANCE]
        self_clashes = self_intersections(pieces)
        assembled = (within_envelope and within_length and not strikes and not self_clashes
                     and sleeve_intersection <= CLASH_TOLERANCE
                     and swept_overlap <= CLASH_TOLERANCE
                     and result["relieved_processor_intersection_mm2"] <= CLASH_TOLERANCE)
        result.update(stats | {"ribbon_bounds_mm": bounds(cable), "width_and_depth_pass": within_envelope,
                              "length_screen_pass": within_length, "ribbon_clearance": cable_hits,
                              "self_intersections": self_clashes, "ribbon_to_male_sleeve_intersection_mm2": sleeve_intersection,
                              "assembled_geometry_pass": assembled})
        scene[travel] = points
        print(f"{name} withdrawal {travel:g} mm, flex {stats['length_mm']:.3f} mm, "
              f"{'PASS' if assembled else 'FAIL'}, intersections {strikes}", flush=True)
        if export_step:
            export_assembly(output / f"{name}-adt-13p-{travel:g}.step", (
                ((.40, .48, .46), stack), ((.16, .22, .27), {"front terminal": female, "male terminal": moved_male,
                                                            "male sleeve": moved_sleeve}),
                ((.83, .51, .17), {"ADT cable": cable}),
            ))
    if len(routes) > 1:
        report["dense_interpolated_screen"] = dense_screen(routes, front, inlet, width, throat, nominal_length)
    return report, (width, seed_x, scene)


def write_preview(path, previews, nominal_length=50):
    colors = {0.0: "#096e7d", 2.5: "#8768ba", 5.0: "#b55511"}
    figure = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="922" height="631" viewBox="0 0 922 631" role="img">',
        f'<title>{nominal_length:g} mm ADT-Link PROG lead, clip and local processor opening</title>',
        '<desc>Nominal cable path after a processor opening, for both panels. The Seed plug moves 5 mm.</desc>',
        '<rect width="922" height="631" fill="#f5f8fa"/>',
        '<g font-family="system-ui, sans-serif" fill="#213344">',
        f'<text x="30" y="39" font-size="24" font-weight="650">PROG • {nominal_length:g} mm ADT-Link route study</text>',
        '<text x="30" y="63" font-size="13">Direct I/O-board clip • stock terminations • proposed processor opening</text>',
    ]
    for start, (travel, color) in zip((31, 183, 417), colors.items()):
        text = "Seated" if not travel else f"Seed plug withdrawn {travel:g} mm"
        figure.extend((f'<path d="M{start} 93h24" stroke="{color}" stroke-width="3"/>',
                       f'<text x="{start + 33}" y="97" font-size="13">{text}</text>'))
    for column, name in enumerate(("t3k-mono", "st3k-stereo")):
        if name not in previews or not previews[name][2]:
            continue
        width, seed_x, paths = previews[name]
        x0, top, side, scale = 30 + column * 451, 165, 393, 5.1
        title = "T3K · 6 HP Mono" if name.endswith("mono") else "ST3K · 8 HP Stereo"
        figure.extend((
            f'<rect x="{x0}" y="118" width="409" height="445" rx="7" fill="white" stroke="#d7dfe6"/>',
            f'<text x="{x0 + 21}" y="146" font-size="18" font-weight="650">{title}</text>',
            f'<text x="{x0 + 310}" y="146" font-size="12" fill="#55697a">Front plane</text>',
            f'<rect x="{x0 + 20}" y="{top}" width="{width * scale:.2f}" height="204" fill="#f7fafb" stroke="#d5dfe7"/>',
        ))
        win_x, win_y = x0 + 20 + (seed_x - BOARD_WINDOW_X) * scale, top + BOARD_WINDOW_Y[0] * scale
        win_width = BOARD_WINDOW_X * 2 * scale
        win_height = (BOARD_WINDOW_Y[1] - BOARD_WINDOW_Y[0]) * scale
        front_x, front_y, _ = next(iter(paths.values()))[0]
        clip_x = x0 + 20 + (front_x - 2.64) * scale
        clip_y = top + (front_y - 5.97) * scale
        figure.extend((
            f'<rect x="{win_x:.1f}" y="{win_y:.1f}" width="{win_width:.1f}" height="{win_height:.1f}" '
            'rx="4" fill="#e9f2e4" stroke="#899c82" stroke-dasharray="4 3"/>',
            f'<rect x="{clip_x:.1f}" y="{clip_y:.1f}" width="{7.15 * scale:.1f}" height="{11.51 * scale:.1f}" '
            'rx="4" fill="#e5edf2" stroke="#8193a3"/>',
            f'<text x="{x0 + 253}" y="{top + 53}" font-size="12">Panel clip / fixed socket</text>',
            f'<text x="{x0 + 253}" y="{top + 168}" font-size="12">Processor window</text>',
            f'<text x="{x0 + 299}" y="{side + 8}" font-size="12" fill="#55697a">Depth below</text>',
        ))
        offset = 10
        bx = x0 + 20
        for z, text in ((13.2, "I/O rear"), (24.8, "Processor rear"), (39.8, "Depth limit")):
            row = side + (z - offset) * scale
            figure.extend((f'<path d="M{bx} {row:.1f}h204" stroke="#a9b8c3" stroke-dasharray="4 3"/>',
                           f'<text x="{bx + 213}" y="{row + 4:.1f}" font-size="11" fill="#55697a">{text} · {z:.1f} mm</text>'))
        for travel, p in paths.items():
            for first, second, baseline, vertical_offset in ((0, 1, top, 0), (1, 2, side, offset)):
                nodes = " ".join(f"{bx + x * scale:.2f},{baseline + (y - vertical_offset) * scale:.2f}"
                                 for x, y in p[:, [first, second]])
                dash = ' stroke-dasharray="4 3"' if travel else ''
                figure.append(f'<polyline points="{nodes}" stroke="{colors[travel]}" stroke-width="2.1" '
                              f'fill="none"{dash}/>')
        if 0.0 in paths:
            y = paths[0.0][-1][1]
            figure.append(f'<path d="M{bx + y * scale:.1f} {side + (19.35 - offset) * scale:.1f}v76.5" '
                          'stroke="#55697a" stroke-width="5" stroke-linecap="round" opacity=".55"/>')
    figure.extend((
        '<text x="30" y="591" font-size="13" fill="#55697a">The exposed ribbon returns through the same opening as the long Seed-side sleeve.</text>',
        '<text x="30" y="612" font-size="13" fill="#55697a">Tightest modeled bend 2.4 mm. Confirm the bend, cable handling and service grip on the bench.</text>',
        '</g></svg>',
    ))
    path.write_text("\n".join(figure) + "\n")


def main():
    root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--adt-step", type=Path, required=True)
    parser.add_argument("--seed-step", type=Path, default=root / "hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step")
    parser.add_argument("--routes", type=Path, default=Path(__file__).with_name("usb_adt_13p_route_study.json"))
    parser.add_argument("--length-mm", type=float, default=50.0, help="commercial visible cable length (default 50)")
    parser.add_argument("--variant", choices=("mono", "stereo"))
    parser.add_argument("--step", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    seed = cq.importers.importStep(str(args.seed_step)).val()
    vendor = cq.importers.importStep(str(args.adt_step)).val()
    routes = json.loads(args.routes.read_text())
    reports, previews = {}, {}
    for file, layout, name in VARIANTS:
        variant = name.split("-")[-1]
        if args.variant is None or args.variant == variant:
            reports[name], previews[name] = check_variant(file, layout, name, seed, vendor, routes.get(variant, {}),
                                                          args.output, args.step, args.length_mm)
    (args.output / "usb-adt-13p-route-report.json").write_text(json.dumps(reports, indent=2) + "\n")
    if any(preview[2] for preview in previews.values()):
        write_preview(args.output / "usb-adt-13p-route.svg", previews, args.length_mm)
    failed_pose = any(not result.get("assembled_geometry_pass", True)
                      for report in reports.values() for result in report["checks"])
    failed_interpolation = any(not screen["posed_width_and_depth_pass"] or not screen["length_screen_pass"]
                               or screen["minimum_throat_clearance_mm"] < 0
                               for report in reports.values() if (screen := report.get("dense_interpolated_screen")))
    return int(failed_pose or failed_interpolation)


if __name__ == "__main__":
    raise SystemExit(main())
