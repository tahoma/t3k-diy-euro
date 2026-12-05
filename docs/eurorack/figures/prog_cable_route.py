"""Prescribed cable centerlines for the PROG clearance screen.

Coordinates are millimetres from panel center, top, and face. The solver
adjusts the prescribed bows to keep the same arc length at each test
position. Cable stiffness, springback, friction and retention are outside
this geometric model.
"""

from dataclasses import dataclass
from math import acos, cos, dist, hypot, pi, sin


RADIUS = 8.6
JACKET_RADIUS = 2.2
LENGTH = 300.0
FIRST_FLEX_DEPTH = 28.1
FRONT_Y = 20.25
PORT_X = 8.5187
PORT_Y = 46.47875
PORT_DEPTH = 35.19055
SEED_EXIT_Y = PORT_Y + 3.0
SEED_EXIT_DEPTH = PORT_DEPTH - 10.1
BOTTOM_DEPTH = FIRST_FLEX_DEPTH + RADIUS
LEFT_X = -17.45
RIGHT_X = 15.65
TURN_Y = 117.10
ROUTE_DEPTHS = (25.09055, 27.75, BOTTOM_DEPTH)
AX = (1.0, 0.0, 0.0)
AY = (0.0, 1.0, 0.0)
AZ = (0.0, 0.0, 1.0)
NX = (-1.0, 0.0, 0.0)
NY = (0.0, -1.0, 0.0)
BOW_WINDOWS = ((14.5, 52.5), (53.0, 91.0))


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(v, amount):
    return tuple(amount * x for x in v)


@dataclass
class Path:
    points: list
    length: float = 0.0

    @classmethod
    def start(cls, xyz):
        return cls([tuple(xyz)])

    @property
    def end(self):
        return self.points[-1]

    def straight(self, end):
        self.length += dist(self.end, end)
        self.points.append(tuple(end))

    def arc(self, tangent, turn, theta=pi / 2):
        if theta < 1e-10:
            return
        start = self.end
        count = 48
        for i in range(1, count + 1):
            angle = theta * i / count
            self.points.append(add(start, scale(tangent, RADIUS * sin(angle)),
                                   scale(turn, RADIUS * (1 - cos(angle)))))
        self.length += RADIUS * theta

    def shift(self, dx, dz):
        deviation = hypot(dx, dz)
        if deviation < 1e-10:
            return
        normal = (dx / deviation, 0.0, dz / deviation)
        theta = acos(1 - deviation / (2 * RADIUS))
        self.arc(AY, normal, theta)
        self.arc(add(scale(AY, cos(theta)), scale(normal, sin(theta))),
                 add(scale(AY, sin(theta)), scale(normal, -cos(theta))), theta)

    def attach_reverse(self, tail):
        if dist(self.end, tail.end) > 1e-8:
            raise ValueError(f'Route endpoints differ: {self.end} and {tail.end}')
        self.points.extend(reversed(tail.points[:-1]))
        self.length += tail.length


def seed_tail(stroke):
    tail = Path.start((PORT_X, SEED_EXIT_Y - stroke, SEED_EXIT_DEPTH))
    tail.shift(11.10 - PORT_X, ROUTE_DEPTHS[1] - SEED_EXIT_DEPTH)
    tail.straight((11.10, 99.2, ROUTE_DEPTHS[1]))
    tail.shift(RIGHT_X - 11.10, BOTTOM_DEPTH - ROUTE_DEPTHS[1])
    tail.straight((RIGHT_X, TURN_Y, BOTTOM_DEPTH))
    return tail


def centerline(front_x, stroke=0.0, bow=0.0):
    path = Path.start((front_x, FRONT_Y, FIRST_FLEX_DEPTH))
    path.arc(AZ, NY)
    path.arc(NY, NX)
    path.straight((LEFT_X + RADIUS, FRONT_Y - 2 * RADIUS, BOTTOM_DEPTH))
    path.arc(NX, AY)
    for y_start, y_end in BOW_WINDOWS:
        width = 4 * RADIUS * sin(acos(1 - bow / (2 * RADIUS)))
        lead = (y_end - y_start - width) / 2
        if lead < 0:
            raise ValueError('The service bow exceeds its reserved Y span')
        path.straight((LEFT_X, y_start + lead, BOTTOM_DEPTH))
        path.shift(bow, 0)
        path.shift(-bow, 0)
        path.straight((LEFT_X, y_end, BOTTOM_DEPTH))
    path.straight((LEFT_X, TURN_Y, BOTTOM_DEPTH))
    path.arc(AY, AX)
    path.straight((RIGHT_X - RADIUS, TURN_Y + RADIUS, BOTTOM_DEPTH))
    path.arc(AX, NY)
    path.attach_reverse(seed_tail(stroke))
    return path


def route(front_x, stroke=0.0, length=LENGTH):
    baseline = centerline(front_x, stroke).length
    target = length - baseline
    if target < 0:
        raise ValueError(f'{length:.2f} mm of jacket cannot reach: the unbowed path is {baseline:.2f} mm')
    lo, hi = 0.0, 2 * RADIUS
    for _ in range(55):
        bow = (lo + hi) / 2
        theta = acos(1 - bow / (2 * RADIUS))
        bonus = 4 * 2 * RADIUS * (theta - sin(theta))
        if bonus < target:
            lo = bow
        else:
            hi = bow
    path = centerline(front_x, stroke, (lo + hi) / 2)
    if abs(path.length - length) > 1e-6:
        raise ValueError(f'Could not fit {length} mm of jacket in the two bows')
    return path, (lo + hi) / 2, baseline
