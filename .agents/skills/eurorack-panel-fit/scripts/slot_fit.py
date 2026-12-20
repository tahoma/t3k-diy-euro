"""Check a rectangular tab against a finished round-ended slot, in mm."""

import argparse
import math
from itertools import product


def clearance(tab, center, angle, start, end, width):
    """Signed minimum corner clearance. Start and end are cutter centers."""
    if not all(map(math.isfinite, (*tab, *center, angle, *start, *end, width))):
        raise ValueError("coordinates, angle and dimensions must be finite")
    if min(*tab, width) <= 0:
        raise ValueError("tab dimensions and finished width must be positive")

    # Work relative to the tab center. A circular hole has a point for a path.
    ax, ay = start[0] - center[0], start[1] - center[1]
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    ux, uy = (dx / length, dy / length) if length else (0, 0)
    theta = math.radians(angle % 360)
    c, s = math.cos(theta), math.sin(theta)
    worst = 0.0
    for i, j in product((-0.5, 0.5), repeat=2):
        x = i * tab[0] * c - j * tab[1] * s - ax
        y = i * tab[0] * s + j * tab[1] * c - ay
        along = min(length, max(0, x * ux + y * uy))
        distance = math.hypot(x - along * ux, y - along * uy)
        if not math.isfinite(distance):
            raise ValueError("coordinates exceed the calculation range")
        worst = max(worst, distance)
    gap = width / 2 - worst
    return 0.0 if abs(gap) < 1e-12 else gap


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tab", type=float, nargs=2, required=True, metavar=("X_SIZE", "Y_SIZE"))
    parser.add_argument("--center", type=float, nargs=2, default=(0, 0), metavar=("X", "Y"),
                        help="tab center, default 0 0")
    parser.add_argument("--angle", type=float, default=0, help="tab rotation from +X toward +Y in degrees")
    for endpoint in ("start", "end"):
        parser.add_argument("--" + endpoint, type=float, nargs=2, required=True, metavar=("X", "Y"),
                            help="cutter center at the " + endpoint + " of travel")
    parser.add_argument("--width", type=float, required=True, help="finished slot or hole width")
    parser.add_argument("--allowance", type=float, default=0, help="required radial reserve in mm")
    args = parser.parse_args(argv)
    if not math.isfinite(args.allowance) or args.allowance < 0:
        parser.error("allowance must be finite and nonnegative")
    try:
        gap = clearance(args.tab, args.center, args.angle, args.start, args.end, args.width)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Clearance (mm): {gap:+.6f}")
    print(f"After allowance (mm): {gap - args.allowance:+.6f}")
    if gap <= 0:
        print("Interference" if gap < 0 else "Touching")
        return 1
    if gap + 1e-12 < args.allowance:
        print("Insufficient allowance")
        return 1
    print("Clear for supplied geometry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
