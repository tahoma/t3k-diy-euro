# Processor-mated Dev v2 bench fixture

Open the [Dev v2 KiCad project](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pro).
It has its own schematic and PCB, seeded from the earlier mated Dev I/O
draft. The 180 × 145 mm placement keeps bench controls and probe access
outside the 28 × 113 mm Processor projection. The four outer holes are
for holding the bench fixture. Product standoff locations and connector
height still need the fit and mating review.
[Current dual-land placement views](full-cv-placement.md#dev-v2) ·
[Design #112](https://github.com/tahoma/t3k-diy-euro/issues/112) ·
[Physical build #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

| Area                  | Current capture                                                                   |
| --------------------- | --------------------------------------------------------------------------------- |
| Processor interface   | J1 and J2 trial lands on the back-face mating side.                               |
| Power and returns     | TP1/TP2 protected ±12 V, TP3 CTRL_5V, TP4 DGND and TP5 AGND.                      |
| Audio                 | Left rack-level paths, local right codec stage and four jack links.               |
| Right codec isolation | JP12 connects the local input stage to J2.3. JP13 connects J2.7 to the driver.    |
| Bypass                | Both gate/toggle circuits, independent bench supply shunts and test posts.        |
| SEL and panel ID      | Three encoder links and fixed ID `0x3` using R305 (2.7 kΩ) from J2.19 to J2.20.   |

Fit one 1% resistor at R305, using either the axial or 1206 lands.
Probe TP301 (ID) relative to TP302 (AGND). With the Processor’s 10 kΩ pull-up,
the nominal ratio is 21.26% of the ADC reference, or 0.702 V at 3.3 V. The
accepted code window is `[101/512, 117/512)` of the ADC reference. Use the Dev v1
selector or replace R305 for alternate-ID experiments.
[Fixed ID schematic preview](figures/dev-v2-fixed-frontend-id.png) ·
[Front-end ID map](frontend-identification.md) ·
[Bench qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

## Check the opposing mating faces

The two trial mating footprints use 1.27 mm pitch within a row, 2.54 mm
between rows and 0.80 mm drills. They use the same projected centers as
the current Processor copper. In that PCB's coordinate frame J1 is
(110.15, 39.64) mm at 0° and J2 is (114.75, 121.50) mm at 180°.
The trial socket footprint reverses its local rows so that placing it on
Dev v2 B.Cu puts each numbered pad directly over its matching Processor
F.Cu pad. A standard back-side flip of the Processor pattern would pair
adjacent odd and even contacts, including rack rails with ground.

Run the [mating checker](../../tools/check_dev_v2_mating.py) using KiCad's
`pcbnew` Python environment whenever either footprint or its placement changes.
It compares the 50 same-number pad centers, mating sides, paired net names
and the J1 power assignments. The draft has 26 connected contacts and 24
contacts open on both boards. Check the real connector pin-1 marks,
standoffs and seating height with the coupon before selecting a pair.
[Coupon design #110](https://github.com/tahoma/t3k-diy-euro/issues/110) ·
[Physical checks #111](https://github.com/tahoma/t3k-diy-euro/issues/111)

## Passive assembly choices

Fit one part per reference. Use the same schematic value, tolerance, power and voltage
ratings for either package. Preserve C213/C214’s C0G dielectric and verify the bias
derating of MLCC supply and bypass capacitors. Alternate lands are for hand soldering
and use separate mask openings from the drilled leads.

| Through-hole or SMT            | Refs                                                   |
| ------------------------------ | ------------------------------------------------------ |
| Axial DIN0207, 7.62 mm or 1206 | R20–R30, R33, R50–R60, R63, R211–R217, R305, R703/R704 |
| Radial disc, 2.50 mm or 0603   | C9, C52, C211–C214                                     |
| Radial disc, 2.50 mm or 1206   | C7/C8, C50/C51                                         |

The polarized bulk capacitors remain leaded. Review the small 0603 C0G alternatives for
C213 and C214 against the audio-stage stability targets. Review the actual parts and tool access when selecting
the assembly BOM. Recheck clearances after placing the remaining CV and indicator circuits.

## Staged scope

The ten-sheet draft places all 110 electrical footprints and
four mounting holes. KiCad 10.0.8 reports zero configured ERC, physical
DRC errors and schematic parity findings. The 44 dual-land sites have 88
short same-net copper ties on the front, with 190 inter-component connections
still unrouted. Both bypass inputs use the product LM2903 circuit in the
LM2903DR SOIC-8 package with fixture isolation preserved.
The right audio stage uses AD823ARZ-R7 SOIC-8. All three ICs are on F.Cu at
their prior body centers. Dev v2 mates to the shared Processing v1 board,
which uses the matching AD823ARZ-R7 candidate for left audio.
The [full CV study](full-cv-placement.md) records the earlier split
between the fixture and Processor. Qualify hand soldering
and the actual mated package and layout in [#128](https://github.com/tahoma/t3k-diy-euro/issues/128).
The 3D previews use the
[datasheet-derived controls and trial sockets](../../hardware/eurorack/3d-models/README.md).

Keep the codec-side shunts open on first power. Probe each return separately
and preserve the Processor's AGND/DGND bond. With all sources removed, check
every rail and return contact through the mated pair before fitting the Seed.
Use the Processor rack inlet. The two local bypass supply selectors can be
opened or configured to use the qualified bench supply, following the
[inter-board power and shunt notes](dev-v1-board-interface.md).

Ordinary pot/CV, SEL.CV and its presence detector, FX, display and reserved
presence/expansion wiring remain open on the two mated schematics. Resolve
where the CV conditioning lives before assigning drive and reference nets
to those contacts. J1/J2 carry no Seed 3.3 V reference rail in this draft.
Record supply and power-off behavior before reusing any standalone circuit
that needs one. Evaluate remaining layout and circuit choices against the
[fabrication waves](fabrication-waves.md).
