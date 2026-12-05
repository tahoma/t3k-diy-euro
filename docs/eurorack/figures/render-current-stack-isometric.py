#!/usr/bin/env python3
"""Render the product mechanical envelopes in an orthographic 3D view."""

from html import escape
from math import cos, hypot, pi, sin
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
SECTION = run_path(str(HERE / "render-under-seed-stack.py"))
PANEL = run_path(str(SECTION["PANEL"] / "generate-bottom-prog.py"))
INK = "#1d2d40"
PROG = "#b95c15"
MATE = "#2f5985"
SUPPORT = "#80598a"
AUDIO = "#28687c"
BYPASS = "#514a75"
IO_FRONT, IO_REAR = 11.60, 13.20
PROCESSING_FRONT, PROCESSING_REAR = 23.20, 24.80
YAW, TILT = 38 * pi / 180, 13 * pi / 180
SCALE = 4.48


def polygon(points, fill, stroke="none", opacity=1):
    coordinates = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return (f'<polygon points="{coordinates}" fill="{fill}" stroke="{stroke}" '
            f'opacity="{opacity}" stroke-width=".8" stroke-linejoin="round"/>')


def text(x, y, content, size=15, weight=400, color=INK):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(content)}</text>')


def board_outline(width, y_min, y_max, relief=(0, 0)):
    left, right = -width / 2, width / 2
    points = [(left, y_min), (right, y_min), (right, y_max)]
    if relief[0]:
        half, inside = relief[0] / 2, y_max - relief[1]
        points += [(half, y_max), (half, inside), (-half, inside), (-half, y_max)]
    return [*points, (left, y_max)]


def solid(faces, outline, front, rear, color, opacity=1, sides=None, stroke="#314b60"):
    """Append the rack-facing surface and visible edge faces of a prism."""
    back = [(x, y, rear) for x, y in outline]
    face = [(x, y, front) for x, y in outline]
    for i, p in enumerate(outline):
        neighbor = (i + 1) % len(outline)
        q = outline[neighbor]
        if (q[1] - p[1])*sin(YAW)*cos(TILT) + (q[0] - p[0])*sin(TILT) > 0:
            faces.append(([face[i], face[neighbor], back[neighbor], back[i]],
                          sides or color, stroke, opacity))
    faces.append((back, color, stroke, opacity))


def box(faces, center, size, front, rear, color, opacity=1, **kwargs):
    x, y = center
    w, h = size[0] / 2, size[1] / 2
    solid(faces, [(x-w, y-h), (x+w, y-h), (x+w, y+h), (x-w, y+h)],
          front, rear, color, opacity, **kwargs)


def cylinder(faces, center, diameter, front, rear, color, edges=16):
    x, y = center
    radius = diameter / 2
    outline = [(x + radius*cos(2*pi*i/edges), y + radius*sin(2*pi*i/edges))
               for i in range(edges)]
    solid(faces, outline, front, rear, color)


def ribbon(faces, path, width, thickness):
    """Sweep the rectangular ribbon profile through the side-section centerline."""
    # Keep bend subdivisions at display resolution and retain the straight-leg
    # transition points so the long under-Seed run remains in its exact plane.
    nodes = {0, len(path) - 1, *range(0, len(path), 8)}
    for index, (start, end) in enumerate(zip(path, path[1:])):
        if hypot(end[0] - start[0], end[1] - start[1]) > 1:
            nodes.update((index, index + 1))
    path = [path[index] for index in sorted(nodes)]
    edges = [[], [], [], []]
    for idx, (y, z) in enumerate(path):
        first = path[max(0, idx - 1)]
        last = path[min(len(path)-1, idx + 1)]
        dy, dz = last[0]-first[0], last[1]-first[1]
        scale = thickness / (2*hypot(dy, dz))
        for result, (side, wall) in zip(edges, ((-1, -1), (1, -1), (1, 1), (-1, 1))):
            result.append((side*width/2, y-wall*dz*scale, z+wall*dy*scale))
    for i, edge in enumerate(edges):
        other = edges[(i + 1) % 4]
        color = ("#ec9d47", "#ba6728", "#f09638", "#ba6728")[i]
        for a, b, c, d in zip(edge, edge[1:], other, other[1:]):
            faces.append(([a, b, d, c], color, "none", 1))


def controls(faces, model, width):
    kinds = {part["id"]: part["kind"] for part in model["inventory"]}
    for part in model["layouts"][0]["placements"]:
        if part.get("optional"):
            continue
        kind = kinds[part["id"]]
        loc = (part["x_mm"] - width/2, part["y_mm"])
        if kind in ("cv", "audio", "gate"):
            color = {"cv": "#617487", "audio": AUDIO, "gate": BYPASS}[kind]
            box(faces, (loc[0], loc[1]+0.75), (9, 10.5), 1.6, IO_FRONT, color)
            cylinder(faces, loc, 7.8, -1.2, 1.6, "#98a6af")
            cylinder(faces, loc, 3.4, -1.23, -1.2, "#243249")
        elif kind == "display":
            box(faces, loc, (16, 8.5), 0.2, IO_FRONT, "#345762")
        elif kind == "toggle":
            box(faces, loc, (5.08, 8.13), 2.4, IO_FRONT, BYPASS)
            cylinder(faces, loc, 4.8, -1.6, 2.4, "#a2a9b7")
            box(faces, (loc[0], loc[1]-0.9), (1.8, 3.2), -5, -1.6, "#a1acb7")
        elif kind == "led":
            cylinder(faces, loc, 2, 0.25, IO_FRONT, "#57a89b")
        elif kind in ("pot", "encoder"):
            box(faces, loc, (9.5, 11.35), 1.6, IO_FRONT, "#657482")
            cylinder(faces, loc, 8.5, -7, 0, "#394b58")


def project(origin, point):
    """Project panel x, top-down y, and rearward depth z onto the image plane."""
    x, y, z = point
    return (origin + SCALE*(x*cos(YAW) - z*sin(YAW)),
            130 + SCALE*(y*cos(TILT) + (x*sin(YAW) + z*cos(YAW))*sin(TILT)))


def nearer(face):
    points = face[0]
    return sum((x*sin(YAW) + z*cos(YAW))*cos(TILT) - y*sin(TILT)
               for x, y, z in points) / len(points)


def callout(origin, target, end, words, color=INK):
    start_x, start_y = project(origin, target)
    end_x, end_y = end
    return [
        f'<path d="M{start_x:.2f},{start_y:.2f} L{end_x-12:.2f},{end_y:.2f} H{end_x-5:.2f}" '
        f'fill="none" stroke="{color}" stroke-width="1.2"/>',
        f'<circle cx="{start_x:.2f}" cy="{start_y:.2f}" r="2.6" fill="{color}"/>',
        *[text(end_x, end_y + i*18 + 4, word, 13, 700 if i == 0 else 400, color)
          for i, word in enumerate(words)],
    ]


def view(variant, left, baseline, study):
    panel = baseline[variant]
    model = PANEL["panel_model"](variant, baseline, study)
    parts = {part["id"]: part for part in model["layouts"][0]["placements"]}
    stack = study["under_seed_stack"]
    seed = stack["seed"]
    support = stack["standoff"]
    width = panel["width_mm"]
    mouth_y = study["prog_y_mm"]
    origin = left + 245
    faces = []
    solid(faces, board_outline(width, 0, baseline["height_mm"]), 0, 1.6,
          "#c9d2dd", 0.47, sides="#8193a5")
    controls(faces, model, width)
    # I/O width is a panel-envelope proxy. Depths and edge reliefs follow the section.
    solid(faces, board_outline(width - 1, 6.5, 122, stack["io_relief_mm"]), IO_FRONT, IO_REAR,
          "#73a79b", 0.34, sides="#477f72")
    solid(faces, board_outline(stack["processing_width_mm"], *stack["processing_y_mm"],
                               stack["processing_relief_mm"]), PROCESSING_FRONT, PROCESSING_REAR,
          "#58a898", 0.38, sides="#367266")
    for mate in stack["mates"]:
        box(faces, mate["center_mm"], mate["envelope_mm"], IO_REAR, PROCESSING_FRONT, MATE, 0.74)
    support_xy = support["center_mm"]
    cylinder(faces, support_xy, support["across_flats_mm"] / cos(pi / 6),
             IO_REAR, PROCESSING_FRONT, SUPPORT, 6)
    cylinder(faces, support_xy, support["screw_head_diameter_mm"],
             PROCESSING_REAR, PROCESSING_REAR + support["screw_head_height_mm"], SUPPORT)
    port_y, port_z = seed["port_y_mm"], seed["port_z_mm"]
    body_top = port_y + 1.28
    seed_bottom = PROCESSING_REAR + seed["seat_height_mm"]
    socket_y = port_y + 2.73 + 19 * 2.54 / 2
    for socket_x in (-7.62, 7.62):
        box(faces, (socket_x, socket_y), (seed["socket_body_width_mm"], seed["socket_body_length_mm"]),
            PROCESSING_REAR, PROCESSING_REAR + seed["socket_body_height_mm"], "#405a66", 0.8)
    box(faces, (0, body_top + 51.15/2), (18, 51.15), seed_bottom, seed_bottom + 1.6,
        "#266f62", 0.48, stroke="#28675b")
    box(faces, (0, port_y - seed["male_transition_mm"]/2), (8, seed["male_transition_mm"]),
        port_z - seed["male_depth_radius_mm"], port_z + seed["male_depth_radius_mm"], PROG, 0.62)
    box(faces, (0, mouth_y), (12.5, 8), 1.6, seed["first_flex_z_mm"], PROG, 0.72)
    ribbon(faces, SECTION["cable_path"](mouth_y, seed), seed["ribbon_width_mm"],
           seed["ribbon_thickness_mm"])
    result = [
        f'<rect x="{left}" y="72" width="600" height="680" rx="10" fill="#ffffff" stroke="#d7e0e8"/>',
        text(left+20, 105, f'{panel["panel_mark"]["name"]} · {panel["hp"]} HP {variant.title()}', 23, 700),
        *[polygon([project(origin, p) for p in points], color, stroke, opacity)
          for points, color, stroke, opacity in sorted(faces, key=nearer)],
    ]
    labels = left + 369
    first, second, third = stack["mates"]
    mate_tip = lambda mate: (*mate["center_mm"], 19)
    audio = parts["audio_out_l" if variant == "mono" else "audio_out_r"]
    gate = parts["gate_l" if variant == "mono" else "gate_r"]
    result += callout(origin, mate_tip(first), (labels, 203),
                      (f'{first["ref"]} · {first["contacts"]} contacts',), MATE)
    result += callout(origin, (*support_xy, 24.8), (labels, 278), ("M2 standoff",), SUPPORT)
    result += callout(origin, (2, port_y + 11, seed_bottom + 1.6), (labels, 430),
                      ("Seed3 · two single-row sockets", "Ribbon path for cable sizing"))
    result += callout(origin, (audio["x_mm"]-width/2, audio["y_mm"], 7), (labels, 515),
                      (f'Audio · Y{audio["y_mm"]:.0f}',), AUDIO)
    result += callout(origin, (gate["x_mm"]-width/2, gate["y_mm"], 7), (labels, 567),
                      (f'BYP · Y{gate["y_mm"]:.0f}',), BYPASS)
    result += callout(origin, mate_tip(second), (labels, 616),
                      (f'{second["ref"]} and {third["ref"]} · {second["contacts"]} each',), MATE)
    result += callout(origin, mate_tip(third), (labels, 616), (), MATE)
    result += callout(origin, (0, mouth_y, 15), (labels, 660),
                      (f"Bottom PROG · Y{mouth_y:.0f}", "Local reliefs on both boards"), PROG)
    return result


def render():
    baseline = SECTION["read"]("layout-centers.json")
    study = SECTION["read"]("bottom-prog.json")
    SECTION["check_section"](study)
    drawing = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="824" viewBox="0 0 1280 824">',
        '<title>Bottom PROG mechanical stack envelopes</title>',
        '<g font-family="sans-serif">',
        '<rect width="1280" height="824" fill="#f1f5fa"/>',
        text(30, 36, "Bottom PROG · assembled mechanical envelopes", 28, 700),
        text(30, 57, "Rack-side orthographic views · 10 mm between facing boards · translucent board envelopes"),
        *view("mono", 30, baseline, study),
        *view("stereo", 650, baseline, study),
        text(30, 786, "Orange shows the cable sizing path through the provisional local reliefs.", 15, 700),
        text(30, 808, "The modeled plug exceeds the depth target. Refit with an available stock extender."),
        "</g></svg>",
    ]
    return "\n".join(drawing) + "\n"


if __name__ == "__main__":
    (HERE / "current-stack-isometric.svg").write_text(render(), encoding="utf-8")
