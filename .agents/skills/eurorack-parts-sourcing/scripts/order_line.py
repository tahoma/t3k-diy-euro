"""Price one pooled offer. Quantities at the seller are whole sale units."""

import argparse
from decimal import Decimal
import json
import re


def round_up(n, step):
    return (n + step - 1) // step * step


def amount(text):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", text):
        raise argparse.ArgumentTypeError("use a nonnegative decimal without a currency symbol")
    return Decimal(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--need", type=int, required=True, help="total pieces needed")
    parser.add_argument("--on-hand", type=int, default=0, help="usable pieces already owned")
    parser.add_argument("--pack", type=int, required=True, help="pieces in one sale unit")
    parser.add_argument("--moq", type=int, required=True, help="minimum sale units")
    parser.add_argument("--multiple", type=int, required=True, help="sale-unit increment from zero")
    parser.add_argument("--stock", type=int, help="available sale units")
    parser.add_argument("--price", action="append", required=True, metavar="Q=PRICE",
                        help="all-units price per sale unit starting at Q sale units, repeatable")
    parser.add_argument("--fee", type=amount, default=Decimal(0), help="flat charge for this line")
    args = parser.parse_args()
    if min(args.need, args.on_hand) < 0 or (args.stock is not None and args.stock < 0):
        parser.error("need, on-hand and stock cannot be negative")
    if min(args.pack, args.moq, args.multiple) < 1:
        parser.error("pack, moq and multiple must be positive")

    rates = {}
    for tier in args.price:
        start, _, price = tier.partition("=")
        if not re.fullmatch(r"[1-9][0-9]*", start) or int(start) in rates:
            parser.error("each break must start at a distinct positive integer")
        try:
            rates[int(start)] = amount(price)
        except argparse.ArgumentTypeError as exc:
            parser.error(str(exc))

    missing = max(0, args.need - args.on_hand)
    packs = round_up(missing, args.pack) // args.pack
    minimum = round_up(max(packs, args.moq), args.multiple) if missing else 0
    if minimum and min(rates) > minimum:
        parser.error("no price covers the minimum valid order")

    def quote(units):
        rate = rates[max(q for q in rates if q <= units)] if units else Decimal(0)
        cost = units * rate + (args.fee if units else 0)
        short = None if units and args.stock is None else max(0, units - (args.stock or 0))
        return {
            "sale_units": units,
            "pieces_bought": units * args.pack,
            "pieces_left": args.on_hand + units * args.pack - args.need,
            "price_per_unit": format(rate, "f"),
            "line_total": format(cost, "f"),
            "short_sale_units": short,
        }

    order = quote(minimum)
    result = {"minimum_order": order}
    # With nonnegative all-units prices, only the first valid quantity
    # at each higher break can improve the minimum order's total.
    if minimum and order["short_sale_units"] == 0:
        candidates = {round_up(q, args.multiple) for q in rates if q > minimum}
        best = order
        for units in sorted(candidates):
            if units > args.stock:
                break
            option = quote(units)
            if Decimal(option["line_total"]) < Decimal(best["line_total"]):
                best = option
        if best is not order:
            result["cheaper_in_stock_order"] = best
    print(json.dumps(result, indent=2))
    return 0 if order["short_sale_units"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
