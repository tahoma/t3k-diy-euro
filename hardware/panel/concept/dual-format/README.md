# One board in two orientations

Use the [4 HP layout reference](../../../../.agents/skills/eurorack-panel-fit/references/4hp-layouts.md)
to compare a new control inventory with these examples.

For panels with a single type of control, see the
[all-jack and all-knob comparisons](banks.md) and their
[actual-size proof](../../../../output/pdf/dual-format-banks.pdf).

For a future utility module, **four staggered pairs** allow a full name such as
`SHAPE.CV` under each jack in either format. **Six aligned pairs** work best with
a short `CV` label next to each parameter on 4 HP. There is enough height for two
lines there if every jack needs its own name. The example legends illustrate
lengths only. The euT3K and euT3Ks designs are unchanged.

[Three-page US Letter proof](../../../../output/pdf/dual-format-panels.pdf)
· [Editable fronts](faceplates.svg)
· [Legend details](legend-space.svg)
· [Side views](mounting.svg)

Print page 1 at 100% without fitting to the page. Measure the 50 mm bar.
Pages 2 and 3 enlarge the lettering and side views by 2× and 4× respectively.

![Four complete panels with the same hardware rotated clockwise within each pair](faceplates.png)

## Centers and rotation

Each arrangement has its own centered 19 × 108 mm board. Measure from its
upper left in portrait, looking from the front, with U rightward and V downward.
For pair index i starting at zero, the following centers are in mm.

| Layout         | Knob (U, V)           | Jack (U, V)            |
| -------------- | --------------------- | ---------------------- |
| Four staggered | (7.75, 7.25 + 27i)    | (12.25, 20.75 + 27i)   |
| Six aligned    | (4.25, 11.50 + 17i)   | (13.50, 11.50 + 17i)   |

The finished 4 HP panel is 20 × 128.50. Add (0.50, 10.25) to the board centers.
For the 111.40 × 39.65 Intellijel panel, rotate clockwise and place each center
at (109.70 − V, 10.325 + U). This puts the knobs above the jacks, with the first
pair on the right. The pointers turn with the board. Check pointer indexing
before adding scales or end marks.

Use one column of 5.4 × 3.2 rack slots at X7.46 on 4 HP and two at X7.44 and
X103.96 on 22 HP. Slot centers are 3 mm from top and bottom. The
[reference rail openings](../../../../.agents/skills/eurorack-panel-fit/references/rack-dimensions.md#one-assembly-two-faceplates)
leave 1.00 mm at each rail in 3U and 1.075 mm in 1U for the board alone.

## Lettering

![Colored legend rectangles with control and screw limits in all four layouts](legend-space.png)

The boxes are conservative, repeatable areas for the illustrated positions.
Each keeps 1 mm to the outside edge, at least 0.50 mm to the control hardware
and 0.30 mm between adjoining fields. In 1U the outer bands reserve the full
screw travel across the row, even between the screws. The
[printing targets](../../../../docs/eurorack/panel-print-requirements.md)
and [Arial Narrow artwork](../artwork/README.md) give 2.02 mm capitals with
0.30 mm glyph gaps. Curved letters reach 2.09 mm including the outline.

- **Four pairs.** The 13.50 mm step between alternating controls leaves 3.50 mm
  vertically between the Ø12 washer and Ø8 plug projections. After clearance,
  the portrait legend strip is 2.50 mm high. Above the first washer there is
  another 18 × 3.75 mm for a title, clear of the screw allowance.
- **Six pairs.** The 4 HP lettering centers are X5.425 and X14.575 so both
  columns get 8.85 mm. Centering directly on X4.75 would limit the first
  column to 7.50 mm. There is also an 18 × 9.41 mm title area at the top.
  In 1U only 0.67 mm separates the nut sweep and plug, so the names sit
  outside the pair. The upper 2.24 mm field leaves about 0.15 mm total
  beyond a rounded capital, in addition to the specified hardware reserves.

## Mounting and physical checks

![Side views of the 10 mm staggered and 9 mm aligned control stacks](mounting.png)

The dimensions refer to the plate back and PCB front. Both sketches use the
[switched Qingpu WQP-WQP518MA](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)
with a knurled nut. Its 5.50 mm bushing has 4.50 mm of thread and a
1.00 mm plain root. Its three leads coincide in these projections.
The plug barrel length is abbreviated. The sections show nominal fits.

**Four pairs.** The [Alpha RD901F-40-15F-B10K and jack](../../../../docs/eurorack/front-panel-z-stackup.md#control-fit-at-the-10-mm-gap)
share a 10 mm gap. The section looks across the narrow board, projecting
the 14.23 mm diagonal pitch onto the 13.50 mm step. The shaft, lead and tab
profiles follow the [Alpha model](../../../eurorack/3d-models/potentiometer_model.py).
The Ø8.5 knob, 0.50 mm washer thickness and 2 mm front nut are trial envelopes.
The jack needs support 1 mm off the board while soldering. Check its shortest tail.

**Six pairs.** The [Bourns 3360P, two P1975 nuts and MP Jet collar](../../../../docs/eurorack/component-datasheets.md#separate-4-hp-and-22-hp-faceplate-study)
let the jack sit flush on the 9 mm stack. Set the rear nut so the shoulder
is 2.20 mm behind the panel, with a flat facing the jack. Its opposite flat
then clears the board edge by 0.28 mm. A corner facing out would exceed the
19 mm envelope by 0.33 mm. A front nut corner clears the 4 HP panel edge
by only **0.17 mm**. Check edge tolerances and tool access. Measure thread
engagement on both sides before applying torque to the plastic bushing.

Leave 0.50 mm between the bushing tip and the 4 mm grip. The shaft then extends
1.85 mm past the grip. The illustrated colors and pointer mark are examples.
Test collar retention and screw protrusion. A Ø7 grip and Ø8 plug at 9.25 mm
pitch leave 1.75 mm between concentric bodies, about 1.65 mm allowing for the
loose bore alone. The staggered pair leaves about 5.98 mm between its Ø8.5
grip and the same plug. Try real cables and fingers with every jack occupied.

These are geometric checks. A physical proof still needs to confirm lettering
and stroke quality, hardware tolerances, solder joints, knob access, neighbor
clearance, actual rail fit and power routing in both orientations.

## Regenerate

From the repository root, run `.venv/bin/python -B hardware/panel/concept/dual-format/draw.py`.
The [drawing source](draw.py) uses the installed Arial Narrow regular font,
fontTools, rsvg-convert and pdfunite. It checks the lettering bounds, projected
hardware, slot sweeps and margins before generating the SVGs, previews and PDF.
