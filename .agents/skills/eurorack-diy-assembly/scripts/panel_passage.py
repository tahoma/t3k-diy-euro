"""Check one shared lateral displacement of a plate at a given lift, in mm."""

import argparse
from decimal import Decimal, InvalidOperation


def mm(value):
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise ValueError(f"invalid dimension {value!r}") from None
    if not number.is_finite():
        raise ValueError("dimensions must be finite")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", nargs=5, required=True, action="append",
                        metavar=("NAME", "PART_MIN", "PART_MAX", "HOLE_MIN", "HOLE_MAX"),
                        help="projected limits at the same stage, repeat for each part")
    parser.add_argument("--clearance", default="0", help="minimum clearance per edge in mm")
    parser.add_argument("--fixed", action="store_true", help="permit only zero lateral shift")
    args = parser.parse_args()
    ranges = {}
    try:
        gap = mm(args.clearance)
        if gap < 0:
            raise ValueError("clearance cannot be negative")
        for name, *dimensions in args.pair:
            if name in ranges:
                raise ValueError(f"duplicate pair {name!r}")
            left, right, start, end = map(mm, dimensions)
            if left >= right or start >= end:
                raise ValueError(f"{name}: both spans require min < max")
            # The moving opening [start + shift, end + shift] must cover the
            # fixed part [left - gap, right + gap] for every pair at once.
            ranges[name] = (right + gap - end, left - gap - start)
    except (ValueError, ArithmeticError) as error:
        parser.error(str(error))

    lo = max(low for low, high in ranges.values())
    hi = min(high for low, high in ranges.values())
    for name, (low, high) in ranges.items():
        limits = []
        if low == lo:
            limits.append("lower")
        if high == hi:
            limits.append("upper")
        label = f" (limits {' and '.join(limits)})" if limits else ""
        print(f"{name} requires shift >= {low} and <= {high} mm{label}")
    if lo > hi:
        print(f"No common shift. Shortfall {lo - hi} mm.")
        return 1
    if args.fixed and not lo <= 0 <= hi:
        print(f"Fixed path blocked. Nearest shift {min((lo, hi), key=abs)} mm.")
        return 1
    print(f"Common range [{lo}, {hi}] mm.")
    if lo == hi:
        print("Only one shift meets the specified clearance.")
    print("Candidate at this slice only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
