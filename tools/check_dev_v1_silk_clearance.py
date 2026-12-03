#!/usr/bin/env python3
"""Check actual Dev v1 silkscreen reference strokes against assembled courtyards."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET


DEFAULT_BOARD = (
    Path(__file__).resolve().parents[1]
    / "hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb"
)
SIDES = ("F", "B")
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|[^\s()]+|[()]')
SVG_NUM = r"-?(?:\d+\.\d*|\d+|\.\d+)(?:e[+-]?\d+)?"
SVG_LINE = re.compile(r"([ML])\s*(" + SVG_NUM + r")[ ,]+(" + SVG_NUM + r")", re.I)
SVG_NS = "{http://www.w3.org/2000/svg}"

# Nominal fitted 18 × 51 mm module, centered across the 15.24 mm socket
# pitch and the 48.26 mm first/last contact span. Its origin is socket H1,
# as used by docs/eurorack/figures/render-dev-v1-seed3.py. The socket
# footprint's own front courtyards bound the two socket strips.
SEED_SOCKET = "T3K_Processor:Seed3_Socket_2x20_P2.54x15.24mm_Trial"
SEED_BODY = ((-1.38, -1.37), (16.62, 49.63))
SEED_USB_NOSE = ((3.62, -2.57), (11.62, -1.37))
ALPHA_POT = "T3K_Dev_Controls:Potentiometer_Alpha_RD901F-40-15F-B10K"
DIP_SOCKET = re.compile(r"Package_DIP:DIP-(4|6|8|14|28)_W7\.62mm")


def children(node, key):
    return (item for item in node if isinstance(item, list) and item[0] == key)


def child(node, key):
    return next(children(node, key), None)


def value(node, key):
    entry = child(node, key)
    return entry[1] if entry and len(entry) > 1 else None


def numbers(node, key):
    return tuple(float(part) for part in child(node, key)[1:])


def parse_pcb(path):
    stack = [[]]
    for match in TOKEN.finditer(path.read_text()):
        token = match.group()
        if token == "(":
            node = []
            stack[-1].append(node)
            stack.append(node)
        elif token == ")":
            stack.pop()
        else:
            stack[-1].append(json.loads(token) if token.startswith('"') else token)
    if len(stack) != 1 or len(stack[0]) != 1 or stack[0][0][0] != "kicad_pcb":
        raise ValueError("expected one KiCad PCB")
    return stack[0][0]


def world(point, pose):
    x, y, *angle = pose
    theta = math.radians(angle[0]) if angle else 0.0
    s, c = math.sin(theta), math.cos(theta)
    dx, dy = point
    return (x + c * dx + s * dy, y - s * dx + c * dy)


def rectangle(start, end):
    return (start, (end[0], start[1]), end, (start[0], end[1]))


def circle(center, edge):
    radius = math.dist(center, edge)
    return tuple(
        (
            center[0] + radius * math.cos(k * math.tau / 128),
            center[1] + radius * math.sin(k * math.tau / 128),
        )
        for k in range(128)
    )


def arc(start, mid, end):
    x1, y1 = start
    x2, y2 = mid
    x3, y3 = end
    determinant = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if abs(determinant) < 1e-9:
        return (start, mid, end)
    a, b, c = (x*x + y*y for x, y in (start, mid, end))
    cx = (a * (y2 - y3) + b * (y3 - y1) + c * (y1 - y2)) / determinant
    cy = (a * (x3 - x2) + b * (x1 - x3) + c * (x2 - x1)) / determinant
    ang0 = math.atan2(y1 - cy, x1 - cx)
    ang_mid = (math.atan2(y2 - cy, x2 - cx) - ang0) % math.tau
    sweep = (math.atan2(y3 - cy, x3 - cx) - ang0) % math.tau
    if ang_mid > sweep:
        sweep -= math.tau
    radius = math.dist((cx, cy), start)
    count = max(2, math.ceil(abs(sweep) * 24))
    points = [
        (cx + radius * math.cos(t), cy + radius * math.sin(t))
        for k in range(1, count)
        for t in [ang0 + sweep * k / count]
    ]
    return (start, *points, end)


def connected_rings(edges, reference, side):
    remaining = list(edges)
    while remaining:
        ring = list(remaining.pop())
        while math.dist(ring[0], ring[-1]) > 0.005:
            for index, edge in enumerate(remaining):
                if math.dist(ring[-1], edge[0]) <= 0.005:
                    ring.extend(remaining.pop(index)[1:])
                    break
                if math.dist(ring[-1], edge[-1]) <= 0.005:
                    ring.extend(tuple(reversed(remaining.pop(index)))[1:])
                    break
            else:
                raise ValueError(f"unclosed {side} courtyard for {reference}")
        yield tuple(ring[:-1])


def courtyard_rings(footprint, reference, side):
    edges = []
    for item in footprint:
        if not isinstance(item, list) or value(item, "layer") != f"{side}.CrtYd":
            continue
        kind = item[0]
        if kind == "fp_rect":
            yield rectangle(numbers(item, "start"), numbers(item, "end"))
        elif kind == "fp_poly":
            yield tuple(tuple(map(float, point[1:])) for point in children(child(item, "pts"), "xy"))
        elif kind == "fp_circle":
            yield circle(numbers(item, "center"), numbers(item, "end"))
        elif kind == "fp_line":
            edges.append((numbers(item, "start"), numbers(item, "end")))
        elif kind == "fp_arc":
            edges.append(arc(numbers(item, "start"), numbers(item, "mid"), numbers(item, "end")))
        else:
            raise ValueError(f"unsupported {side} courtyard shape {kind} on {reference}")
    yield from connected_rings(edges, reference, side)


def bbox(points):
    xs, ys = zip(*points)
    return (min(xs), min(ys), max(xs), max(ys))


def envelope(ref, side, kind, polygon, pose):
    points = [world(point, pose) for point in polygon]
    return {"ref": ref, "side": side, "kind": kind, "points": points,
            "bbox": bbox(points)}


def board_geometry(board):
    references, obstacles = {}, []
    for footprint in children(board, "footprint"):
        prop = next(
            item for item in children(footprint, "property") if item[1] == "Reference"
        )
        ref = prop[2]
        references[ref] = prop
        pose = numbers(footprint, "at")
        for side in SIDES:
            for polygon in courtyard_rings(footprint, ref, side):
                obstacles.append(envelope(ref, side, "courtyard", polygon, pose))
        face = value(footprint, "layer")[0]
        if footprint[1] == SEED_SOCKET:
            for label, bounds in (("Seed3 body", SEED_BODY), ("Seed3 USB nose", SEED_USB_NOSE)):
                obstacles.append(envelope(label, face, "fitted module", rectangle(*bounds), pose))
        if footprint[1] == ALPHA_POT:
            # Reserve the nominal 12 mm washer projection from the assembly model.
            washer = circle((7.5, 2.5), (13.5, 2.5))
            obstacles.append(envelope(f"{ref} washer", face, "mounting washer", washer, pose))
        socket = DIP_SOCKET.fullmatch(footprint[1])
        if socket:
            # Bound the stocked 7.62 mm sockets, including body tolerance.
            pins_per_row = int(socket[1]) // 2
            end_margin = (2.54 + 0.25) / 2
            half_width = (10.16 + 0.25) / 2
            body = rectangle((3.81 - half_width, -end_margin),
                             (3.81 + half_width, (pins_per_row - 1) * 2.54 + end_margin))
            obstacles.append(envelope(f"{ref} socket", face, "DIP socket", body, pose))
    return references, obstacles


def read_glyph_paths(svg_path, references, side, origin):
    root = ET.parse(svg_path).getroot()
    strokes = {}

    def walk(node, width=0.0):
        style = node.attrib.get("style", "")
        stroke = re.search(r"stroke-width:\s*(" + SVG_NUM + ")", style)
        if stroke:
            width = float(stroke[1])
        elif "stroke-width" in node.attrib:
            width = float(node.attrib["stroke-width"])

        if node.attrib.get("class") == "stroked-text":
            ref = node.findtext(SVG_NS + "desc")
            if ref not in references or value(references[ref], "layer") != f"{side}.SilkS":
                return
            output = strokes.setdefault(ref, [])
            for path in node.findall(SVG_NS + "path"):
                d = path.attrib["d"]
                rest = SVG_LINE.sub("", d).strip()
                if rest:
                    raise ValueError(f"unsupported KiCad SVG stroke for {ref}: {rest}")
                point = None
                for command, x, y in SVG_LINE.findall(d):
                    current = (float(x) + origin[0], float(y) + origin[1])
                    if command == "L" and point is not None:
                        output.append((point, current, width / 2))
                    point = current
            return

        for sub in node:
            walk(sub, width)

    walk(root)
    return strokes


def point_segment_distance(point, start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    x, y = point[0] - start[0], point[1] - start[1]
    length_sq = dx*dx + dy*dy
    t = max(0.0, min(1.0, (dx*x + dy*y) / length_sq)) if length_sq else 0.0
    return math.hypot(x - t*dx, y - t*dy)


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def inside(point, polygon):
    x, y = point
    enclosed = False
    for start, end in zip(polygon, polygon[1:] + polygon[:1]):
        if (start[1] > y) != (end[1] > y):
            x_intersection = start[0] + (y - start[1]) * (end[0] - start[0]) / (end[1] - start[1])
            if x_intersection > x:
                enclosed = not enclosed
    return enclosed


def stroke_overlaps(start, end, radius, obstacle):
    left, top, right, bottom = obstacle["bbox"]
    if (
        max(start[0], end[0]) + radius < left
        or min(start[0], end[0]) - radius > right
        or max(start[1], end[1]) + radius < top
        or min(start[1], end[1]) - radius > bottom
    ):
        return False
    polygon = obstacle["points"]
    if inside(start, polygon) or inside(end, polygon):
        return True
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        if cross(start, end, a) * cross(start, end, b) < 0 and cross(a, b, start) * cross(a, b, end) < 0:
            return True
        if min(
            point_segment_distance(start, a, b),
            point_segment_distance(end, a, b),
            point_segment_distance(a, start, end),
            point_segment_distance(b, start, end),
        ) <= radius:
            return True
    return False


def label_bounds(strokes):
    return (
        min(min(a[0], b[0]) - r for a, b, r in strokes),
        min(min(a[1], b[1]) - r for a, b, r in strokes),
        max(max(a[0], b[0]) + r for a, b, r in strokes),
        max(max(a[1], b[1]) + r for a, b, r in strokes),
    )


def audit(board_path, plot_dir):
    board = parse_pcb(board_path)
    edge = [
        item for item in children(board, "gr_rect")
        if value(item, "layer") == "Edge.Cuts"
    ]
    if len(edge) != 1:
        raise ValueError("expected one rectangular Dev v1 Edge.Cuts outline")
    origin = tuple(map(min, zip(numbers(edge[0], "start"), numbers(edge[0], "end"))))
    references, obstacles = board_geometry(board)
    labels = []
    for side in SIDES:
        path = plot_dir / f"{board_path.stem}-{side}_Silkscreen.svg"
        side_obstacles = [item for item in obstacles if item["side"] == side]
        glyphs = read_glyph_paths(path, references, side, origin)
        expected = {
            ref for ref, prop in references.items()
            if value(prop, "layer") == f"{side}.SilkS"
            and "hide" not in prop
            and value(prop, "hide") != "yes"
            and value(child(prop, "effects"), "hide") != "yes"
        }
        if glyphs.keys() != expected:
            missing = ", ".join(sorted(expected - glyphs.keys()))
            unexpected = ", ".join(sorted(glyphs.keys() - expected))
            raise ValueError(f"{side} silkscreen export differs from the board. "
                             f"Missing: {missing or 'none'}. Unexpected: {unexpected or 'none'}.")
        for ref, strokes in sorted(glyphs.items()):
            if not strokes:
                raise ValueError(f"no plotted reference strokes found for {ref}")
            bounds = label_bounds(strokes)
            hits = sorted({
                item["ref"]
                for item in side_obstacles
                if any(stroke_overlaps(*stroke, item) for stroke in strokes)
            })
            labels.append(
                {"ref": ref, "side": side, "center": [(bounds[0] + bounds[2]) / 2,
                 (bounds[1] + bounds[3]) / 2], "bbox": bounds, "strokes": strokes,
                 "overlaps": hits}
            )
    if not labels:
        raise ValueError("no plotted references found")
    plotted = {label["ref"] for label in labels}
    return {"labels": labels, "obstacles": obstacles,
            "unprinted": sorted(references.keys() - plotted)}


def plot(board, target):
    local = target / board.name
    shutil.copyfile(board, local)
    project = board.with_suffix(".kicad_pro")
    if project.exists():
        shutil.copyfile(project, local.with_suffix(".kicad_pro"))
    result = subprocess.run(
        ["kicad-cli", "pcb", "export", "svg", "--output", str(target) + "/",
         "--layers", "F.Silkscreen,B.Silkscreen", "--mode-multi", "--fit-page-to-board",
         "--exclude-drawing-sheet", str(local)],
        capture_output=True, text=True,
    )
    if result.returncode:
        raise ValueError(f"KiCad SVG export failed: {result.stderr.strip()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path, nargs="?", default=DEFAULT_BOARD)
    parser.add_argument("--json", type=Path, help="write glyph and courtyard geometry in PCB millimeters")
    args = parser.parse_args()

    try:
        with tempfile.TemporaryDirectory(prefix="dev-v1-silk-") as directory:
            plots = Path(directory)
            plot(args.board, plots)
            result = audit(args.board, plots)
    except (OSError, ValueError, ET.ParseError) as error:
        parser.exit(2, f"Silkscreen courtyard check could not run: {error}\n")

    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n")
    overlaps = [label for label in result["labels"] if label["overlaps"]]
    counts = Counter(label["side"] for label in result["labels"])
    print(
        f"Checked {counts['F']} front and {counts['B']} back silkscreen references "
        f"against {len(result['obstacles'])} assembled envelopes. "
        f"{len(overlaps)} reference labels overlap. "
        f"{len(result['unprinted'])} references have no printed label."
    )
    for item in overlaps:
        print(f"{item['side']}.SilkS {item['ref']}: {', '.join(item['overlaps'])}")
    return 1 if overlaps else 0


if __name__ == "__main__":
    raise SystemExit(main())
