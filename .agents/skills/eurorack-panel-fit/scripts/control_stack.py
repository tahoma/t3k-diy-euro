"""Calculate axial gaps for a panel-clamped, straight-lead through-hole part."""

import argparse
from decimal import Decimal, InvalidOperation
from typing import NamedTuple, Optional


class Dimension(NamedTuple):
    nominal: Decimal
    low: Optional[Decimal] = None
    high: Optional[Decimal] = None

    def __sub__(self, other):
        nominal = self.nominal - other.nominal
        if self.low is None or other.low is None:
            return Dimension(nominal)
        return Dimension(nominal, self.low - other.high, self.high - other.low)


def dimension(value):
    try:
        values = [Decimal(field) for field in value.split(",")]
    except InvalidOperation:
        raise argparse.ArgumentTypeError("expected decimal dimensions in mm") from None
    if any(not x.is_finite() or x < 0 for x in values):
        raise argparse.ArgumentTypeError("dimensions must be finite and nonnegative")
    if len(values) == 1:
        return Dimension(values[0])
    if len(values) == 3 and values[0] <= values[1] <= values[2]:
        low, nominal, high = values
        return Dimension(nominal, low, high)
    raise argparse.ArgumentTypeError("expected nominal or min,nominal,max in order")


def report(label, value):
    bounds = "limits unknown" if value.low is None else f"min {value.low}, max {value.high}"
    print(f"{label} (mm): nominal {value.nominal}, {bounds}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Use min,nominal,max in mm for independent limits or nominal alone if unknown.",
    )
    for name, meaning in (
        ("spacing", "panel back to PCB front"),
        ("body", "seating shoulder to body bottom"),
        ("spacer", "panel back to shoulder (0,0,0 if absent)"),
        ("lead", "lead length below body"),
        ("pcb", "finished PCB thickness"),
    ):
        parser.add_argument("--" + name, type=dimension, required=True, help=meaning)
    parser.add_argument("--bushing", type=dimension, help="shoulder to bushing end")
    parser.add_argument("--panel", type=dimension, help="finished local panel thickness")
    args = parser.parse_args()
    if (args.bushing is None) != (args.panel is None):
        parser.error("supply --bushing and --panel together")

    gap = args.spacing - args.body - args.spacer
    report("Body gap", gap)
    report("Lead projection", args.lead - gap - args.pcb)
    if args.bushing is not None:
        report("Gross bushing exposure", args.bushing - args.spacer - args.panel)


if __name__ == "__main__":
    main()
