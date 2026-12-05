# Processor-mated Dev v2 bench fixture

Open the [Dev v2 KiCad project](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pro).
The 180 × 145 mm fixture carries the Processor **above** the controls
side, with Seed3 and the rack-power header accessible from above. Bench
controls and probe pads sit outside the 39 × 113 mm Processor projection.
Use the four outer M3 holes for 6 mm insulating feet, installed with
M3 × 5 mm screws from the top so the bench contacts the nylon feet.
The lowest modeled toggle terminals extend 3.51 mm below the PCB,
leaving about 2.49 mm nominal clearance before solder and tolerances.
[Current dual-land placement views](full-cv-placement.md#dev-v2) ·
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

| Area                  | Current capture                                                                   |
| --------------------- | --------------------------------------------------------------------------------- |
| Processor interface   | J1 and J2 on the control face, with shared Processing facing down into the mates. |
| Power and returns     | TP1/TP2 protected ±12 V, TP3 CTRL_5V, TP4 DGND and TP5 AGND.                      |
| Audio                 | Left rack-level paths, local right codec stage and four jack links.               |
| Right codec isolation | JP12 connects the local input stage to J2.3. JP13 connects J2.7 to the driver.    |
| Bypass                | Both Seed3 command paths, with bench supply shunts and test posts.                |
| SEL and panel ID      | Three encoder links and fixed ID `0x3` using R305 (2.7 kΩ) from J2.19 to J2.20.   |

Fit one 1% resistor at R305, using either the axial or 1206 lands.
Probe TP301 (ID) relative to TP302 (AGND). With the Processor’s 10 kΩ pull-up,
the nominal ratio is 21.26% of the ADC reference, or 0.702 V at 3.3 V. The
accepted code window is `[101/512, 117/512)` of the ADC reference. Use the Dev v1
selector or replace R305 for alternate-ID experiments.
[Fixed ID schematic preview](figures/dev-v2-fixed-frontend-id.png) ·
[Front-end ID map](frontend-identification.md) ·
[Bench qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

## Upward Processor mount

The coordinates and checker below apply to the native two-body routing proof. For the
next pass, reflect all three mates and the M2 standoff from the
[working product floorplan](usb-c-adapter.md#shared-mechanical-placement-and-seating) across
the same centerline. Preserve all 50 logical contacts and update the mating checker for the
three footprints. Dev v2 has bench access to the Seed3 port. Use the packaged I/O and
Processing stack to verify that the Seed3 can seat with the extender connected.

The two mating footprints use 1.27 mm pitch within a row, 2.54 mm
between rows and 0.80 mm drills. Dev v2 mounts both sockets on F.Cu.
Flip the Processor about the longitudinal centerline at x = 114 mm,
with its F.Cu facing down. The Dev v2 pad coordinates are
`x = 228 mm − x_processor` and `y = y_processor`. In native KiCad
coordinates this puts the fixture's J1 at (122.00, 39.65) mm at 180°
and J2 at (130.75, 49.50) mm at −90°. The socket pad numbering mates each
contact to the same-number Processor contact. The eight presence probe
pads sit along the top edge with the other expansion probes.

Use H102 at (122.25, 92.625) mm on Dev v2 with H102 at
(105.75, 92.625) mm on the Processor. A stock M2 through-fastener and
insulating spacer clamp the two boards at this point. Fit the stock 10 mm
spacer only if the fully seated sample measures within its allowed
stack tolerance. Check that tightening preserves contact engagement and board
flatness. Fit the Dev v2 foot at each outer Ø3.2 mm hole.
[Stock mounting hardware](component-datasheets.md#mated-stack-and-dev-v2-bench-hardware)

Run the [mating checker](../../tools/check_dev_v2_mating.py) using KiCad's
`pcbnew` Python environment whenever either footprint or its placement changes.
It checks all 50 same-number pad centers, mating sides, paired net names,
J1 power assignments and the support drill alignment. Use the coupon to
verify the pin-1 marks, seating height and retention before applying power.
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
the assembly BOM. Check the actual parts and probe access on the assembled fixture.

## Staged scope

The fixture includes the six pot/CV inputs and their local references,
the buffered SEL.CV input and presence detector, the two-digit display
and both FX indicators. The Processor supplies the ordinary CV
receivers and SEL.CV ADC guard. The display has the I²C pull-ups on its
own switched 3.3 V rail.
Dedicated MIDI RX and MIDI plug detect, two generic GPIO, DGND, and the eight reserved
CV/bypass presence lines end at front-face test pads. The fixture can probe these contacts
independently of a future isolated receiver or additional presence detectors.

All 271 schematic footprints, four bench-foot holes and the H102 support hole are placed.
KiCad 10.0.8 reports zero unconnected items, zero schematic parity
findings and zero DRC violations on the refilled board. All 50 J1/J2
same-number lands match the Processor's reflected centers and net names.
ERC reports zero errors and eight local/global same-name label warnings
for the connected CV nets.
The SEL.CV presence flag escapes J1.12 on In2 for 2.68 mm, referenced
to In1 DGND between its plated-hole and via clearances. It then
continues on the outer layers.

Front silkscreen adds exterior pin-1 dots for the PhotoMOS receiver
and TO-92 packages. Bars outside the axial diode and LED lands identify
the cathode end. The standard SMT footprints carry their own pin-1 or
cathode marks. KiCad reported zero DRC and schematic parity findings
after the marking pass.

The right audio stage uses the AD823ARZ-R7 SOIC-8. The Processor uses
the same amplifier candidate for left audio. The two LM2903DR SOIC-8
bypass receivers preserve the fixture isolation shunts. Both channels use
the Seed3 for bypass. The standalone Dev v1 carries the experimental
analog-switched audio path.
[Native placement and routing proof](two-board-cv-feasibility.md#native-kicad-proof-of-concept) ·
[Physical qualification #128](https://github.com/tahoma/t3k-diy-euro/issues/128)

Keep the codec-side shunts open on first power. Probe each return separately
and preserve the Processor's AGND/DGND bond. With all sources removed, check
every rail and return contact through the mated pair before fitting the Seed.
Use the Processor rack inlet. The two local bypass supply selectors can be
opened or configured to use the qualified bench supply, following the
[inter-board power and shunt notes](dev-v1-board-interface.md).

Test the routed supplies and power-off behavior with the assembled pair.
Use the current [inter-board pinout](dev-v1-board-interface.md) and
[fabrication waves](fabrication-waves.md) when staging bench checks.
