# Processor and 6 HP Mono placement trial

The [Processor PCB](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
places all 55 captured components. The
[Mono I/O PCB](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb)
places 32 captured components and adds 13 mechanical-only pot and CV
footprints at the current artwork centers. The display and PROG have
provisional mechanical envelopes. Both boards are unrouted. The missing
ordinary and SEL.CV circuitry belongs to #16, and the physical fit and
layout decisions belong to #20 and #35.
[Full CV v1 and v2 placement comparison](full-cv-placement.md) ·
[Earlier SOIC and compact-passive fit trial](hand-solderable-smt-placement.md) ·
[CV designs and test limits](protected-cv-prototypes.md) ·
[Placement issue #35](https://github.com/tahoma/t3k-diy-euro/issues/35)

## Mono I/O fit

![Native 6 HP Mono I/O placement at the artwork centers](figures/mono-v1-native-placement.png)

[KiCad placement drawing](figures/mono-v1-native-placement.svg) ·
[10 mm stack and print coupon](../../hardware/eurorack/fit-coupon/README.md)

The WQP518MA panel rows have 10.75 mm pitch. With equal orientation, the
sleeve tail on one jack and the tip tail on the next row have 0.65 mm
between centers. The 0.90 mm slots overlap by 0.25 mm before applying
copper clearance. Alternating 180° still leaves conflicts. Rotating a
center jack sideways puts its 10.5 mm housing dimension into the adjacent
9 mm housing at the 9.59 mm column pitch. Rotating an outside jack away
from the row can put its housing about 0.50 mm beyond the faceplate edge.

The related Thonkiconn/PJ398SM geometry keeps the long terminal spans.
The Cliff FC681375V requires a larger opening and a taller stack than this
trial. The Qingpu 518MA-BM snap-in version changes the sleeve location,
with an 11.5 mm axial body to reconcile with the 10 mm stack. Check exact
lands and the installed height before treating it as a replacement.
[Thonkiconn drawing and specifications](https://www.thonk.co.uk/shop/thonkiconn/) ·
[Cliff drawing](https://www.cliffusa.com/products/jacksockets/FC681375V.pdf) ·
[Qingpu snap-in jack](https://www.exploding-shed.com/qingpu-electronics/)

The pot support lands have 0.34 mm to the draft board edge against the
0.50 mm rule. A 0.20 mm trial widening at each side would address that
nominal distance, subject to panel and rail tolerances. In XY projection
the display socket and J1 overlap by about 18.90 × 2.00 mm on opposite
faces of the I/O board. Check their solder tails in Z. An 8 × 14 mm PROG
body proxy intersects the uncut Processor projection by about 7.75 × 11.25 mm.
Compare the exact extender with the board relief and insertion path.

KiCad ERC and schematic parity report zero findings. KiCad DRC reports 142 physical errors, 110 warnings and 69 open pairs. The
errors include 10 copper-clearance and 10 solder-mask-bridge reports. Keep the
findings visible while testing another jack or revising the spacing.
The 50 projected J1/J2 pad centers match the Processor mating trial. The
23 shared wired nets match and 24 contacts are open on both boards. The Mono
I/O schematic grounds the unused right codec input at J2.3 and leaves J1.15
and J2.7 open.
[Both genders and pad counts](../../hardware/eurorack/3d-models/README.md)

## Processor v1 fit

The 28 × 113 mm Processor now places J4 and R4–R6 alongside the core
circuits. J4 remains DNP. The trial leaves a local 6 × 8 mm J4 envelope.
The trial uses the DNP 1 mm JST-SH footprint captured in the schematic.
Compare the through-hole JST-PH option in the [parts index](component-datasheets.md#dev-v1-bypass-and-serial-control-fit-trial)
and verify the 10 × 8 mm service zone, mated plug, cable and withdrawal path
before selecting J4 under [#55](https://github.com/tahoma/t3k-diy-euro/issues/55). KiCad reports zero physical errors,
28 inherited silkscreen warnings, zero schematic-parity findings and
123 open connection pairs.

![Through-hole baseline showing both Processor faces and proposed DIP-8 amplifiers](figures/processor-courtyard-screen.png)

[Editable courtyard diagram](figures/processor-courtyard-screen.svg)

The through-hole baseline leaves about 2,265 mm² of combined XY area after the placed
footprints, opposite-side through-hole access, projected Seed, J4 and
provisional PROG relief. At the current placement, the 0.5 mm search grid
finds no complete new DIP-8 courtyard. The estimates below sum courtyard
rectangles from the historical Dev v1 conditioning trial with bench links, panel
controls and probes removed. They include shared references and rail
qualification. They are floors before routing, assembly tolerances and
probe access.

| Ordinary CV layout screen                                      | Footprint area | Over current remaining area |
| -------------------------------------------------------------- | -------------: | --------------------------: |
| Current compact active sites and full-size flat THT resistors  | 4,256 mm²      | 1,991 mm²                   |
| Compact DIN0204 horizontal resistor trial                      | 3,143 mm²      | 878 mm²                     |
| Compact DIN0204 standing resistor trial                        | 2,743 mm²      | 478 mm²                     |
| Hand-solderable 1206 resistors only, unchanged active packages | 2,862 mm²      | 597 mm²                     |

A unipolar/bipolar pair is about 1,166 mm² and the shared reference and
rail circuits are about 846 mm². Even that reduced bundle would leave
only about 253 mm² by the area count and still needs contiguous DIP
pockets and routing. A partition must account for the ADC-ready signal
direction, qualified references, power-off isolation, and analog returns
across J1/J2. Compare an I/O-side partition and a smaller implementation of
the same CV transfer and protection before choosing a packaging change.
[Current electrical boundary](dev-v1-board-interface.md#common-control-circuitry-on-the-processor)
