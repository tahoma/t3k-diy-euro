---
name: eurorack-parts-sourcing
description: Review a Eurorack module BOM for buildability, reconcile fitted references with purchase quantities, compare retail stock and actual order costs, and qualify component or cable substitutes. Use for sourcing, kit planning and BOM audits.
---

# Eurorack parts sourcing

State which revision, build mix, assembly options, destination, currency and
delivery window the answer covers. Take sourcing, assembly and approval rules
from the project. Distinguish a historical exercise from a live purchasing
decision. Identify the limiting part within the scope actually checked.

## Count what gets installed

1. Expand each requested variant into physical board copies, panels and
   loose hardware. Distinguish separate scenarios from a combined order.
   Include a shared board once per assembly that needs one. A fixture that
   reuses a board is a different scenario.
2. Reconcile native references against the population list in both directions.
   Key by revision, board, variant and reference. Resolve repeated symbols,
   interchangeable lands and mutually exclusive options to one stuffing
   decision. Record DNP (do not populate), PCB-only features and explicit
   overrides. Show omissions, duplicates and conflicting sources before
   relying on totals. Keep first-stage purchases separate from full builds.
3. Expand a position into its purchased pieces. A socket can be fitted
   under an absent IC. One footprint can need two strips. Check both halves
   of each mate, shunts, knobs, nuts, washers, supports and panel hardware.
   Give loose items their own identifiers. Check what ships in each pack
   before adding accessories. Reconcile accessory counts against compatible
   hosts, especially when a variant mixes part families. Count a complete
   terminated cable once, plus separately purchased mounts or mating parts.
4. Keep references and per-assembly counts behind each order line. Multiply
   by the build mix and add explicit spares. Pool identical approved parts
   before applying minimums. Allocate usable stock on hand once. Split
   packaging or suppliers only with separate quantities and terms.
   Keep the original and replacement scenarios separate.

## Check the offer

For every line, retain manufacturer, full MPN including suffixes, vendor
and exact order code, selected options, dated link or quote, ship-to region,
currency, stock ready to ship, lead time, minimum, increment, pack contents,
price breaks and fees. Mark missing evidence unknown. Verify the selected
configuration can actually ship in the needed quantity. Record the exact
length, termination or orientation behind a generic URL. Flag ambiguous
configurations and missing drawings. Keep forecast receipts separate from
stock. Check for shared inventory before combining listings.

Count sale units consistently. A listing priced per piece with a reel
minimum differs from a listing priced per reel. Round the net demand up
to whole sale units, then meet the minimum and increment. Apply the tier
for the **ordered quantity**. Compare the next breaks too, since buying
more can reduce cash outlay. Check the rounded order against stock. Identify
the limiting line and test one more complete build at the stock boundary.

Use [order_line.py](scripts/order_line.py) for one pooled offer with
all-units pricing. This example runs from the skill folder with Python 3.

```sh
python3 scripts/order_line.py --need 17 --on-hand 2 --pack 2 --moq 3 \
  --multiple 2 --stock 12 --price 1=1.20 --price 10=0.90
```

Need and on-hand count **pieces**. Pack is pieces per sale unit.
Minimum, stock, breaks and multiples count sale units. Multiples start
at zero. Prices apply to every sale unit in the line. Use `--fee` only
for a fixed line charge. The example needs eight packs at 9.60 total,
or ten for 9.00 with five pieces left. Keep surplus purchases optional.
Exit 0 means stock covers the minimum order or no purchase is needed.
Exit 1 means short or unknown stock (`short_sale_units` is null for
unknown). Treat those totals as estimates. `pieces_left` is the buyer's
surplus if filled. The seller retains stock minus sale units bought.
Exit 2 rejects invalid inputs. Label any assumed pack rules or flat prices.
For other pricing rules use the supplier's arithmetic and show the terms.

For installed cost, use the fitted count times the effective price per
piece at the selected tier. Show spares and any valuation of existing
inventory separately. Sum cash totals per vendor and currency. Check
the vendor's minimum basket value before assuming the order can ship.
Apply shipping, tax, duties and one-time charges at the correct scope.
Separate priced subtotals from unknown costs. Report cash needed now,
leftovers and shortages alongside installed cost. Recheck live terms
before relying on a quote.

## Assess replacements

A second seller of the identical MPN is another source. For a changed
suffix check the manufacturer's ordering table for packing, grade, finish
or geometry changes. Compare a different part at the actual references.

- Check function under the circuit's operating limits, including ratings,
  tolerance, drift, leakage or contact behavior as relevant.
- Map each physical pin, polarity, switched contact and mating orientation.
  Compare the land pattern, pitch, holes and solder access with the board.
- Check the original and substitute at both installed extremes using
  dimensioned drawings or measured parts.
  Include panel reach, nut engagement, board gap, neighboring bodies and
  the insertion path. For cables check both ends, wiring and ratings,
  orientation, usable length, boots, bend clearance and strain relief.

Record the first incompatibility or missing proof. Distinguish an approved
part for a specific use, an unverified candidate and a redesign. A lower
price cannot qualify a part. End with the quantities that can be supported,
the evidence still needed and the smallest check that would settle each
open decision.
