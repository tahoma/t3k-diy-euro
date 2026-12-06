"""A paired-yarn diamond weave for solder-mask-covered panel copper."""

from math import ceil, sqrt

from shapely import LineString, Polygon, box, union_all
from shapely.affinity import affine_transform


PITCH_MM = 2.70
BAND_LENGTH_MM = 3.53
YARN_WIDTH_MM = 0.46
PAIR_OFFSET_MM = 0.38
COPPER_GAP_MM = 0.30
EDGE_SETBACK_MM = 0.60
ROUNDING_ALLOWANCE_MM = 0.02
MIN_RUN_MM = 0.75


def centerline(u, v, across):
    """Two yarns alternate lying over the perpendicular yarns."""
    half_run = (BAND_LENGTH_MM - YARN_WIDTH_MM) / 2
    if across:
        return LineString(((u - half_run, v), (u + half_run, v)))
    return LineString(((u, v - half_run), (u, v + half_run)))


def clipped_yarns(width_mm, height_mm, keepouts):
    radius = YARN_WIDTH_MM / 2
    allowed = box(EDGE_SETBACK_MM, EDGE_SETBACK_MM,
                  width_mm - EDGE_SETBACK_MM, height_mm - EDGE_SETBACK_MM)
    allowed = allowed.difference(union_all([Polygon(ring) for ring in keepouts]))
    center_area = allowed.buffer(-radius - ROUNDING_ALLOWANCE_MM)

    # Set the weave at 45° to the plate, with the pattern centered on its width.
    # Rotation after creating the bands keeps their width, pitch and gap constant.
    midpoint = width_mm / 2
    turn = sqrt(0.5)
    transform = (turn, -turn, turn, turn, midpoint, 0)
    reach = ceil((width_mm / 2 + height_mm) * turn / PITCH_MM) + 1
    for row in range(-reach, reach + 1):
        for column in range(-reach, reach + 1):
            u = column * PITCH_MM
            v = row * PITCH_MM
            across = (row + column) % 2 == 0
            for offset in (-PAIR_OFFSET_MM, PAIR_OFFSET_MM):
                yarn = (centerline(u, v + offset, across) if across
                        else centerline(u + offset, v, across))
                crop = affine_transform(yarn, transform).intersection(center_area)
                runs = (crop,) if crop.geom_type == "LineString" else getattr(crop, "geoms", ())
                # A keepout near tangency can split one yarn without leaving room
                # for two rounded ends. In that case keep the longer fragment.
                pieces = sorted((run for run in runs if run.geom_type == "LineString"
                                 and run.length >= MIN_RUN_MM), key=lambda run: -run.length)
                installed = []
                for run in pieces:
                    ink = run.buffer(radius, quad_segs=4)
                    if all(ink.distance(piece) >= COPPER_GAP_MM for piece in installed):
                        installed.append(ink)
                        yield ink


def copper_pattern(width_mm, height_mm, keepouts):
    """Return simple F.Cu polygons; there are no mask openings for the yarns."""
    return [list(shape.exterior.coords[:-1])
            for shape in clipped_yarns(width_mm, height_mm, keepouts)]
