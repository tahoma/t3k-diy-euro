# Control layouts for 4 HP in 3U and 22 HP in 1U

Start a sketch by counting knob/jack pairs, independent jacks and independent
knobs. Mark the controls people turn while patched and write out the longest
labels. Choose a pattern below and place any extra switches, lights, supports
and connectors before counting the spare space. Each pattern occupies its
own board. Counts from different rows cannot be added together.

These are nominal examples for the [shared assembly target](rack-dimensions.md#one-assembly-two-faceplates).
Use the actual components, rack, print process and tolerances for a fit decision.
For illustrated versions, look for the companion proofs `dual-format-panels.pdf`
(mixed pairs, lettering and side views) and `dual-format-banks.pdf` (banks
and rear clearances) in the project if available.

## Place one board in both formats

All dimensions are in mm. Look from the front at a centered 19 × 108 board.
Measure U rightward and V downward from the upper left of the upright board.
Convert each shaft, jack and support center to finished panel coordinates.

| Faceplate                  | Panel X, Y                | Where the top of the board goes |
| -------------------------- | ------------------------- | ------------------------------- |
| 4 HP, 20.00 × 128.50       | 0.50 + U, 10.25 + V       | Top                             |
| 22 HP, 111.40 × 39.65, CW  | 109.70 − V, 10.325 + U    | Right                           |
| 22 HP, same panel, CCW     | 1.70 + V, 29.325 − U      | Left                            |

Use the clockwise turn for knobs above jacks when the knobs start on the
left. Use counterclockwise for top-to-bottom channels to read left to right.
Rotate the pointers, jack contacts, tabs and cable exits with the board.
Give each faceplate its own upright lettering and rack holes. Check stops
and channel order using an asymmetric feature. The 1U panel is Intellijel format.

## Match the hardware envelopes

- **Switched jack.** Allow Ø8 for a plug over a Ø7.8 nut. The example 9 × 10.5
  housing uses a 10.50 × 13.95 PCB courtyard. Along the longer side it
  extends 6.20 from the axis toward the tip pin and 7.75 toward the sleeve.
- **Standard knob.** Use a Ø8.5 grip and Ø12 washer. With terminals
  on the right, the courtyard reaches 5.10 left, 8.65 right and 6.41 each
  way along V. Check retaining tabs separately.
- **Compact knob.** A trial Ø7 collar sweeps about Ø7.19 including bore play.
  Reserve the full Ø9.17 hex nut corner sweep. The nominal body measures
  6.71 × 6.78. Verify the actual footprint, set screw and driver access.

## Mixed pairs

For pair index i starting at zero, use the following board centers.

| Layout                 | Knob U, V          | Jack U, V           | Suggested use                      |
| ---------------------- | ------------------ | ------------------- | ---------------------------------- |
| 4 staggered, standard  | 7.75, 7.25 + 27i   | 12.25, 20.75 + 27i  | Frequent turns and full jack names |
| 6 aligned, compact     | 4.25, 11.50 + 17i  | 13.50, 11.50 + 17i  | Short labels and small adjustments |

- **Four pairs.** Point jack sleeves left. The diagonal pitch is 14.23,
  leaving 5.98 between grip and plug. A 10.00 panel-back to PCB-front gap
  seats the pot and floats a 9.00 jack by 1.00. A 3.50 lead then projects
  0.90 through a 1.60 board. The portrait knob and jack fields are
  14.50 × 2.50 and 12.50 × 2.50. In landscape, the example allocates
  13.20 × 4.32 above the knob and 13.20 × 5.32 below the jack.
- **Six pairs.** Run the jack pins along V. The jack sets a 9.00 gap. With
  a 4.70 pot body and the shoulder 2.20 behind the plate, the body floats
  2.10. A rear nut flat must face the jack to keep the opposite side inside
  the board. A front corner can come within 0.17 of the plate edge. Only
  1.65 remains between grip sweep and plug. Split the portrait lettering
  strip into two 8.85 × 6.83 fields for short names or two lines. In 1U
  the nut and plug leave only 0.67 between them. The outer fields are
  16.70 × 2.24 above the knob and 16.70 × 4.07 below the jack.

Use the [stack calculation](../scripts/control_stack.py) for straight leads
on panel-clamped parts. Check thread engagement, seating and pin projection
with the project's actual stack.

## Banks of one control type

For row i from zero, set V = first V + i × step. A slash gives simultaneous
columns. An arrow alternates U on successive rows, starting with the first value.

| Inventory     | Pattern         | U             | First V | Step  | Limiting consideration                                  |
| ------------- | --------------- | ------------- | ------- | ----- | ------------------------------------------------------- |
| 9 jacks       | Straight        | 9.50          | 6.00    | 12.00 | 4.00 between plugs, 3.00 high portrait legends          |
| 10 jacks      | Staggered       | 12.50 → 6.50  | 5.625   | 10.75 | 4.31 between plugs, 7.50 wide side legends              |
| 14 jacks      | Two columns     | 4.75 / 14.25  | 9.00    | 15.00 | Reject with these courtyards, 1.00 overlap              |
| 6 standard    | Straight        | 9.50          | 9.00    | 18.00 | 9.50 between grips, useful for live control             |
| 7 standard    | Straight        | 9.50          | 7.50    | 15.50 | 7.00 between grips, 2.50 high portrait legends          |
| 8 standard    | Offset column   | 6.50          | 7.625   | 13.25 | 4.75 between grips, 5.50 wide side legends              |
| 8 compact     | Staggered       | 14.00 → 5.00  | 6.75    | 13.50 | 16.22 diagonal pitch, check adjacent modules            |
| 16 compact    | Two columns     | 4.75 / 14.25  | 6.75    | 13.50 | 2.31 between grip sweeps, occasional trims              |
| 18 compact    | Two columns     | 4.75 / 14.25  | 4.80    | 12.30 | Trial only, 2.13 high portrait legends and tight tools  |

## Recheck a new sketch

1. **Test the back first.** If two minimum courtyard widths exceed the
   board width, square-to-edge footprints need disjoint intervals along V.
   Ten sideways jacks fit because each consumes 10.50 of 108. Eleven need
   115.50. On the staggered ten, turn alternate jacks 180° so the sleeve
   pins point inward. The closest courtyard gaps are 0.25 to the neighbor
   and 0.30 to an edge. Two columns of seven fit the bare housings but
   need 21.00 for the courtyards. Recompute with each new footprint.
2. **Check the occupied front.** Subtract both radii from the center
   distance, including the sideways offset. Compare hand space separately.
   Trial Ø16 knob and Ø12 plug handling circles flag crowding. Check both
   adjacent modules and a full patch. Check the compact two-column nuts
   at their corners, where only 0.33 separates them at 9.50 pitch.
3. **Fit actual lettering.** These studies reserve 1.00 to the perimeter,
   0.50 to hardware and 0.30 between fields. Subtract both projected radii
   and both reserves from the row step for a full-width strip. Try a side
   label if the strip is shorter than the plotted ink. A 2.02 capital can
   reach 2.09 on curves. The example 1U fields reserve 7.25 from each
   horizontal edge for rack screws. Sweep the actual hardware, then print both
   faces at 100% and check with parts fitted. Keep a geometry result
   separate from a physical trial.
