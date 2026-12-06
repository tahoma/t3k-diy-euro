#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.69.1", "shapely==2.1.2"]
# ///
"""Generate the native KiCad faceplates from the active bottom-PROG panel art."""

import argparse
import json
import math
import re
import runpy
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

from fontTools.misc.transform import Identity
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import polygonize, unary_union

from paisley import copper_pattern as paisley_pattern
from speaker_grille import copper_pattern as grille_pattern


HERE = Path(__file__).resolve().parent
CONCEPT = HERE.parents[1] / "panel" / "concept" / "wide-placement"
ORIGIN = 20
DRILL_MM = {"pot": 7.50, "encoder": 7.50, "cv": 6.40,
            "audio": 6.40, "gate": 6.40, "led": 2.70}
PROG_SCREW_MM = 2.20  # Prototype allowance for M2; measure the chosen cable.
CUTOUT_RADIUS_MM = 0.60  # Rounded window in the active panel illustration.
PLATE_RADIUS_MM = 0.65
APERTURE_COPPER_SETBACK_MM = 0.50
INK_CLASSES = {"panel-mark", "audio-jack-art", "gate-jack-art",
               "encoder-upper-outline", "panel-label"}


class PathRings(BasePen):
    """Flatten transformed SVG paths in the panel's millimetre coordinates."""

    def __init__(self, transform):
        super().__init__(None)
        self.transform = transform
        self.rings = []
        self.points = []

    def _moveTo(self, point):
        self.points = [self.transform.transformPoint(point)]

    def _lineTo(self, point):
        self.points.append(self.transform.transformPoint(point))

    def _qCurveToOne(self, control, end):
        start = self._getCurrentPoint()
        at_two_thirds = lambda first, second: tuple(
            a + (b - a) * 2 / 3 for a, b in zip(first, second)
        )
        self._curveToOne(at_two_thirds(start, control), at_two_thirds(end, control), end)

    def _curveToOne(self, control_1, control_2, end):
        start = self.points[-1]
        points = [start, *self.transform.transformPoints((control_1, control_2, end))]
        chord = LineString((points[0], points[-1]))
        flatness = max(chord.distance(Point(point)) for point in points[1:3])
        steps = max(2, math.ceil(math.sqrt(flatness / 0.001)))
        for step in range(1, steps + 1):
            t = step / steps
            weights = ((1 - t)**3, 3 * (1 - t)**2 * t, 3 * (1 - t) * t**2, t**3)
            self.points.append(tuple(sum(w * x for w, x in zip(weights, axis))
                                     for axis in zip(*points)))

    def _closePath(self):
        self.points.append(self.points[0])
        self._endPath()

    def _endPath(self):
        if len(self.points) >= 2:
            self.rings.append(self.points)
        self.points = []


def svg_transform(element, matrix):
    for name, args in re.findall(r"(\w+)\(([^)]*)\)", element.get("transform", "")):
        values = [float(value) for value in args.replace(",", " ").split()]
        if name == "translate":
            matrix = matrix.translate(*values)
        elif name == "scale":
            matrix = matrix.scale(*values)
        elif name == "rotate":
            angle, x, y = (values + [0, 0])[:3]
            matrix = matrix.translate(x, y).rotate(math.radians(angle)).translate(-x, -y)
        elif name == "matrix":
            matrix = matrix.transform(values)
        else:
            raise ValueError(f"Unsupported panel ink transform: {name}")
    if element.tag == "svg":
        x, y, width, height = map(float, element.get("viewBox").split())
        scale = min(float(element.get("width")) / width, float(element.get("height")) / height)
        inset_x = (float(element.get("width")) - scale * width) / 2
        inset_y = (float(element.get("height")) - scale * height) / 2
        matrix = matrix.translate(float(element.get("x")) + inset_x,
                                  float(element.get("y")) + inset_y).scale(scale).translate(-x, -y)
    return matrix


def fill_rings(rings, rule):
    closed = [[*ring, ring[0]] if ring[-1] != ring[0] else ring for ring in rings if len(ring) > 2]
    pieces = polygonize(unary_union([LineString(ring) for ring in closed]))
    filled = []
    for piece in pieces:
        px, py = piece.representative_point().coords[0]
        winding = 0
        for ring in closed:
            for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
                if (y1 <= py < y2) or (y2 <= py < y1):
                    if x1 + (py - y1) * (x2 - x1) / (y2 - y1) > px:
                        winding += 1 if y2 > y1 else -1
        if (winding % 2 if rule == "evenodd" else winding):
            filled.append(piece)
    return unary_union(filled)


def printed_ink(element, matrix=Identity, style=None, include=False):
    """Take only positive faceplate ink. Hardware and rear overlays are illustrative."""
    if element.tag in {"defs", "title", "mask"}:
        return []
    matrix = svg_transform(element, matrix)
    style = {**(style or {}), **element.attrib}
    include = include or bool(INK_CLASSES.intersection(element.get("class", "").split()))
    if include and element.tag in {"path", "polygon"}:
        if element.tag == "path":
            pen = PathRings(matrix)
            parse_path(element.get("d"), pen)
            rings = pen.rings
        else:
            points = [[float(value) for value in pair.split(",")]
                      for pair in element.get("points").split()]
            ring = matrix.transformPoints(points)
            rings = [[*ring, ring[0]]]
        shapes = []
        if style.get("fill", "black") == "#f5f5f2":
            shapes.append(fill_rings(rings, style.get("fill-rule")))
        if style.get("stroke") == "#f5f5f2":
            scale = math.hypot(matrix.xx, matrix.xy)
            width = float(style["stroke-width"]) * scale
            join = "round" if style.get("stroke-linejoin") == "round" else "mitre"
            shapes.append(unary_union([
                LineString(ring).buffer(width / 2, quad_segs=12, join_style=join)
                for ring in rings
            ]))
        return shapes

    return [shape for child in element for shape in printed_ink(child, matrix, style, include)]


def polygons(geometry):
    if geometry.geom_type == "Polygon":
        if geometry.area:
            yield geometry
    elif hasattr(geometry, "geoms"):
        for part in geometry.geoms:
            yield from polygons(part)


def filled_polygons(shapes):
    """KiCad filled graphics use one ring. Resolve any counters into adjacent faces."""
    for shape in shapes:
        for region in polygons(shape.simplify(0.002, preserve_topology=True)):
            if not region.interiors:
                yield region
                continue
            left, top, right, bottom = region.bounds
            # Run one horizontal cut through each counter. All strips share their cut
            # coordinates, making the positive ink contiguous in the plotted Gerber.
            cuts = [top, *sorted({Polygon(ring).representative_point().y
                                 for ring in region.interiors}), bottom]
            strips = [
                piece for y1, y2 in zip(cuts, cuts[1:])
                for piece in polygons(region.intersection(box(left, y1, right, y2)))
            ]
            if any(piece.interiors for piece in strips):
                raise ValueError("Silk polygon partition left an enclosed counter")
            yield from strips


def coord(point):
    return f"{point[0] + ORIGIN:.5f} {point[1] + ORIGIN:.5f}"


def stable_id(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "https://github.com/tahoma/t3k-diy-euro/" + name))


def draw_poly(vertices, layer, name):
    points = " ".join(f"(xy {coord(point)})" for point in vertices)
    return (f'  (gr_poly (pts {points}) (stroke (width 0) (type default))'
            f' (fill yes) (layer "{layer}") (uuid "{stable_id(name)}"))')


def edge_line(start, end, name):
    return (f'  (gr_line (start {coord(start)}) (end {coord(end)})'
            f' (stroke (width 0.05) (type default)) (layer "Edge.Cuts") (uuid "{stable_id(name)}"))')


def edge_arc(start, middle, end, name):
    return (f'  (gr_arc (start {coord(start)}) (mid {coord(middle)}) (end {coord(end)})'
            f' (stroke (width 0.05) (type default)) (layer "Edge.Cuts") (uuid "{stable_id(name)}"))')


def rounded_rect(x, y, width, height, radius, name):
    half_w, half_h = width / 2, height / 2
    top, bottom, left, right = y - half_h, y + half_h, x - half_w, x + half_w
    corner_offset = radius * (1 - 1 / math.sqrt(2))
    corners = [
        ((left, top + radius), (left + corner_offset, top + corner_offset), (left + radius, top)),
        ((right - radius, top), (right - corner_offset, top + corner_offset), (right, top + radius)),
        ((right, bottom - radius), (right - corner_offset, bottom - corner_offset), (right - radius, bottom)),
        ((left + radius, bottom), (left + corner_offset, bottom - corner_offset), (left, bottom - radius)),
    ]
    edges = []
    for index, (start, middle, end) in enumerate(corners):
        edges.append(edge_arc(start, middle, end, f"{name}/arc/{index}"))
        edges.append(edge_line(end, corners[(index + 1) % 4][0], f"{name}/line/{index}"))
    shape = box(left + radius, top + radius, right - radius, bottom - radius).buffer(radius, quad_segs=32)
    return edges, shape


def toggle_cutout(x, y, name):
    # E-Switch 200MSP1T1B1M2RE panel drawing. The flat faces down for up-for-FX.
    radius = 4.95 / 2
    flat = 4.55 - radius
    half_flat = math.sqrt(radius**2 - flat**2)
    left, right = (x - half_flat, y + flat), (x + half_flat, y + flat)
    edges = [
        edge_arc(left, (x, y - radius), right, name + "/arc"),
        edge_line(right, left, name + "/flat"),
    ]
    shape = Point(x, y).buffer(radius, quad_segs=32).intersection(box(x - radius, y - radius, x + radius, y + flat))
    return edges, shape


def drill_pad(name, x, y, width, height):
    shape = "circle" if width == height else "oval"
    dimensions = f"{width:.2f} {height:.2f}"
    cut = f"{height:.2f}" if shape == "circle" else f"oval {dimensions}"
    return (f'    (pad "" np_thru_hole {shape} (at {x:.5f} {y:.5f}) (size {dimensions})'
            f' (drill {cut}) (layers "*.Cu" "*.Mask") (uuid "{stable_id(name)}"))')


def apertures(variant, common, model, layout, width, height):
    """Keep router geometry, plated-state-independent drill sizes, and copper keepouts aligned."""
    pads, edges, shapes = [], [], {}

    def add_drill(identifier, x, y, width, height):
        pads.append(drill_pad(f"{variant}/{identifier}", x, y, width, height))
        shape = Point(x, y) if width == height else LineString(
            ((x - (width - height) / 2, y), (x + (width - height) / 2, y))
        )
        shapes[identifier] = shape.buffer(height / 2, quad_segs=32)

    def add_cutout(identifier, cut):
        outline, shape = cut
        edges.extend(outline)
        shapes[identifier] = shape

    inventory = {part["id"]: part for part in model["inventory"]}
    for part in layout["placements"]:
        identifier = part["id"]
        part = {**inventory[identifier], **part}
        if part.get("optional"):
            continue
        kind, x, y = part["kind"], part["x_mm"], part["y_mm"]
        name = f"{variant}/{identifier}"
        if kind in DRILL_MM:
            add_drill(identifier, x, y, DRILL_MM[kind], DRILL_MM[kind])
        elif kind == "toggle":
            add_cutout(identifier, toggle_cutout(x, y, name))
        elif kind == "display":
            add_cutout(identifier, rounded_rect(x, y, *common["PRESET_window_mm"],
                                                CUTOUT_RADIUS_MM, name))
        elif kind == "usb":
            width_mm, height_mm = reversed(common["PROG_aperture_mm"])
            add_cutout(identifier, rounded_rect(x, y, width_mm, height_mm, CUTOUT_RADIUS_MM, name))
            half_pitch = layout["prog_mount"]["screw_pitch_mm"] / 2
            for suffix, offset in (("left", -half_pitch), ("right", half_pitch)):
                add_drill(f"prog-screw-{suffix}", x + offset, y, PROG_SCREW_MM, PROG_SCREW_MM)
        else:
            raise ValueError(f"Missing fabrication geometry for {identifier} ({kind})")
    rack = layout["rack_mount"]
    for index, (x, y, slot_width) in enumerate(rack["slots"], 1):
        add_drill(f"rack-slot-{index}", x, y, slot_width, rack["slot_height_mm"])
    outer_edges, border = rounded_rect(width / 2, height / 2, width, height, PLATE_RADIUS_MM, variant)
    for name, shape in shapes.items():
        if not border.contains(shape):
            raise ValueError(f"Aperture {variant}/{name} leaves the plate")
    return outer_edges + edges, pads, shapes, border


BOARD_HEADER = """(kicad_pcb (version 20241229) (generator "t3k_fr4_panels")
  (general (thickness 1.6))
  (paper "USLetter")
  (title_block (title "{title} FR4 faceplate"))
  (layers
    (0 "F.Cu" signal)
    (2 "B.Cu" signal)
    (5 "F.SilkS" user "F.Silkscreen")
    (7 "B.SilkS" user "B.Silkscreen")
    (13 "F.Paste" user)
    (15 "B.Paste" user)
    (1 "F.Mask" user)
    (3 "B.Mask" user)
    (25 "Edge.Cuts" user))
  (setup
    (stackup
      (layer "F.SilkS" (type "Top Silk Screen") (color "White"))
      (layer "F.Mask" (type "Top Solder Mask") (color "Black") (thickness 0.01))
      (layer "F.Cu" (type "copper") (thickness 0.035))
      (layer "dielectric 1" (type "core") (thickness 1.51)
        (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
      (layer "B.Cu" (type "copper") (thickness 0.035))
      (layer "B.Mask" (type "Bottom Solder Mask") (color "Black") (thickness 0.01))
      (copper_finish "None")
      (dielectric_constraints no))
    (pad_to_mask_clearance 0)
    (aux_axis_origin 20 20)
    (grid_origin 20 20))"""


def svg_geometry(geometry, dx, dy):
    paths = []
    for shape in polygons(geometry):
        for ring in [shape.exterior, *shape.interiors]:
            points = " ".join(f"{x + dx:.3f} {y + dy:.3f}" for x, y in ring.coords[:-1])
            paths.append(f"M {points} Z")
    return " ".join(paths)


def panel_preview(border, holes, copper, ink, offset, copper_color):
    """Simulate the black mask over front copper for the side-by-side review drawing."""
    shift = (offset, 10)
    substrate = border.difference(unary_union(list(holes.values())))
    body_path = svg_geometry(substrate, *shift)
    copper_path = svg_geometry(unary_union([Polygon(points) for points in copper]), *shift)
    silk_path = svg_geometry(ink, *shift)
    return [
        f'  <path fill="#201f21" fill-rule="evenodd" d="{body_path}"/>',
        f'  <path fill="{copper_color}" fill-rule="evenodd" d="{copper_path}"/>',
        f'  <path fill="#f5f5f2" fill-rule="evenodd" d="{silk_path}"/>',
    ]


def board_drawing(
    variant, width, height, panel_spec, model, layout, common, offset, texture,
):
    edges, pads, holes, border = apertures(variant, common, model, layout, width, height)
    source_svg = panel_spec.panel_svg(model, layout, panel_spec.diagnostic(model, layout))
    ink = printed_ink(ET.fromstring(source_svg))
    ink_union = unary_union(ink)
    if not ink or not border.contains(ink_union):
        raise ValueError(f"{variant} artwork is missing or exceeds the plate")
    setback = {name: ink_union.distance(shape) for name, shape in holes.items()}
    for name, distance in setback.items():
        if distance < 0.25:
            print(f"{variant}: inherited ink clearance to {name} is {distance:.3f} mm")

    keepouts = [list(shape.buffer(APERTURE_COPPER_SETBACK_MM).exterior.coords)
                for shape in holes.values()]
    if texture == "grille":
        copper = grille_pattern(width, height, keepouts)
        copper_kind = "grille-copper"
        copper_color = "#2b292c"
    else:
        copper = paisley_pattern(width, height, keepouts)
        copper_kind = "copper"
        copper_color = "#302e31"
    if not copper:
        raise ValueError(f"{variant} copper artwork is missing")
    name = layout["panel_mark"]["name"]
    header = BOARD_HEADER.format(title=name)
    board = [
        header,
        *edges,
        f'  (footprint "Panel_NPTH" (layer "F.Cu") (at {ORIGIN} {ORIGIN})',
        f'    (uuid "{stable_id(variant + "/drills")}")'
        ' (attr board_only exclude_from_pos_files exclude_from_bom)',
        *pads,
        "  )",
        *(draw_poly(list(shape.exterior.coords)[:-1], "F.SilkS", f"{variant}/ink/{i}")
          for i, shape in enumerate(filled_polygons(ink))),
        *(draw_poly(points, "F.Cu", f"{variant}/{copper_kind}/{i}") for i, points in enumerate(copper)),
        ")",
        "",
    ]
    print(f"{variant}: {width:.2f} × {height:.2f} mm, {len(pads)} NPTH drills/slots, "
          f"{len(holes) - len(pads)} routed openings, {len(copper)} copper graphic polygons")
    return "\n".join(board), panel_preview(border, holes, copper, ink_union, offset, copper_color)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--concept-dir", type=Path, default=CONCEPT)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--texture", choices=("paisley", "grille"), default="paisley")
    arguments = parser.parse_args()
    grille = arguments.texture == "grille"
    out = arguments.output or (HERE / "speaker-grille" if grille else HERE)
    file_suffix = "-speaker-grille" if grille else ""
    preview_name = "fr4-speaker-grille-front-panels.svg" if grille else "fr4-front-panels.svg"
    source = runpy.run_path(str(arguments.concept_dir / "generate-bottom-prog.py"))
    baseline = source["read"]("layout-centers.json")
    study = source["read"]("bottom-prog.json")
    out.mkdir(parents=True, exist_ok=True)
    preview = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="110.84mm" height="148.5mm" '
        'viewBox="0 0 110.84 148.5" role="img" aria-labelledby="title description">',
        ('  <title id="title">euT3K Mono and euT3Ks Stereo FR4 faceplates with speaker grille weave</title>'
         if grille else '  <title id="title">euT3K Mono and euT3Ks Stereo FR4 faceplates</title>'),
        '  <desc id="description">Bare 8 HP and 10 HP front plates. Lighter black shows '
        'the copper under the black solder mask. Actual contrast depends on fabrication.</desc>',
        '  <rect width="110.84" height="148.5" fill="#e4e2e2"/>',
    ]
    offset = 6
    for variant in ("mono", "stereo"):
        model = source["panel_model"](variant, baseline, study)
        (layout,) = model["layouts"]
        stem = f'{layout["panel_mark"]["name"]}-{variant}{file_suffix}-panel'
        width = baseline[variant]["width_mm"]
        drawing, artwork = board_drawing(
            variant, width, baseline["height_mm"], source["panel"], model,
            layout, baseline["common"], offset, arguments.texture,
        )
        label = f'{layout["panel_mark"]["name"]} · {baseline[variant]["hp"]} HP {variant.title()}'
        preview.append(f'  <text x="{offset + width / 2:.2f}" y="144" text-anchor="middle" '
                       f'font-family="sans-serif" font-size="2.5" fill="#201f21">{label}</text>')
        preview.extend(artwork)
        offset += width + 8
        (out / f"{stem}.kicad_pcb").write_text(drawing)
        project = out / f"{stem}.kicad_pro"
        if not project.exists():
            project.write_text(json.dumps({"meta": {"filename": project.name, "version": 1}}, indent=2) + "\n")
    (out / preview_name).write_text("\n".join([*preview, "</svg>", ""]))


if __name__ == "__main__":
    main()
