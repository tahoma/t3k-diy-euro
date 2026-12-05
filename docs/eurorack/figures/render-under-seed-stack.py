#!/usr/bin/env python3
"""Render the common mechanical placement and Seed3 seating fit study."""

from html import escape
import json
from math import cos, dist, pi, sin, sqrt
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
PANEL = HERE.parents[2] / "hardware/panel/concept/wide-placement"
INK = "#182c43"
EDGE = "#4f8576"
MATE = "#425e83"
CABLE = "#cc7821"
SUPPORT = "#79588c"


def read(name):
    return json.loads((PANEL / name).read_text())


def cable_return(seed, rise):
    """Flatwise return and fixed straight lead at the plugged-in Seed3."""
    radius = seed["bend_radius_mm"]
    port_z = seed["port_z_mm"] + rise
    run_z = port_z - 2 * radius
    end_y = seed["port_y_mm"] - seed["male_transition_mm"]
    return_y = end_y - seed["straight_at_plug_mm"]
    angles = [step * pi / 192 for step in range(193)]
    return [(return_y - radius * sin(a), run_z + radius * (1 - cos(a)))
            for a in angles] + [(end_y, port_z)]


def cable_path(prog_y, seed):
    """Seated cable centerline after the loose PROG end has been mounted."""
    radius = seed["bend_radius_mm"]
    bend_z = seed["port_z_mm"] - 3 * radius
    angles = [step * pi / 192 for step in range(1, 97)]
    path = [(prog_y, seed["first_flex_z_mm"]), (prog_y, bend_z)]
    path += [(prog_y - radius * (1 - cos(a)), bend_z + radius * sin(a))
             for a in angles]
    return [*path, *cable_return(seed, 0)]


def path_length(path):
    return sum(dist(a, b) for a, b in zip(path, path[1:]))


def loose_cable_path(seed, rise, ribbon_length):
    """Keep the inlet loose beyond the lower edge while the Seed3 seats."""
    loop = cable_return(seed, rise)
    used = path_length(loop)
    return_y, run_z = loop[0]
    loose_end = (return_y + ribbon_length - used, run_z)
    return [loose_end, *loop]


def label(x, y, words, size=15, bold=False, fill=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" '
            f'font-weight="{700 if bold else 400}" fill="{fill}">{escape(words)}</text>')


def rect(x, y, w, h, fill, stroke="none", opacity=1, radius=0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'rx="{radius}" fill="{fill}" stroke="{stroke}" opacity="{opacity}"/>')


def circle(x, y, radius, fill, opacity=1):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius:.2f}" fill="{fill}" opacity="{opacity}"/>'


def path(points, color, width=1, extra=""):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return (f'<polyline points="{coords}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def panel_view(start, title, width, placements, jack_ids, study):
    stack = study["under_seed_stack"]
    seed = stack["seed"]
    prog_y = study["prog_y_mm"]
    center = start + 200
    scale = 3.85
    x = lambda mm: center + scale * mm
    y = lambda mm: 123 + scale * mm

    def part(cx, cy, w, h, fill, opacity=1):
        return rect(x(cx - w / 2), y(cy - h / 2), w * scale, h * scale, fill, opacity=opacity, radius=2)

    half = stack["processing_width_mm"] / 2
    top, bottom = stack["processing_y_mm"]
    relief_w, relief_d = stack["processing_relief_mm"]
    notch = relief_w / 2
    boundary = [(-half, top), (half, top), (half, bottom), (notch, bottom),
                (notch, bottom - relief_d), (-notch, bottom - relief_d),
                (-notch, bottom), (-half, bottom), (-half, top)]
    outline = " ".join(f"{x(px):.2f},{y(py):.2f}" for px, py in boundary)
    view = [
        rect(start, 72, 600, 569, "white", "#d2dce6", radius=9),
        label(start + 20, 103, title, 23, True),
        rect(x(-width / 2), y(0), width * scale, 128.5 * scale, "#f1f5f8", "#8498aa", radius=2),
        f'<polygon points="{outline}" fill="#e0eee8" stroke="{EDGE}" stroke-width="1.4"/>',
    ]
    for control in placements:
        name = control["id"]
        px, py = control["x_mm"] - width / 2, control["y_mm"]
        if name == "usb":
            continue
        if name in jack_ids:
            # All WQP518MA jacks use 180° in KiCad, with the sleeve toward the top.
            view.append(
                f'<rect x="{x(px - 5.25):.2f}" y="{y(py - 7.75):.2f}" '
                f'width="{10.50 * scale:.2f}" height="{13.95 * scale:.2f}" '
                'fill="none" stroke="#607b91" stroke-dasharray="2.5 2" opacity=".55"/>')
        if name == "display":
            view.append(part(px, py, 16, 8.5, "#a3b2c1", 0.37))
        else:
            radius = 1.2 if name.startswith("led_") else 2.55
            view.append(circle(x(px), y(py), radius * scale, "#a3b2c1", 0.39))

    body_top = seed["port_y_mm"] + 1.28
    view.append(part(0, body_top + 51.15 / 2, 18, 51.15, "#6b9c8e", 0.55))
    socket_y = seed["port_y_mm"] + 2.73 + 19 * 2.54 / 2
    for socket_x in (-7.62, 7.62):
        view.append(part(socket_x, socket_y, seed["socket_body_width_mm"],
                         seed["socket_body_length_mm"], EDGE, 0.54))
    crown = min(py for py, _ in cable_path(prog_y, seed))
    view.append(part(0, (crown + prog_y) / 2, seed["ribbon_width_mm"], prog_y - crown, CABLE, 0.28))
    view.append(path([(x(0), y(crown)), (x(0), y(prog_y))], CABLE, 3))
    transition = seed["male_transition_mm"]
    view.append(part(0, seed["port_y_mm"] - transition / 2, 8, transition, "#6e8195", 0.8))
    view.append(part(0, prog_y, 12.5, 8, CABLE, 0.63))

    text_x = start + 329
    for mate in stack["mates"]:
        px, py = mate["center_mm"]
        w, h = mate["envelope_mm"]
        view.append(part(px, py, w, h, MATE))
        if mate["name"] == "Upper mate":
            view.append(label(x(px - w / 2) + 5, y(py) + 4, f'{mate["ref"]} · {mate["contacts"]}', 12, True, "white"))
            ly = y(py) - 15
            view.append(path([(x(px + w / 2), y(py)), (text_x - 17, ly), (text_x - 5, ly)], "#8499ad"))
            view.append(label(text_x, ly + 5, f'{mate["ref"]} · upper mate', 15, True))
        else:
            for offset, words in ((-3, mate["ref"]), (11, str(mate["contacts"]))):
                view.append(label(x(px - w / 2) + 3, y(py) + offset, words, 11, True, "white"))

    standoff = stack["standoff"]
    mx, my = standoff["center_mm"]
    ring = standoff["processing_copper_clearance_mm"] / 2
    view.append(circle(x(mx), y(my), ring * scale, SUPPORT))
    view.append(circle(x(mx), y(my), standoff["hole_mm"] / 2 * scale, "white"))
    line_y = y(my) - 10
    view.append(path([(x(mx + ring), y(my)), (text_x - 17, line_y), (text_x - 5, line_y)], SUPPORT))
    view += [
        label(text_x, line_y + 5, "M2 standoff", 15, True),
        label(text_x, line_y + 25, f"X{mx:+.2f} · Y{my:.2f} mm", 14),
        label(text_x, y(69), "Seed3 · USB facing up", 15, True),
        label(text_x, y(69) + 22, "Two single-row Seed3 sockets", 14),
        label(text_x, y(69) + 41, "Ribbon path for cable sizing", 14),
        label(text_x, y(69) + 68, "Dashed · I/O jack courtyards", 14),
        label(text_x, y(107), "Lower mates", 15, True),
        label(text_x, y(107) + 22, "J2 left · 14 contacts", 14),
        label(text_x, y(107) + 45, "J3 right · 14 contacts", 14),
    ]
    return view


def seat_view(study):
    stack = study["under_seed_stack"]
    seed = stack["seed"]
    standoff = stack["standoff"]
    prog_y = study["prog_y_mm"]
    approach = seed["approach_sweep_mm"]
    seed_bottom_z = 24.8 + seed["seat_height_mm"]
    x = lambda mm: 79 + 6.90 * mm
    y = lambda mm: 994 - 5.35 * mm

    def body(y0, z0, y1, z1, fill, opacity=1):
        return rect(x(y0), y(z1), x(y1) - x(y0), y(z0) - y(z1), fill, opacity=opacity, radius=1)

    view = [
        rect(30, 658, 1220, 367, "white", "#d2dce6", radius=9),
        label(51, 693, "Seating motion · cable sizing", 22, True),
        label(51, 720, "Seat the connected Seed3 before fastening the PROG flange. Refit the cable before release."),
        body(stack["processing_y_mm"][0], 23.2,
             stack["processing_y_mm"][1] - stack["processing_relief_mm"][1], 24.8, EDGE),
        body(6.5, 11.6, 122 - stack["io_relief_mm"][1], 13.2, EDGE),
        body(prog_y - 4, 1.6, prog_y + 4, seed["first_flex_z_mm"], "#8b99a8"),
        body(0, 0, 128.5, 1.6, "#44586d"),
    ]
    _, standoff_y = standoff["center_mm"]
    standoff_half_width = standoff["across_flats_mm"] / 2
    head_half_width = standoff["screw_head_diameter_mm"] / 2
    head_height = standoff["screw_head_height_mm"]
    view += [
        body(standoff_y - standoff_half_width, 13.2, standoff_y + standoff_half_width, 23.2,
             SUPPORT),
        body(standoff_y - head_half_width, 11.6 - head_height, standoff_y + head_half_width, 11.6,
             SUPPORT),
        body(standoff_y - head_half_width, 24.8, standoff_y + head_half_width, 24.8 + head_height,
             SUPPORT),
        label(x(standoff_y) + 20, 903, "M2 standoff (projected)", 14, True),
    ]
    port_y = seed["port_y_mm"]
    seated = cable_path(prog_y, seed)
    ribbon_length = path_length(seated)
    for rise, opacity in ((approach, 0.38), (0, 1)):
        port_z = seed["port_z_mm"] + rise
        underside = seed_bottom_z + rise
        view.append(body(port_y + 1.28, underside, port_y + 52.43, underside + 1.6,
                         "#427e70", opacity))
        view.append(body(port_y + 12.68, underside - 2.03, port_y + 18.01, underside,
                         "#427e70", opacity))
        male_radius = seed["male_depth_radius_mm"]
        view.append(body(port_y - seed["male_transition_mm"], port_z - male_radius,
                         port_y, port_z + male_radius, "#687e94", opacity))
        ribbon = loose_cable_path(seed, rise, ribbon_length) if rise else seated
        view.append(path([(x(py), y(pz)) for py, pz in ribbon],
                         CABLE, 5 if rise else 7,
                         'opacity=".65" stroke-dasharray="6 5"' if rise else ""))
    view += [
        label(107, 857, "Processing", 15, True),
        label(107, 922, "I/O PCB", 15, True),
        label(1008, 779, f'{approach:.2f} mm', 24, True),
        label(1008, 802, "bench approach modeled"),
        label(1008, 836, "Dashed · loose PROG end"),
        label(1008, 862, "Solid · seated projection"),
        label(1008, 888, f"{ribbon_length:.1f} mm exposed length", 15, True),
        label(1008, 913, f'{seed["port_z_mm"] + seed["male_depth_radius_mm"]:.2f} mm with assumed plug', 15, True),
        label(1008, 932, "39.80 mm depth target"),
        label(1008, 953, "M2 is to the side of the ribbon.", 14, True),
        label(82, 1015, "Panel top", 14),
        label(899, 1015, "Panel bottom", 14),
    ]
    return view


def check_section(study):
    """Check the nominal section against the rigid envelopes in this model."""
    stack = study["under_seed_stack"]
    seed = stack["seed"]
    radius = seed["bend_radius_mm"]
    ribbon_half = seed["ribbon_thickness_mm"] / 2
    relief_width, relief_depth = stack["processing_relief_mm"]
    cut_allowance = 0.50
    first_turn_z = seed["port_z_mm"] - 3 * radius
    if seed["first_flex_z_mm"] >= first_turn_z:
        raise ValueError("Female boot extends into the first bend")
    radius_inside = radius - ribbon_half - cut_allowance
    height_at_cut = max(0, 24.8 + cut_allowance - first_turn_z)
    if height_at_cut >= radius_inside:
        raise ValueError("First bend does not clear the Processing rear plane")
    inward_turn = radius_inside - sqrt(radius_inside ** 2 - height_at_cut ** 2)
    cut_start = study["prog_y_mm"] - ribbon_half - cut_allowance - inward_turn
    if relief_width < seed["ribbon_width_mm"] + 2 * cut_allowance:
        raise ValueError("Processing relief is too narrow for the ribbon")
    if relief_depth < stack["processing_y_mm"][1] - cut_start:
        raise ValueError("Processing relief is too shallow for the first bend")

    approach = seed["approach_sweep_mm"]
    if approach < max(seed["seating_travel_mm"]):
        raise ValueError("Seed approach does not cover the factory pin projections")
    seated = cable_path(study["prog_y_mm"], seed)
    ribbon_length = path_length(seated)
    paths = [loose_cable_path(seed, approach * step / 70, ribbon_length) for step in range(71)]
    if min(cable[0][0] for cable in paths) <= 122.0:
        raise ValueError("Loose female end does not extend past the I/O edge")
    for cable in paths:
        length = path_length(cable)
        if abs(length - ribbon_length) > 0.01:
            raise ValueError(f"Modeled ribbon length {length:.3f} mm")


def render():
    baseline, study = read("layout-centers.json"), read("bottom-prog.json")
    check_section(study)
    front = run_path(str(PANEL / "generate-bottom-prog.py"))["panel_model"]
    drawing = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1045" viewBox="0 0 1280 1045">',
        '<title>Under-Seed3 PROG route and inter-board supports</title>',
        '<g font-family="sans-serif">',
        rect(0, 0, 1280, 1045, "#f1f5fa"),
        label(30, 35, "Under-Seed PROG · mechanical layout", 29, True),
        label(30, 57, "Common PCB datums · single-row Seed3 sockets · stock PROG refit pending"),
    ]
    for start, variant in ((30, "mono"), (650, "stereo")):
        details = baseline[variant]
        model = front(variant, baseline, study)
        (layout,) = model["layouts"]
        jack_ids = {item["id"] for item in model["inventory"]
                    if item["kind"] in ("audio", "cv", "gate")}
        title = f'{details["panel_mark"]["name"]} · {details["hp"]} HP {variant.title()}'
        drawing += panel_view(start, title, details["width_mm"], layout["placements"], jack_ids, study)
    drawing += seat_view(study)
    return "\n".join([*drawing, "</g>", "</svg>", ""])


if __name__ == "__main__":
    (HERE / "under-seed-stack.svg").write_text(render(), encoding="utf-8")
