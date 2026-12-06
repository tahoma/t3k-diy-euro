"""Draw interlocking boteh, vines and blossoms as filled front copper."""

import math

from shapely import LineString, Point, Polygon, box, union_all
from shapely.affinity import affine_transform
from shapely.ops import substring


EDGE_SETBACK_MM = 0.60
COPPER_GAP_MM = 0.25
# Reserve space for curve flattening, polygon simplification and CAD rounding.
DRAWING_MARGIN_MM = 0.02
MIN_RUN_MM = 0.75

# Each boteh placement is (fraction of panel width, height in mm, angle,
# magnification, mirror). Motifs near the edges deliberately run off the
# plate. Earlier motifs continue in front of later ones at their overlaps.
BOTEH = (
    (0.69, 20.8, 43, 1.22, False),
    (0.14, 42.6, -23, 1.66, True),
    (0.80, 59.7, 18, 1.74, False),
    (0.25, 84.5, -151, 1.47, True),
    (0.70, 104.1, 54, 1.58, False),
    (0.19, 124.9, -65, 1.28, True),
    (0.96, 127.0, 158, 1.03, False),
    (0.01, 16.5, 145, 1.02, False),
    (0.59, -0.4, -39, 1.32, True),
    (0.15, 65.5, 70, 1.11, False),
    (0.97, 83.0, -122, 1.24, True),
    (0.06, 104.0, 18, 1.09, False),
    (0.53, 74.1, -36, 0.86, True),
)

# The contour starts at the top of the bent tip and circles the broad base.
OUTLINE = ((6.20, -9.90), (
    ((4.30, -10.42), (1.57, -8.93), (-0.66, -7.04)),
    ((-4.17, -4.03), (-7.22, -0.42), (-7.55, 2.60)),
    ((-8.22, 7.44), (-4.30, 10.25), (0.28, 9.64)),
    ((4.39, 9.10), (6.84, 5.99), (6.00, 2.85)),
    ((5.42, 0.19), (2.67, -0.44), (1.77, -1.74)),
    ((0.51, -3.55), (3.12, -6.57), (6.20, -9.90)),
))
CORE_VINE = ((1.83, 6.25), (
    ((-1.04, 7.22), (-4.66, 6.04), (-4.54, 2.93)),
    ((-4.47, 0.89), (-2.92, -1.73), (-1.21, -3.14)),
    ((-2.92, -0.07), (-2.43, 1.99), (-0.08, 2.43)),
    ((1.32, 2.69), (2.46, 3.34), (2.52, 4.36)),
    ((2.59, 5.12), (1.87, 5.59), (1.21, 5.31)),
))
VINE = ((-3.6, 10.0), (
    ((-4.7, 6.3), (-2.5, 1.6), (0.0, 0.0)),
    ((2.7, -2.0), (3.2, -5.0), (1.0, -6.6)),
    ((-0.6, -7.82), (-2.9, -6.3), (-1.7, -4.96)),
))
# Stems and blossoms occupy the gaps in the foreground silhouettes.
VINES = (
    (0.60, 6.0, -61, 0.73, True),
    (0.88, 13.0, 24, 0.75, False),
    (0.39, 30.5, 92, 1.13, False),
    (0.70, 41.7, -48, 1.13, True),
    (0.36, 60.0, 29, 0.83, True),
    (0.05, 72.3, 22, 1.03, False),
    (0.43, 94.2, -76, 1.10, False),
    (0.90, 92.1, 125, 0.68, True),
    (0.36, 110.3, 64, 0.98, True),
    (0.57, 124.8, -45, 1.16, False),
    (1.01, 116.5, 18, 0.93, True),
)
# Blossom placement uses (width fraction, height, radius, petal count, angle).
BLOSSOMS = (
    (0.46, 12.5, 1.8, 7, 12),
    (0.78, 9.0, 1.4, 6, 37),
    (0.44, 22.4, 2.9, 8, 11),
    (0.20, 25.4, 1.2, 6, 26),
    (0.93, 32.3, 2.5, 8, 19),
    (0.04, 31.7, 2.3, 7, 21),
    (0.54, 47.1, 1.9, 6, 15),
    (0.33, 49.4, 1.4, 6, 24),
    (0.95, 50.6, 1.3, 5, 13),
    (0.38, 67.2, 1.5, 6, 59),
    (0.04, 59.0, 1.6, 6, 8),
    (0.47, 76.3, 1.3, 6, 20),
    (0.56, 84.8, 2.3, 7, 10),
    (0.86, 99.5, 1.4, 6, 37),
    (0.04, 88.9, 2.1, 7, 4),
    (0.60, 114.2, 1.6, 6, 31),
    (0.40, 120.0, 2.2, 7, 48),
    (0.76, 120.0, 1.4, 5, 36),
    (0.86, 127.5, 1.3, 5, 15),
    (0.19, 113.3, 1.4, 6, 20),
)


def cubic_path(start, segments):
    """Evaluate the hand-drawn curves in artwork millimetres."""
    points = [start]
    for first, second, end in segments:
        for segment in range(1, 33):
            t = segment / 32
            u = 1 - t
            points.append(tuple(
                u**3 * a + 3 * u**2 * t * b + 3 * u * t**2 * c + t**3 * d
                for a, b, c, d in zip(start, first, second, end)
            ))
        start = end
    return LineString(points)


def pieces(geometry, kind):
    """Yield simple members of the requested geometry type."""
    if geometry.geom_type == kind and not geometry.is_empty:
        yield geometry
    elif hasattr(geometry, "geoms"):
        for member in geometry.geoms:
            yield from pieces(member, kind)


def placement(panel_width, spec):
    fraction, height, angle, scale, mirror = spec
    c = scale * math.cos(math.radians(angle))
    s = scale * math.sin(math.radians(angle))
    side = -1 if mirror else 1
    return (side * c, -s, side * s, c, fraction * panel_width, height)


class Copper:
    """Apply the actual machining boundaries and preserve copper spacing."""

    def __init__(self, allowed):
        self.allowed = allowed
        self.centerlines = {}
        self.shapes = []

    def stroke(self, path, width, detail_area=None):
        radius = width / 2
        margin = radius + DRAWING_MARGIN_MM
        if width not in self.centerlines:
            self.centerlines[width] = self.allowed.buffer(-margin)
        path = path.intersection(self.centerlines[width])
        if detail_area is not None:
            path = path.intersection(detail_area.buffer(-margin))
        if path.is_empty:
            return
        distance = radius + COPPER_GAP_MM + DRAWING_MARGIN_MM
        nearby = [
            shape.buffer(distance, quad_segs=8)
            for shape in self.shapes
            if shape.distance(path) < distance
        ]
        if nearby:
            path = path.difference(union_all(nearby))
        for segment in sorted(pieces(path, "LineString"), key=lambda run: -run.length):
            if segment.length >= MIN_RUN_MM:
                shape = segment.buffer(radius, quad_segs=8).simplify(0.006)
                self.add(shape, detail_area)

    def add(self, shape, detail_area):
        if (
            shape.geom_type == "Polygon"
            and shape.is_valid
            and not shape.interiors
            and self.allowed.covers(shape)
            and (detail_area is None or detail_area.covers(shape))
            and all(shape.distance(other) >= COPPER_GAP_MM + 0.005 for other in self.shapes)
        ):
            self.shapes.append(shape)

    def dot(self, center, radius, detail_area=None):
        shape = Point(center).buffer(radius, quad_segs=8)
        self.add(shape, detail_area)


def ring_point(ring, distance):
    return ring.interpolate(distance % ring.length).coords[0]


def open_ring(ring, gap, fraction):
    """Leave a small seam so a stroked ring is a simple KiCad polygon."""
    seam = ring.length * fraction
    first = substring(ring, seam + gap / 2, ring.length)
    second = substring(ring, 0, seam - gap / 2)
    return LineString([*first.coords, *list(second.coords)[1:]])


def scallops(area, spacing_mm):
    """Draw the inset embroidery as closely spaced, curved scallops."""
    ring = LineString(area.exterior.coords)
    side = 1 if area.exterior.is_ccw else -1
    count = max(1, round(ring.length / spacing_mm))
    pitch = ring.length / count
    for index in range(count):
        start = index * pitch + 0.30
        points = []
        for step in range(15):
            t = step / 14
            progress = start + t * (pitch - 0.60)
            x, y = ring_point(ring, progress)
            before, after = (ring_point(ring, progress + d) for d in (-0.16, 0.16))
            dx, dy = after[0] - before[0], after[1] - before[1]
            length = math.hypot(dx, dy)
            wave = 0.35 * math.sin(math.pi * t)
            points.append((x - side * dy / length * wave, y + side * dx / length * wave))
        yield LineString(points)


def ornamented_boteh(copper, body, transform, obscured, index):
    visible = body.buffer(0.28).difference(obscured)
    copper.stroke(open_ring(LineString(body.exterior.coords), 0.62, 0.122 + index * 0.049),
                  0.34, visible)
    for inset in (0.83, 2.89):
        for ring_area in pieces(body.buffer(-inset), "Polygon"):
            ring = LineString(ring_area.exterior.coords)
            if ring.length > 5:
                copper.stroke(open_ring(ring, 0.60, 0.147 + index * 0.046), 0.28, visible)
    for ring_area in pieces(body.buffer(-1.60), "Polygon"):
        for arc in scallops(ring_area, 1.61):
            copper.stroke(arc, 0.27, visible)

    core = visible.intersection(body.buffer(-3.10))
    if core.is_empty:
        return
    copper.stroke(affine_transform(cubic_path(*CORE_VINE), transform), 0.29, core)
    blossom = affine_transform(Point((-0.20, 4.85)), transform)
    flower(copper, *blossom.coords[0], 1.05, 5, index * 29, core)
    for x, y in ((-2.45, 3.28), (0.90, 3.10), (-2.66, 5.21), (0.11, 6.69), (2.18, 4.90)):
        center = affine_transform(Point(x, y), transform)
        copper.dot(center.coords[0], 0.18, core)


def flower(copper, x, y, radius, petals, angle, detail_area):
    phase = math.radians(angle)
    points = []
    for index in range(petals * 14 + 1):
        spin = 2 * math.pi * index / (petals * 14)
        r = radius * (0.78 + 0.22 * math.cos(petals * spin))
        points.append((x + r * math.cos(spin + phase), y + r * math.sin(spin + phase)))
    copper.stroke(open_ring(LineString(points), 0.62, 0.35), 0.28, detail_area)
    copper.dot((x, y), 0.21 if radius <= 1.4 else 0.30, detail_area)


def leaf(copper, x, y, theta, length, detail_area):
    blade = cubic_path((0.0, 0.0), (
        ((0.12, -0.63), (0.94, -0.71), (length, 0.0)),
        ((length * 0.63, 0.34), (0.54, 0.59), (0.16, 0.43)),
    ))
    c, s = math.cos(theta), math.sin(theta)
    copper.stroke(affine_transform(blade, (c, -s, s, c, x, y)), 0.28, detail_area)


def botanical_spray(copper, transform, detail_area):
    stem = affine_transform(cubic_path(*VINE), transform)
    copper.stroke(stem, 0.29, detail_area)
    for index, position in enumerate((0.07, 0.16, 0.26, 0.36, 0.50, 0.63, 0.74)):
        distance = stem.length * position
        x, y = stem.interpolate(distance).coords[0]
        before, after = (stem.interpolate(distance + d).coords[0] for d in (-0.10, 0.10))
        tangent = math.atan2(after[1] - before[1], after[0] - before[0])
        offset = tangent + (math.pi / 2 if index % 2 else -math.pi / 2)
        leaf(copper, x + 0.61 * math.cos(offset), y + 0.61 * math.sin(offset),
             (offset + tangent) / 2, 2.35 - 0.10 * index, detail_area)
    tip = stem.interpolate(stem.length).coords[0]
    copper.dot(tip, 0.25, detail_area)


def copper_pattern(width_mm, height_mm, keepouts):
    """Return filled F.Cu polygons in face-up xy panel millimetres.

    Incoming aperture keepouts include the machining setback. The rendering
    order masks motifs and vines at the edges of shapes drawn above them.
    There are no solder mask openings associated with this artwork.
    """
    allowed = box(EDGE_SETBACK_MM, EDGE_SETBACK_MM,
                  width_mm - EDGE_SETBACK_MM, height_mm - EDGE_SETBACK_MM)
    if keepouts:
        allowed = allowed.difference(union_all([Polygon(ring) for ring in keepouts]))
    copper = Copper(allowed)
    base = Polygon(cubic_path(*OUTLINE).coords)
    drawn = []
    for index, spec in enumerate(BOTEH):
        transform = placement(width_mm, spec)
        body = affine_transform(base, transform)
        ornamented_boteh(copper, body, transform, union_all(drawn), index)
        drawn.append(body.buffer(0.50))

    backdrop = allowed.difference(union_all(drawn))
    for spec in VINES:
        botanical_spray(copper, placement(width_mm, spec), backdrop)
    for x, y, radius, petals, angle in BLOSSOMS:
        flower(copper, x * width_mm, y, radius, petals, angle, backdrop)

    return [list(shape.exterior.coords[:-1]) for shape in copper.shapes]
