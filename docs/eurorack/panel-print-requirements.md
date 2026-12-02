# Front-panel printing requirements

Use positive light ink on black FR-4 solder mask for the prototype and on a dark anodized
aluminum finish for a metal panel. The drawings use the actual ink geometry in millimetres.
A font's point or em size alone does not describe the printed capital height.

| Published process                              |                   Capital height |                                          Ink width |                                                  Clear gap | Source                                                                                                                                                                          |
| ---                                            |                             ---: |                                               ---: |                                                       ---: | ---                                                                                                                                                                             |
| JLCPCB standard FR-4 legend                    | 1.0 mm (1.5 mm for hollow fonts) | 0.15 mm (0.20 mm recommended and for hollow fonts) | 0.15 mm between letters, over 0.20 mm within outlined type | [Ordering guide](https://jlcpcb.com/help/article/instructions-for-ordering#silkscreen-texts), [character design guide](https://jlcpcb.com/blog/character-design-specifications) |
| PCBWay standard FR-4 legend                    |                          0.80 mm |                                            0.15 mm |                                     See engineering review | [PCBWay legend guidance](https://www.pcbway.com/helpcenter/design_instruction/How_to_make_my_silkscreen_clear_and_beautiful_on_PCB__.html)                                      |
| JLCCNC sheet-metal screen printing and marking |                           2.0 mm |                                            0.20 mm |         0.30 mm between characters, 1.0 mm to outside edge | [JLCCNC sheet-metal rules](https://jlccnc.com/help/article/sheet-metal-fabrication-file-requirements)                                                                           |

For common artwork, use **2.0 mm actual uppercase letter height**, **0.20 mm minimum
ink width**, **0.30 mm clear spacing**, and **1.0 mm from the panel perimeter**. Check the
clear gaps in the wordmark as well as between letters. Reserve at least 0.25 mm at
mask openings. Keep labels readable in the populated panel, including under screws,
knob skirts and jack nuts. Use a separate manufacturing layer for the positive ink.

Direct UV print is another option for anodized aluminum. Front Panel Express documents
white ink on a dark anodized panel and recommends vector artwork. The published FPE
manual does not give numeric line/gap limits. If the compact design needs a smaller
feature, get the chosen printer's limit and inspect a printed sample of that feature.
[Front Panel Express manual](https://www.frontpanelexpress.com/downloads/manuals/FPE/Print-Files.pdf)

The wide [euT3K](../../hardware/panel/concept/artwork/eut3k-panel-wordmark.svg)
and [euT3Ks](../../hardware/panel/concept/artwork/eut3ks-panel-wordmark.svg)
marks sit 1.20 mm below the panel edge and are centered horizontally.
Stereo adds a cursive `s` at the lower K arm of the same 15.00 × 3.98 mm
Mono mark, bringing its overall width to 17.01 mm.
Both use the [same cursive outline](../../hardware/panel/concept/artwork/eu-prefix.svg)
at the same size.

Both paths stay connected under a 0.25 mm ink probe and all four enclosed
cutouts admit a 0.30 mm gap probe. The opening above the u/T join is at
least 0.375 mm. The tapered `s` tip clears its two neighboring strokes by
at least 0.320 mm. The marks clear the display window by at least 2.71 mm.

### Rack screw head clearance

Keep the 5.4 × 3.2 mm rack slots centered on the fixed-strip grid. The
worst nominal top wordmark clearance over the full travel of a Ø7.0 mm
head on a Ø3.0 mm shank is 0.755 mm on Mono and about 4.67 mm on
Stereo. Use a 0.65 mm allowance toward the ink for this prototype fit
check. The following figures add in the least favorable direction.

| Source of extra reach         | Allowance | Basis                                                                                                                                                                                                                                                                                           |
| ----------------------------- | --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Slot machining and position   | 0.21 mm   | 0.10 mm per end for ±0.20 mm total slot size, plus 0.11 mm radial registration from ±0.075 mm per axis. Confirm that the slot size and position figures apply together with the chosen fabricator. [JLCPCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities#holes)                |
| Print registration and spread | 0.15 mm   | Prototype allocation for the combined ink-edge deviation. Confirm on the chosen FR-4 or aluminum print process.                                                                                                                                                                                 |
| M3 shank undersize            | 0.063 mm  | Radius difference from Ø3.0 mm to a Ø2.874 mm minimum 6g major diameter. Check the shank where it passes through the panel. [Bossard M3 thread limits](https://www.bossard.com/-/media/bossard-group/website/documents/technical-resources/en/f-079-en.pdf#page=2)                              |
| Head eccentricity             | 0.22 mm   | Allow radial offset up to 0.22 mm, using the product grade A head-position tolerance for a 7 mm head as a design bound. Check the actual screw. [REYHER tolerance tables](https://www.reyher.cn/fileadmin/user_upload/Downloadbereich/Unternehmen/REYHER_EN_Technical_Information.pdf#page=216) |
| Total, rounded up             | 0.65 mm   | About 0.10 mm remains at the tightest upper slot in the model.                                                                                                                                                                                                                                  |

Check the printed prototype and chosen screws in #20. Confirm the fit
at both ends of the top slots and rotate the largest head through a full
turn at the inward limit. Check the installed screw head, washer or other
hardware by its largest actual envelope.
[EIS screw-head envelope](https://lzxindustries.net/eis/spec/part-core.html#mounting-screws)

Use the current lower jack and slot centers. Partial coverage of the
outer audio legends by some heads or washers is an accepted artwork
trade-off. At full travel a nominal Ø7.0 mm head covers up to 0.18 mm of
`IN`/`OUT` on Mono and `IN.L`/`OUT.R` on Stereo.
The output squares are filled inside their existing 8.24 mm outside
edges, with a circular relief at the modeled Ø7.8 mm nut. The narrowest
bridge of ink is 0.22 mm. The filled squares clear the nominal lower
head envelope by at least 2.18 mm and the envelope with the 0.65 mm
allowance by at least 1.53 mm. The input outlines and output fills
distinguish the jacks even if a screw covers part of a label. In the
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107) fit check, seat
the installed rack hardware, including the intended thumbscrews, and
record any legend coverage and whether the jack markings remain visible.

### Vertical placement screen

The outer bottom audio legends need about 0.83 mm of rise to clear a
Ø7 mm head under the prototype allowance, or 0.93 mm to leave another
0.10 mm of clearance. A uniform upward shift hits two constraints.
The PRESET opening starts at (y=7.90) mm on both panels, with 1.30 mm
to the nominal head sweep and only 0.65 mm after the allowance. The
modeled PROG mold can move up only 0.25 mm before it reaches the current
PCB notch. [Current panel and notch placement](front-panel-sketch.md#single-sided-assembly-study)

A stepped lower-row move would buy about 0.07 mm of legend clearance
after the allowance and reduce the modeled J2-to-EQ through-hole gap to
0.25 mm. Keep the current positions to preserve that connector margin
and avoid moving the PCB footprints to recapture the label clearance.

The solid donor's 3/K gap is 0.329 mm at the flat tip. Its K tip flats
measure 0.249 and 0.264 mm. Check the artwork at 1:1 in #20 and inspect
the cursive joins and K tip flats on the production-intent printed proof in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).

## Current artwork check

Mono and Stereo use regular Arial Narrow contours with a nominal 2.02 mm printed cap
height and a small 0.05 mm outline stroke. The additional print spacing is based on the
edges of the individual expanded glyphs. The representative straight stem is 0.26 mm
and the slash is approximately 0.20 mm.

Both panels place legends below their associated hardware. Mono centers the parameter-pot
legends below the shafts, using a 14.82 mm row pitch to clear the modeled 12 mm washers.
The parameter jacks read `GAIN.CV`, `THRSH.CV` and `VOL.CV`. Periods join two-part labels,
including `SEL.CV` and the Stereo channel suffixes.

The Stereo parameter CV row, Mono EQ CV row, audio jack labels and Mono `SEL.CV` use glyph
outlines narrowed by 8%. The Mono parameter CV row uses 74% glyph widths and a 0.085 mm
outline stroke. Its `A` retains full width for the counter. Both styles keep a 2.02 mm cap
height and 0.30 mm between glyphs. The compact row passes a 0.20 mm connected-ink check.
Its tightest closed counter admits a 0.31 mm round probe.

The adjacent parameter CV legends have at least 0.63 mm clearance on Mono and 2.16 mm
on Stereo. The EQ CV rows have at least 1.35 mm on Mono and 4.37 mm on Stereo.

The vector bounding-box review checks at least 0.30 mm between labels and 1.0 mm to the
outside edge. In the current layouts, the tightest label-to-hardware clearance is 0.26 mm.
The check includes the modeled 12 mm washers, 7.8 mm trial jack nuts, audio and gate
outlines, and a swept 6.3 mm rack washer. Validate the installed washer, nut and LED dimensions, the internal
spaces in letters, and the final logo on a printed proof. Larger nuts require another
artwork check. See the [current panel previews](../../hardware/panel/concept/current-layouts.png).

The active previews draw 7.8 mm trial jack nuts. Light-ink squares mark audio jacks and
regular octagons mark bypass gate jacks. Both use a 0.22 mm stroke whose inside edge is tangent
to the nut circle. Confirm the printed fit with the selected nuts. The upright SEL semicircle
uses a 0.85 mm solid band with 0.31 mm to the drawn washer. Its nearest top-row legend is
`PRESET` at 0.44 mm on Mono and `PROG` at 2.04 mm on Stereo. The `PROG` legend clears
the USB-C opening by 0.26 mm on both panels.

## Finished panel thickness

- **PCB-based faceplate.** 1.6 mm finished FR-4 is the coupon baseline. JLCPCB lists
  1.0, 1.2, 1.6, and 2.0 mm for common two-layer boards, as well as thinner FR-4
  options in its broader capabilities. PCBWay lists 2.4 and 3.2 mm among its options.
  Both PCB vendors publish ±10% thickness tolerance at 1.0 mm and above. For nominal
  1.6 mm, that is 1.44–1.76 mm. Measure the delivered plates at the hardware.
  [JLCPCB thickness options](https://jlcpcb.com/help/article/pcb-dimensions),
  [JLCPCB tolerances](https://jlcpcb.com/capabilities/pcb-capabilities),
  [PCBWay capabilities](https://www.pcbway.com/capabilities.html)
- **Anodized aluminum.** Doepfer uses 2.0 mm anodized aluminum for its A-100 panels.
  Front Panel Express lists black anodized stock at 1.5, 2.0, 2.5, 3.0 and 4.0 mm.
  Target 1.5 mm black anodized aluminum. At the same 10 mm spacing, it leaves about
  0.5 mm bushing beyond the trial encoder nut versus 0.4 mm for 1.6 mm FR-4. At 2.0 mm,
  the hardware calculation leaves zero nominal margin.
  Recheck the actual printer's finished material thickness and the spacer stack before
  changing materials. [Doepfer A-100 mechanical details](https://doepfer.de/a100_man/a100m_e.htm),
  [Front Panel Express material table](https://www.frontpanelexpress.com/downloads/FPE/Aluminum-Datasheet.pdf)
