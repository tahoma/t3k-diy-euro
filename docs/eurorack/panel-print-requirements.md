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
and [euST3K](../../hardware/panel/concept/artwork/eust3k-panel-wordmark.svg)
marks are horizontally centered. Mono measures 17.60 × 3.98 mm with its
top 1.20 mm below the panel edge. The `e` retains its contour and the
two upper strokes of the `u` tuck under the T crossbar. Its exit stroke
joins the T stem. The Stereo mark measures 25.70 × 3.98 mm with its top
1.10 mm below the panel edge. Each mark retains a connected ink path
under a 0.25 mm round probe, and all four enclosed cutouts admit a 0.30 mm
probe. The script stroke is at least 0.45 mm on Mono and 0.52 mm on Stereo.
The script body clears the adjacent capital before the intended join
by at least 0.35 mm on Mono and 0.37 mm on Stereo. The marks clear the
display window by at least 2.71 mm and the upper PROG screw head by
at least 6.50 mm.

The wordmarks clear the swept Ø6.3 mm rack washers by 0.36 mm on Mono
and 0.82 mm on Stereo. The closest bottom audio legend clears the
washer sweep by 0.17 mm and the actual slot edge by 1.82 mm. Inspect
the wordmarks and lower legends on an actual-size proof with the rack
hardware used for the fit check. A 7.0 mm head reaches 0.35 mm farther
than the modeled washers and leaves negligible ink clearance at the
extreme end of an upper Mono slot.
[EIS screw-head envelope](https://lzxindustries.net/eis/spec/part-core.html#mounting-screws)

The solid donor's 3/K gap is 0.329 mm at the flat tip. Its K tip flats
measure 0.249 and 0.264 mm. Check the artwork at 1:1 in #20. Inspect the
cursive joins and sharp S/T corner on the production-intent printed proof in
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
