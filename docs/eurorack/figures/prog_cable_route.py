"""Short side-exit cable envelope for the PROG clearance study.

The centerlines use millimetres from panel center, top and face. They
specify a target free span and test poses. A measured stock assembly and
its natural installed shape are separate checks.
"""

from math import cos, dist, pi, sin, sqrt


BEND_RADIUS = 8.6
JACKET_RADIUS = 2.2
FREE_SPAN = 72.0
FIRST_FLEX = 26.591
FRONT_Y = 20.25
PORT_X, PORT_Y, PORT_DEPTH = 8.5187, 46.47875, 35.191
SIDE_EXIT_X, SIDE_EXIT_Y = 2.0, 41.75
PANEL_DATUM = (114.0, 22.0)
PROCESSOR_RECT = (94.5, 30.0, 133.5, 143.0)
LOCAL_POCKET = (124.98, 36.25, 133.5, 48.25)
OLD_CUT = ((133.50, 35.00), (125.33, 35.00), (125.33, 43.00), (116.91, 43.00),
           (116.91, 80.20), (128.09, 80.20), (128.09, 49.50), (133.50, 49.50))


def restored_sections():
    """Return disjoint native XY rectangles restored by the local pocket."""
    return (
        (125.33, 35.00, 133.50, 36.25),
        (116.91, 43.00, 124.98, 48.25),
        (116.91, 48.25, 133.50, 49.50),
        (116.91, 49.50, 128.09, 80.20),
    )


def _piecewise_route(front_x, withdrawal, left):
    r = BEND_RADIUS
    q = pi / 2
    diagonal = r / sqrt(2)
    top_depth = FIRST_FLEX + r
    turn_y = FRONT_Y - r
    end_y = SIDE_EXIT_Y - withdrawal
    bend_approach_x = front_x - r
    top_x = front_x - diagonal
    top_y = FRONT_Y - diagonal
    if not left <= min(bend_approach_x, SIDE_EXIT_X) or end_y - turn_y < 2 * r:
        raise ValueError('The local cable bend has insufficient room')

    def sample(curve):
        return [curve(i / 48) for i in range(49)]

    sections = (
        sample(lambda t: (front_x - diagonal * (1 - cos(t*q)),
                          FRONT_Y - diagonal * (1 - cos(t*q)), FIRST_FLEX + r * sin(t*q))),
        sample(lambda t: (top_x + r * sin((1-t)*q/2) - diagonal,
                          top_y + diagonal - r * cos((1-t)*q/2), top_depth)),
        [(bend_approach_x, turn_y, top_depth), (left, turn_y, top_depth)],
        sample(lambda t: (left - r * sin(t*q), turn_y + r * (1-cos(t*q)), top_depth)),
        [(left-r, turn_y+r, top_depth), (left-r, end_y-r, top_depth)],
        sample(lambda t: (left - r * cos(t*q), end_y - r + r * sin(t*q), top_depth)),
        [(left, end_y, top_depth), (SIDE_EXIT_X, end_y, top_depth)],
    )
    return [*sections[0], *(p for section in sections[1:] for p in section[1:])]


def route(front_x, withdrawal=0, length=FREE_SPAN):
    """Return the local centerline and X of the moving broad service bend."""
    if not 0 <= withdrawal <= 10:
        raise ValueError('The modeled withdrawal travel is 0 to 10 mm')
    datum = -2.0
    seed = _piecewise_route(front_x, withdrawal, datum)
    initial_length = sum(dist(a, b) for a, b in zip(seed, seed[1:]))
    left = datum - (length - initial_length) / 2
    return _piecewise_route(front_x, withdrawal, left), left


def write_study_outline(board_file):
    """Replace Edge.Cuts on a render-only copy of the Processor PCB."""
    import re
    from uuid import NAMESPACE_DNS, uuid5

    source = board_file.read_text()
    pattern = re.compile(r'^\t\(gr_line\n[\s\S]*?^\t\)\n', re.M)
    edges = [m[0] for m in pattern.finditer(source) if '(layer "Edge.Cuts")' in m[0]]
    x0, y0, x1, y1 = PROCESSOR_RECT
    prior = [(x0,y0), (x1,y0), *OLD_CUT, (x1,y1), (x0,y1)]
    def polygon_edges(points):
        return {tuple(sorted(edge)) for edge in zip(points, points[1:] + points[:1])}

    def endpoints(line):
        pairs = re.findall(r'\((?:start|end) ([\d.]+) ([\d.]+)\)', line)
        return tuple(sorted(tuple(map(float, pair)) for pair in pairs))

    if {endpoints(line) for line in edges} != polygon_edges(prior):
        raise ValueError('The native Processing outline changed. Review the study pocket.')
    for edge in edges:
        source = source.replace(edge, '', 1)
    left, upper, right, lower = LOCAL_POCKET
    vertices = [(x0,y0), (x1,y0), (right,upper), (left,upper), (left,lower),
                (right,lower), (x1,y1), (x0,y1)]
    outline = []
    for i, ((x,y),(a,b)) in enumerate(zip(vertices, vertices[1:] + vertices[:1])):
        tag = uuid5(NAMESPACE_DNS, f't3k-short-prog-render-edge-{i}')
        outline.append(f'\t(gr_line\n\t\t(start {x} {y})\n\t\t(end {a} {b})\n'
                       f'\t\t(stroke (width 0.05) (type default))\n\t\t(layer "Edge.Cuts")\n'
                       f'\t\t(uuid "{tag}")\n\t)\n')
    if not source.endswith(')\n'):
        raise ValueError('Expected a complete native KiCad PCB')
    board_file.write_text(source[:-2] + ''.join(outline) + ')\n')


if __name__ == '__main__':
    from argparse import ArgumentParser
    from pathlib import Path

    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--processor-outline', required=True, type=Path,
                        help='render-only copy of the native Processing PCB')
    write_study_outline(parser.parse_args().processor_outline)
