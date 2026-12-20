# All-jack and all-knob faceplates

For the 19 × 108 mm board, start with **ten staggered jacks** for a patch utility
or **six to seven Alpha knobs** for frequent adjustment. Eight Alpha controls
work with short side labels. Two columns of Bourns controls are an option for
occasional trims. The fourteen-jack example shows a PCB conflict.

[Print the four-page comparison](../../../../output/pdf/dual-format-banks.pdf)
at 100% on US Letter. Check the 50 mm bar on pages 1–3. Page 4 enlarges the
front and rear details by 2×. These are studies of independent layouts. The
legends illustrate size and order without assigning electrical functions.

## Switched jacks

![Nine straight, ten staggered and fourteen trial jacks on both panel formats](jacks.png)

[Editable jack drawings](jacks.svg)

The [Qingpu WQP-WQP518MA footprint](../../../eurorack/dev-v1/T3K_Dev_Controls.pretty/Jack_Qingpu_WQP518MA_TS.kicad_mod)
reserves a 10.50 × 13.95 mm rectangle around the housing, leads and pads.
With the housings square to the edges, even two narrow sides would need 21 mm
across the 19 mm board. Each jack therefore needs its own interval of at
least 10.50 mm along the length. Ten fit in 108 mm. Eleven would need 115.50 mm.

- **Nine straight** suit a one-to-eight multiple. Sideways jacks on 12 mm
  centers leave 4 mm between Ø8 plugs. The portrait name strip is 3 mm tall.
- **Ten staggered** suit five pairs. Alternate the jack direction to keep
  the sleeve pins inward. The 10.75 mm step and 6 mm offset give a 12.31 mm
  diagonal pitch, so even with the extra jack, plug clearance rises to 4.31 mm.
  The PCB courtyards clear each other by 0.25 mm and the edges by at least
  0.30 mm. A straight ten-jack row at this step leaves only 1.75 mm for
  labels between plugs after the two 0.50 mm reserves. Side labels solve this.
- **Fourteen in two columns** fit on the face only. Two nominal 9 mm housings
  leave 0.50 mm between them and 0.25 mm per edge. The courtyard overlap is
  1 mm and each outer boundary exceeds the board by 0.50 mm. Measure actual
  parts and check silk, tool access and solder clearances before considering
  a tighter footprint. Even then, Ø8 plugs would have only 1.50 mm between them.

## Knobs and finger access

![Seven named Alpha pots, eight numbered Alpha pots and sixteen Bourns trims](knobs.png)

[Editable knob drawings](knobs.svg)

The [Alpha RD901F footprint](../../../eurorack/dev-v1/T3K_Dev_Controls.pretty/Potentiometer_Alpha_RD901F-40-15F-B10K.kicad_mod)
uses 12.82 mm along the board with the retention tabs in that direction.
Keep the three terminals on the right in portrait. Eight is the limit with
these courtyards. Nine would use 115.38 mm.

- **Seven named controls** leave 7 mm between Ø8.5 grips. A full name fits
  in the 2.50 mm strip between Ø12 washers after the hardware reserves.
- **Eight numbered controls** shift 3 mm left to give each legend 5.50 mm
  on its right. The 13.25 mm pitch leaves 4.75 mm between grips, 1.25 mm
  between washers and 0.43 mm between courtyards.
- **Sixteen compact controls** give two banks of eight at 9.50 × 13.50 mm
  pitch. The [Bourns 3360P and P1975 stack](README.md#mounting-and-physical-checks)
  leaves 0.33 mm between nut corner sweeps. A Ø7 collar with a Ø2.50 bore on
  a Ø2.31 minimum shaft sweeps about Ø7.19 before bore tolerances and screw
  protrusion. The resulting 2.31 mm gap suits a trim bank better than live
  performance. Verify access for the nut driver and each collar screw.

![Six spaced Alpha controls, eight staggered Bourns controls and eighteen trial trims](reach.png)

[Editable finger-spacing comparison](reach.svg)

The [panel review](../../../../docs/eurorack/panel-fit-review.md) uses Ø16 mm
knob and Ø12 mm plug circles to flag access risks. They are estimates of hand
space. A positive gap between circles does not establish real usability.

- **Six Alpha knobs** at 18 mm pitch leave 2 mm between these circles.
  Seven at 15.50 mm overlap them by 0.50 mm.
- **Eight staggered Bourns knobs** at 16.22 mm diagonal pitch clear the circles
  by 0.22 mm. The circles extend 2.50 mm beyond the 4 HP panel on alternating
  sides. Check adjacent modules and the short collar grip.
- **Eighteen trims** at 9.50 × 12.30 mm pitch fit nominally. Their portrait
  fields leave about 0.05 mm total beyond a 2.09 mm letter after reserving
  0.50 mm on each hardware side. The end nuts have only 0.22 mm to the PCB
  ends at worst rotation. Sixteen leave more room for lettering and tools.

## Registration and label dimensions

Use the same finished widths, screw slots, centered board and print assumptions
as the [mixed pairs](README.md). For these single-type layouts turn the board
**counterclockwise** to keep the first channel at the left. From the upper left
of the upright board, U is rightward and V downward. In 3U, panel coordinates
are (0.50 + U, 10.25 + V). In 1U, they are (1.70 + V, 29.325 − U).
The knob pointers turn with the board. Check the stops before drawing scales.

All values below are in mm. Start at the listed V, then add the step for
each successive row. A slash separates two columns. The legend dimensions
give the allocated width × height per control at the illustrated position.

| Layout             | Board U                      | First V | Step  | 4 HP field    | 22 HP field   |
| ------------------ | ---------------------------- | ------- | ----- | ------------- | ------------- |
| 9 jacks            | 9.50                         | 6.00    | 12.00 | 18.00 × 3.00  | 11.70 × 8.075 |
| 10 jacks           | 12.50 then 6.50, alternating | 5.625   | 10.75 | 7.50 × 10.45  | 10.45 × 5.075 |
| 14 jacks, conflict | 4.75 / 14.25                 | 9.00    | 15.00 | 8.50 × 6.00   | 14.70 × 3.325 |
| 7 Alpha            | 9.50                         | 7.50    | 15.50 | 18.00 × 2.50  | 15.20 × 6.075 |
| 8 Alpha            | 6.50                         | 7.625   | 13.25 | 5.50 × 12.95  | 12.95 × 3.075 |
| 16 Bourns          | 4.75 / 14.25                 | 6.75    | 13.50 | 8.50 × 3.335  | 13.20 × 2.742 |
| 6 Alpha            | 9.50                         | 9.00    | 18.00 | 18.00 × 5.00  | 17.70 × 6.075 |
| 8 Bourns           | 14.00 then 5.00, alternating | 6.75    | 13.50 | 8.417 × 13.20 | 13.20 × 2.992 |
| 18 Bourns, trial   | 4.75 / 14.25                 | 4.80    | 12.30 | 8.50 × 2.135  | 11.00 × 2.742 |

![Comparison of projected plug barrels, real PCB courtyards and trial nut sweeps](bank-clearances.png)

[Editable clearance details](bank-clearances.svg)

Use the [mounting sections](mounting.svg) for axial dimensions. Use the 9 mm
jack seat on the all-jack boards, the 10 mm Alpha seat on Alpha boards and
the 9 mm two-nut arrangement on Bourns boards. Actual plug boots, rail profiles,
grip retention, printed strokes, board supports and routing need verification.
The Bourns checks use a body and nut envelope pending a native footprint.

Run `.venv/bin/python -B hardware/panel/concept/dual-format/banks.py` from the
repository root with the [drawing dependencies](README.md#regenerate). The
[generator](banks.py) checks the two orientations, outlines, lettering,
screw travel and the expected fourteen-jack conflict before rendering.
