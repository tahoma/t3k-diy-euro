"""Calculate steady demand on independent supply trees for one operating mode."""

import argparse
from decimal import Decimal
from fractions import Fraction
from graphlib import TopologicalSorter
import json
import math


def number(token):
    # Exact ratios keep a load exactly at its limit from appearing over budget.
    value = Decimal(token)
    if not value:
        return Fraction(0)
    if not math.isfinite(float(value)) or not float(value):
        raise ValueError(f"invalid number {token}")
    return Fraction(value)


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if not key.strip() or key in obj:
            raise ValueError(f"empty or duplicate name {key!r}")
        obj[key] = value
    return obj


def validate(name, rail, rails):
    allowed = {"v", "loads_ma", "limit_ma", "parent", "iq_ma", "efficiency"}
    if not isinstance(rail, dict):
        raise ValueError(f"{name}: expected a rail object")
    if rail.keys() - allowed:
        raise ValueError(f"{name}: unknown fields {sorted(rail.keys() - allowed)}")
    if not isinstance(rail.get("v"), Fraction) or not rail["v"]:
        raise ValueError(f"{name}: v must be a nonzero signed voltage")
    if not isinstance(rail.get("loads_ma"), dict):
        raise ValueError(f"{name}: loads_ma must map each local load to mA or null")

    for label, current in rail["loads_ma"].items():
        if current is not None and (not isinstance(current, Fraction) or current < 0):
            raise ValueError(f"{name}/{label}: expected nonnegative mA or null")
    for key in ("limit_ma", "iq_ma"):
        if key in rail and (not isinstance(rail[key], Fraction) or rail[key] < 0):
            raise ValueError(f"{name}: {key} must be nonnegative")
    methods = rail.keys() & {"iq_ma", "efficiency"}
    if "parent" not in rail:
        if methods:
            raise ValueError(f"{name}: conversion requires a parent")
        return
    if not isinstance(rail["parent"], str) or rail["parent"] not in rails:
        raise ValueError(f"{name}: unknown parent")
    if len(methods) != 1:
        raise ValueError(f"{name}: specify either iq_ma or efficiency")
    if "efficiency" in rail:
        eta = rail["efficiency"]
        if not isinstance(eta, Fraction) or not 0 < eta <= 1:
            raise ValueError(f"{name}: require 0 < efficiency <= 1")


def budget(rails):
    if not isinstance(rails, dict) or not rails:
        raise ValueError("expected a nonempty object keyed by rail name")
    children = {name: [] for name in rails}
    for name, rail in rails.items():
        validate(name, rail, rails)
        if "parent" in rail:
            children[rail["parent"]].append(name)

    results = {}
    # Pass each child's known input contribution up once, even for partial totals.
    upstream = {}
    overload = False
    for name in TopologicalSorter(children).static_order():
        rail = rails[name]
        loads = rail["loads_ma"].values()
        known = sum(ma for ma in loads if ma is not None)
        known += sum(upstream[child] for child in children[name])
        complete = None not in loads and all(
            results[child]["total_ma"] is not None for child in children[name]
        )
        limit = rail.get("limit_ma")
        over = limit is not None and known > limit
        overload = overload or over

        incoming = loss = None
        if "parent" in rail:
            vin = rails[rail["parent"]]["v"]
            vout = rail["v"]
            if not 0 < vout / vin <= 1:
                raise ValueError(f"{name}: require same polarity and |Vout| <= |Vin|")
            if "efficiency" in rail:
                if complete and known == 0:
                    raise ValueError(f"{name}: model idle current on the parent instead")
                incoming = known * vout / vin / rail["efficiency"]
            else:
                incoming = known + rail["iq_ma"]
            upstream[name] = incoming
            loss = abs(vin) * incoming - abs(vout) * known

        results[name] = {
            "known_ma": known,
            "total_ma": known if complete else None,
            "margin_ma": limit - known if complete and limit is not None else None,
            "input_ma": incoming if complete else None,
            "loss_mw": loss if complete else None,
            "over_limit": over if limit is not None and (complete or over) else None,
        }
    return results, overload


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Exit 1 for known overloads, 2 for invalid data, 0 otherwise. "
               "Check null totals for missing loads even on exit 0.",
    )
    parser.add_argument("mode", type=argparse.FileType("r", encoding="utf-8"), nargs="?",
                        default="-", help="one JSON rail map (default stdin)")
    args = parser.parse_args()
    try:
        rails = json.load(args.mode, object_pairs_hook=unique_object,
                          parse_int=number, parse_float=number, parse_constant=number)
        results, overload = budget(rails)
        print(json.dumps(results, indent=2, default=float, allow_nan=False))
    except (ValueError, ArithmeticError, OSError, RecursionError) as error:
        parser.error(str(error))
    return int(overload)


if __name__ == "__main__":
    raise SystemExit(main())
