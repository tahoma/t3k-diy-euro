"""Check the board gap against all facing housings and contact insertion limits."""

import argparse

from control_stack import dimension


def interval(body, reach, minimum, maximum, longest_reach=None):
    """Use the tallest body and shortest reach when checking limits in mm."""
    if longest_reach is None:
        longest_reach = reach
    return max(body, longest_reach - maximum), reach - minimum


def bounds(value):
    if value.low is None:
        return value.nominal, value.nominal
    return value.low, value.high


def common(intervals):
    return max(lo for lo, hi in intervals), min(hi for lo, hi in intervals)


def describe(low, high):
    if low > high:
        return f"empty (minimum {low}, maximum {high})"
    return f"{low} to {high}"


def margin(value):
    return f"{value:+f}" + (" FAIL" if value < 0 else "")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Supply GAP, BODY and REACH as min,nominal,max in mm or a nominal alone. "
               "Insertion limits are inclusive and each takes one value.",
    )
    parser.add_argument("--gap", required=True, type=dimension,
                        help="separation of facing board surfaces set by standoffs")
    parser.add_argument("--mate", required=True, action="append", nargs=5,
                        metavar=("LABEL", "BODY", "REACH", "MIN", "MAX"),
                        help="combined housing height, insertion at zero gap, "
                             "minimum and maximum allowed insertion. Repeat for each mate.")
    args = parser.parse_args(argv)
    gap = args.gap
    short, tall = bounds(gap)
    nominal, limited = [], []
    unknown = ["gap"] if gap.low is None else []
    for label, *fields in args.mate:
        try:
            body, reach, lower, upper = map(dimension, fields)
        except argparse.ArgumentTypeError as exc:
            parser.error(f"{label} {exc}")
        minimum, maximum = lower.nominal, upper.nominal
        if lower.low is not None or upper.low is not None or minimum > maximum:
            parser.error(f"{label} needs two single insertion limits with MIN <= MAX")
        for name, value in (("body", body), ("reach", reach)):
            if value.low is None:
                unknown.append(f"{label} {name}")

        nominal.append(interval(body.nominal, reach.nominal, minimum, maximum))
        _, body_max = bounds(body)
        reach_min, reach_max = bounds(reach)
        limited.append(interval(body_max, reach_min, minimum, maximum, reach_max))
        shallow, deep = reach_min - tall, reach_max - short
        print(f"{label} nominal gap (mm) {describe(*nominal[-1])}, "
              f"housing clearance {gap.nominal - body.nominal:+f}, "
              f"insertion {reach.nominal - gap.nominal}")
        print(f"  Insertion (mm) {shallow} to {deep}. Worst margins (mm) "
              f"housing {margin(short - body_max)}, "
              f"minimum insertion {margin(shallow - minimum)}, "
              f"maximum insertion {margin(maximum - deep)}")

    low, high = common(limited)
    print(f"Nominal common gap (mm) {describe(*common(nominal))}")
    print(f"Common gap at supplied limits (mm) {describe(low, high)}")
    print(f"Standoff range (mm) {short} to {tall}")
    if unknown:
        print(f"Limits unknown for {', '.join(unknown)}. Held at nominal for this comparison.")
    return int(short < low or tall > high)


if __name__ == "__main__":
    raise SystemExit(main())
