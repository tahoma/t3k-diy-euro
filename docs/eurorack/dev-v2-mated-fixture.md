# Processor-mated Dev v2 bench fixture

Open the [Dev v2 KiCad project](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pro).
The 180 × 145 mm fixture carries the Processor **above** the controls
side, with Seed3 and the rack-power header accessible from above. Bench
controls and probe pads sit outside the 39 × 113 mm Processor projection.
Use the four outer M3 holes for 6 mm insulating feet, installed with
M3 × 5 mm screws from the top so the bench contacts the nylon feet.
The lowest modeled toggle terminals extend 3.51 mm below the PCB,
leaving about 2.49 mm nominal clearance before solder and tolerances.
[Current bare and assembled views](board-mockups.md#bare-and-assembled-board-faces) ·
[Design #112](https://github.com/tahoma/t3k-diy-euro/issues/112) ·
[Physical build #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

## Front-face controls

The right-hand bank pairs each knob with its CV jack on the same row.
From top to bottom it follows GAIN, THRSH, VOL, LOW, MID and HIGH.
The two upper bypass groups each label the gate jack, toggle and FX LED
by channel. PRESET, SEL and SEL.CV are on the left. The bottom row
reads IN.L → OUT.L, then IN.R → OUT.R, with a stacked channel heading
between each jack pair. The white S/N box near the
lower edge is 26 × 4.3 mm and accepts a fine-tip permanent marker.
[Dev v2 board previews](board-mockups.md#assembled-isometric-boards)

| Area                  | Current capture                                                                             |
| --------------------- | ------------------------------------------------------------------------------------------- |
| Processor interface   | J1/J2/J3 sockets on the control face, with the shared Processor facing down into the mates. |
| Power and returns     | TP1/TP2 protected ±12 V, TP3 CTRL_5V, TP4 DGND and TP5 AGND.                                |
| Audio                 | Left rack-level paths, local right codec stage and four jack links.                         |
| Right codec isolation | JP12 connects the local input stage to J1.3. JP13 connects J1.7 to the driver.              |
| Bypass                | Both Seed3 command paths, with bench supply shunts and test posts.                          |
| SEL and panel ID      | Three encoder links and fixed ID `0x3` using R305 (2.7 kΩ) from J1.19 to J1.20.             |

Fit a 2.7 kΩ, 1% 1206 resistor at R305.
Probe TP301 (ID) relative to TP302 (AGND). With the Processor’s 10 kΩ pull-up,
the nominal ratio is 21.26% of the ADC reference, or 0.702 V at 3.3 V. The
accepted code window is `[101/512, 117/512)` of the ADC reference. Use the Dev v1
selector or replace R305 for alternate-ID experiments.
[Fixed ID schematic preview](figures/dev-v2-fixed-frontend-id.png) ·
[Front-end ID map](frontend-identification.md) ·
[Bench qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

## Upward Processor mount

Use the shared Processor layout from [#169](https://github.com/tahoma/t3k-diy-euro/pull/169)
to check or assemble this fixture while the branch updates are in review.
Use both updated layouts when checking pad registration and support.
The [working product stack](usb-c-adapter.md#shared-mechanical-placement-and-seating)
records the physical connector assignments and mating geometry.

The three mating footprints use 1.27 mm pitch within a row, 2.54 mm
between rows and 0.80 mm through holes on the Dev v2 sockets. Dev v2
mounts all three sockets on F.Cu. Flip the Processor about the longitudinal
centerline at X114.00 mm, with its F.Cu facing down. Pad positions follow
`x = 228 mm − x_processor` and `y = y_processor`. Each contact mates to
the same-number pad on the corresponding Processor connector.

| Dev v2 part | Center (X, Y), mm  | Rotation | Contacts or support |
| ----------- | ------------------ | -------: | ------------------- |
| J1          | (125.600, 41.000)  | 180°     | 22 contacts         |
| J2          | (130.475, 137.850) | −90°     | 14 contacts         |
| J3          | (97.525, 137.850)  | 90°      | 14 contacts         |
| H102        | (107.650, 62.900)  | —        | Ø2.20 mm NPTH       |

J1 carries audio, parameter CV signals and panel power. Use J1.21 for
CTRL_5V and J1.22 for DGND. J2 carries the protected ±12 V rails on
J2.2/.4, display I²C on J2.5/.6, and the SEL.CV presence flag on J2.10.
J3 carries the right FX indicator on J3.1 and the eight reserved presence
lines on J3.2–.9. J3.10–.14 carry DGND, MIDI RX, GPIO D2, MIDI plug
detect and GPIO D25 in that order. The presence, expansion and DGND probes
are on the control face below the Processor's lower edge. This keeps them
accessible on a mated bench fixture and shortens their routes from J3.

| Probe positions      | Silkscreen, left to right        | References                   |
| -------------------- | -------------------------------- | ---------------------------- |
| Y149.0 mm            | GAIN, VOL, LOW, MID, HIGH, THRSH | TP1811–TP1816                |
| Y154.0 mm            | BYP.L, BYP.R, RX, D2, DET, D25   | TP1817–TP1818, TP1801–TP1804 |
| X107.5 mm, Y159.1 mm | DGND                             | TP1805                       |

Dev v2 H102 aligns with Processor H101 at (120.350, 62.900) mm.
Use the stock M2 through-fastener and insulating spacer to clamp the
two boards. Keep the Ø5.90 mm copper-clearance envelope around each hole.
Fit the stock 10 mm spacer after checking the manufacturer's tolerance
against the fully seated sample. Check that tightening preserves contact
engagement and board flatness. Fit a Dev v2 foot at each outer Ø3.2 mm hole.
[Stock mounting hardware](component-datasheets.md#mated-stack-and-dev-v2-bench-hardware)

Run the [mating checker](../../tools/check_dev_v2_mating.py) using KiCad's
`pcbnew` Python environment and pass the [Processor layout from #169](https://github.com/tahoma/t3k-diy-euro/pull/169)
with `--processor` when checking two separate review branches. Verify the
three mating sides, all 50 same-number pad centers and paired net names,
the rail assignments and the reflected support drill. Use the coupon to
verify pin-1 marks, seating height and retention before applying power.
Dev v2 has bench access to the Seed3 port. Verify enclosed extender and
Seed3 seating in the packaged I/O and Processor stack.
[Coupon design #110](https://github.com/tahoma/t3k-diy-euro/issues/110) ·
[Physical checks #111](https://github.com/tahoma/t3k-diy-euro/issues/111)

## Inner-layer power distribution

In1.Cu is the primary return layer. In2.Cu carries the CTRL_5V and audio
±12 V supply trunks, with DGND and AGND poured into available copper
after the rail routes. The three rails account for about 84% of the
routed track length on In2.Cu. Local ground straps supplement the pours.

The three-mate transition connects CTRL_5V at J1.21 and ±12 V at J2.2/.4
to the fixture's existing supply branches. The +12 V test-point spur
uses a short F.Cu crossover near the upper mate. Check loaded rail drop
and return integrity on the assembled fixture in
[#128](https://github.com/tahoma/t3k-diy-euro/issues/128).

![Dev v2 In2.Cu rail routes over analog and digital ground fills](figures/dev-v2-in2-domains.png)

[Editable layer view](figures/dev-v2-in2-domains.svg) ·
[Four-layer routing policy](decisions/0010-dual-land-passives-and-four-layer-routing.md)

## Passive assembly choices

Use SMT-only lands on the control face for positions that use SMT only on
Mono or Stereo. The table lists the positions changed to match that assembly
choice. The 1206 resistors retain the fixture’s hand-soldering access. Use
the stated values and tolerances, retain C213/C214’s C0G dielectric, and check
MLCC bias derating for supply and bypass capacitors.

| Package                         | References                                                                       |
| ------------------------------- | -------------------------------------------------------------------------------- |
| 1206 resistor                   | R20–R30, R33, R50–R60, R63, R211–R217, R305, R703/R704, R1200–R1202, R1210–R1212 |
| 1206 capacitor                  | C7/C8, C50/C51                                                                   |
| 0603 capacitor                  | C9, C52, C211–C214                                                               |
| BAT46W, SOD-123                 | D6–D8, D50/D51, D211/D212                                                        |
| BAT46JFILM, SOD-323             | D52                                                                              |
| MMBT3904LT1G, SOT-23            | Q1200/Q1210                                                                      |

The control hardware, display and FX LEDs are through-hole. Keep bench
headers and isolation shunts accessible when the processor is seated.
The product-equivalent TO-92 devices that still use leaded packages are
Q1/Q3/Q702, Q1100/Q1101, U703, U1100/U1101 and U1106. Check the actual
parts and probe access on the assembled fixture.

## Staged scope

The fixture includes the six pot/CV inputs and their local references,
the buffered SEL.CV input and presence detector, the two-digit display
and both FX indicators. The Processor supplies the ordinary CV
receivers and SEL.CV ADC guard. The display has the I²C pull-ups on its
own switched 3.3 V rail.
Dedicated MIDI RX and MIDI plug detect, two generic GPIO, DGND, and the eight reserved
CV/bypass presence lines end at front-face test pads. The fixture can probe these contacts
independently of a future isolated receiver or additional presence detectors.

The native fixture carries the three product mates, four bench-foot holes
and the H102 support hole. KiCad checks all 50 reflected pad centers and
net assignments. The routing checkpoint connects both audio channels, the
control and display circuits, the three supplies, both returns and the
reserved probe contacts. The connector escapes use the outer layers and
short local In2.Cu routes near J1 and J3. In2 retains the supply trunks
and In1 retains the analog and digital return fills. Eight J3 signal
escapes occupy about 50 mm of In2.Cu in total, with a longest single
route on In2 of 13.82 mm.

The J1 THRSH and LOW escapes run 6.01 mm and 1.97 mm on In2, respectively.
They cross portions of the In1 DGND area. The buffered SEL.CV route also
crosses In1 DGND for about 21 mm. Check CV transfer and noise with the
display active on the mated fixture. [Powered qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

Refilled KiCad DRC reports zero unrouted connections, zero dangling traces
or vias, zero physical errors, zero schematic mismatches and zero warnings.
The mating check passes for all 50 contacts and the support bore on both
Processor layouts.
[Updated copper plots](board-mockups.md#copper-layers)

The AQY212EHAX STEP model at U1105 includes a pin-1 recess. Its silkscreen
dot sits beyond the package outline. The remaining TO-92 packages also use
exterior pin-1 dots. Bars outside the leaded LED lands and
marks on the SMT diode footprints identify the cathode end. The standard
SMT IC footprints carry their own pin-1 marks. Verify the revised plots with solder-mask subtraction
and inspect the part markings after assembly.

The right audio stage uses the AD823ARZ-R7 SOIC-8. The Processor uses
the same amplifier candidate for left audio. The two LM2903DR SOIC-8
bypass receivers preserve the fixture isolation shunts. Both channels send
their bypass commands to the Seed3.
[Native placement and routing proof](two-board-cv-feasibility.md#native-kicad-proof-of-concept) ·
[Physical qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

Keep the codec-side shunts open on first power. Probe each return separately
and preserve the Processor's AGND/DGND bond. With all sources removed, check
every rail and return contact through the mated pair before fitting the Seed.
Use the Processor rack inlet. The two local bypass supply selectors can be
opened or configured to use the qualified bench supply, following the
[inter-board power and shunt notes](dev-v1-board-interface.md).

Test the routed supplies and power-off behavior with the assembled pair.
Use the [physical three-mate map](usb-c-adapter.md#shared-mechanical-placement-and-seating)
and [fabrication waves](fabrication-waves.md) when staging bench checks.
