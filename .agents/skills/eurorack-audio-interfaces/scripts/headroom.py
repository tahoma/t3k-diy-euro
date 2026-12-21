"""Compare loaded, source-referred AC gains with local voltage windows."""

import argparse
import json
import math
import sys


CREST = {"sine": math.sqrt(2), "triangle": math.sqrt(3), "square": 1.0}


def finite(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("expected finite numbers")
    return value


def levels(peak, crest):
    rms = peak / crest
    return {"peak_v": peak, "pp_v": 2 * peak, "rms_v": rms,
            "dBu": 20 * math.log10(rms / 0.775) if rms else None}


def screen(peak, crest, nodes):
    rows = {}
    ceilings = {}
    for name, gain, center, low, high in nodes:
        if not name.strip() or name in rows:
            raise ValueError("give each node a unique nonempty name")
        gain, center = finite(gain), finite(center)
        swing = finite(peak * abs(gain))
        if gain and not swing:
            raise ValueError("gain and source level underflow")
        row = rows[name] = levels(swing, crest)
        row.update(gain=gain, min_v=center - swing, max_v=center + swing)
        if low == high == "?":
            row.update(margin_v=None, source_peak_limit_v=None)
            continue
        low, high = finite(low), finite(high)
        if low >= high:
            raise ValueError("low must be below high")
        down, up = center - low, high - center
        available = min(down, up)
        # Compare AC excursions around the local DC point, even after AC coupling.
        margin = available - swing
        if math.isclose(available, swing, rel_tol=1e-12):
            margin = 0.0
        if gain and available >= 0:
            ceilings[name] = available / abs(gain)
        row.update(margin_v=margin, limiting_side="low" if down < up else
                   "high" if up < down else "both",
                   source_peak_limit_v=ceilings.get(name))
    limit = min(ceilings.values(), default=None)
    limiting = [name for name, value in ceilings.items()
                if math.isclose(value, limit, rel_tol=1e-12)]
    over = [name for name, row in rows.items()
            if row["margin_v"] is not None and row["margin_v"] < 0]
    unknown = [name for name, row in rows.items() if row["margin_v"] is None]
    return {"source": levels(peak, crest), "nodes": rows, "limiting_known": limiting,
            "exceeded": over, "unknown": unknown}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wave", required=True, choices=CREST)
    group = parser.add_mutually_exclusive_group(required=True)
    for option in ("peak", "vpp", "rms"):
        group.add_argument("--" + option, type=float, help="symmetric AC amplitude in volts")
    parser.add_argument("--node", nargs=5, action="append", required=True,
                        metavar=("NAME", "GAIN", "DC", "LOW", "HIGH"),
                        help="total signed V/V from source, local DC and limits in V. "
                             "Use '?' '?' for unknown limits.")
    args = parser.parse_args()
    crest = CREST[args.wave]
    peak = args.peak
    if args.rms is not None:
        peak = args.rms * crest
    if args.vpp is not None:
        peak = args.vpp / 2
    try:
        if finite(peak) <= 0:
            raise ValueError("source level must be positive")
        result = screen(peak, crest, args.node)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, OverflowError) as error:
        parser.error(str(error))
    return 1 if result["exceeded"] else 3 if result["unknown"] else 0


if __name__ == "__main__":
    sys.exit(main())
