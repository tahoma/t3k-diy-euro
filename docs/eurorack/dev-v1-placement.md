# Standalone Dev v1 layout and fabrication review

The routed Dev v1 is a **250 × 190 mm**, four-layer bench board. It carries
the Seed3, 16-pin rack inlet, both audio and bypass paths, six protected
pot/CV channels, buffered SEL.CV, the push encoder, the two-digit display
and the experiment headers. The board has four M3 clearance holes.
Use the Seed3's onboard USB-C port from the top edge.

[KiCad project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro) ·
[Native PCB](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb) ·
[KiCad Board overview](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_sch) ·
[Circuit and test references](../../hardware/eurorack/README.md#dev-v1-bench-board) ·
[Purchasing BOM](dev-v1-purchasing-bom.md) ·
[First-power plan](dev-v1-bringup.md)

The first quote package was exported from [`152e3a4`](https://github.com/tahoma/t3k-diy-euro/commit/152e3a407d98e01304502a2fc252404a88e389c7).
Hold fabrication until #108 reviews the product-matched display, SEL.CV
qualification and ADC selector changes. The earlier package predates those
changes. Export fresh Gerbers and separate drill files against the reviewed
BOM for the next quote and CAM review.
Physical assembly and powered testing remain in #109.
[#108 design](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[#109 hardware qualification](https://github.com/tahoma/t3k-diy-euro/issues/109)

## Assembly and copper views

Solder the PCA9531D, AO3400A and SEL.CV qualification gate on their
front SMT lands. Fit all 27 DIP sockets.
Leave U1701 and U1720 empty until the MIDI and Select Bus circuits are
exercised. The left and right bypass controls drive the Seed3. The two-pin
JP201 shunt connects its left codec output to the driver for normal use and
opens for isolated bench checks. [Bench sequence](dev-v1-bypass-controls.md#bench-verification)

The board previews show the leaded and SMT options for resistors,
capacitors and axial diodes. The renders use generic KiCad socket bodies
scaled to their specified heights. Confirm IC seating and extractor
access on the first assembly.

| Socket                            | Full fixture | First power | Empty socket in full fixture |
| --------------------------------- | -----------: | ----------: | ---------------------------- |
| DIP-4, 7.62 mm row spacing        | 2            | 0           |                              |
| DIP-6, 7.62 mm row spacing        | 1            | 0           | U1701                        |
| DIP-8, 7.62 mm row spacing        | 23           | 1           | U1720                        |
| DIP-14, 7.62 mm row spacing       | 1            | 0           |                              |

[Dev v1 purchasing BOM](dev-v1-purchasing-bom.md) ·
[First-power assembly checks](dev-v1-bringup.md#unpowered-inspection-and-initial-link-state)

![Current Dev v1 bare board and both assemblies, including axial diode alternates](figures/dev-v1-current-assembly.png)

[Full-size bare board](figures/dev-v1-current-bare.png) ·
[Through-hole assembly](figures/dev-v1-current-through-hole.png) ·
[SMT resistor, capacitor and diode assembly](figures/dev-v1-current-smt-passives.png) ·
[Oblique socket detail](figures/dev-v1-dip-socket-detail.png) ·
[All-layer copper vector](figures/native-board-layers/dev-v1-copper.svg) ·
[Assembly rendering source](../../hardware/eurorack/cv-placement/dev-v1-dual-land-study.mjs)

## What Dev v1 can prove

The standalone fixture proves the circuits in stages. Compare the active
Dev v1 BOM and circuit sheets with the product design at the
[#35 placement draft](https://github.com/tahoma/t3k-diy-euro/pull/169).
Supported variants, measured equivalence and the product BOM remain review
items. [Dev v1 purchasing BOM](dev-v1-purchasing-bom.md) · [Fabrication waves](fabrication-waves.md)

| Circuit              | Dev v1 evidence                                                                                                                                                                                                                                                                                                    | Check on the mated product configuration                                                                                                                                                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Audio and bypass     | AD823ANZ and LM2903P are leaded versions of the product stage families. The audio gain/filter values are shared. Both bypass commands and the fixed codec dry path are available with isolation and probes.                                                                                                        | AD823ARZ-R7 and LM2903DR in their actual layouts, noise, thresholds, powered faults, return paths and stereo jack normaling.                                                                                                                                               |
| Six parameter CVs    | Bench front ends and protected receivers use the same nominal transfer circuits. Dev v1 uses leaded MCP6022, J111 and AQW212EH with split and Seed shunts. The 2–3 selector position parks each isolated ADC through 47 kΩ. The 1–2 position feeds the receiver into the ADC with the bench resistor disconnected. | Verify the actual product packages, jack leakage and inter-board references.                                                                                                                                                                                               |
| SEL.CV               | The 2.20 MΩ and 1.10 MΩ summing network and 100 pF filter represent the product transfer. Exercise patched 0 V and all 61 slots from a 1 kΩ source. Dev v1 uses the product panel flag and core rail-good qualification.                                                                                           | Verify A6 and D26 during insertion and partial-power transitions in #24/#106 and the mated #128 fixture.                                                                                                                                                                   |
| Display and controls | The shared PCA9531D, Houkem 2521, AO3400A and Same Sky encoder support the product firmware interface.                                                                                                                                                                                                             | Check the display order code and the physical stack. Qualify the compact E-Switch toggle, raised SunLED and Qingpu jack in the actual panel stack. Dev v1 uses the larger toggle and indicator and independent-detect Same Sky jacks on the eight parameter/bypass inputs. |
| Power and PROG       | The rack regulator and the stock Seed USB port support the initial pedal smoke test. Use the specified Dev bench modes and diode packages.                                                                                                                                                                         | Validate rack-only power, the selected SMT rectifiers, actual Seed socket and stock extender, the connector rail drop and reference continuity.                                                                                                                            |

## Four-layer routing and ground reference

The active board uses the [agreed four-layer assignment](decisions/0010-dual-land-passives-and-four-layer-routing.md).
The filled In1.Cu artwork covers 84.0% of the 250 × 190 mm outline. A broad AGND
pour serves audio and CV, with DGND regions under the power entry, the digital side
of Seed3, and the display. The clearances at MIDI isolation and beneath the
guarded SEL.CV summing node stay in place.

| Layer  | Current allocation                                                        |
| ------ | ------------------------------------------------------------------------- |
| F.Cu   | Components, signal routing and local power connections.                   |
| In1.Cu | Primary AGND and DGND pours and ground tracks.                            |
| In2.Cu | Power and distributed references, plus ground tracks and local AGND fill. |
| B.Cu   | Signal routing and local power connections.                               |

**NT1 is the only intentional AGND–DGND bond on the Dev v1 carrier.** Its
2 mm-wide F.Cu copper bridge spans the 2 mm gap between the pads. Each side
has a separate plated via into its own In1.Cu pour. Those pours connect to the
corresponding Seed3 socket pins, H40 for DGND and H20 for AGND. Daisy calls for
an external connection between those grounds. [Seed3 datasheet, p. 12](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=12)

![NT1 top-copper bridge at left and the separate In1.Cu pours beneath it at right](figures/dev-v1-nt1-detail.png)

[Editable NT1 diagram](figures/dev-v1-nt1-detail.svg)

The separate pours give digital switching current a local return path,
limiting shared impedance with the audio return. The short, wide bridge
limits the voltage difference between the two ground references when current
crosses the bond. Confirm continuity during [unpowered inspection](dev-v1-bringup.md#unpowered-inspection-and-initial-link-state)
and measure the actual noise on the assembled board. [Analog Devices grounding guide](https://www.analog.com/media/en/training-seminars/tutorials/MT-031.pdf#page=2)

In2.Cu distributes the rails on dedicated tracks and pours `CTRL_5V` and
`CV_RX_2V8` in the receiver area. The codec region uses available In2.Cu copper
for AGND, stitched to the main analog reference. The front-side rack
input and regulator capacitor loops retain their local geometry. The layer
check found no signal or supply tracks on In1.Cu. A 19.51 mm In2.Cu
escape connects LOW's bench-only 47 kΩ pull-down to pin 3 of JP972.
In receiver position 1–2 that branch is disconnected. The active receiver
and preset analog paths use the outer layers. In1.Cu provides the ground
reference for the LOW bench branch.

The return-path review checks the outer traces against both inner layers. The
codec fill and stitches improve the reference under the rear audio routes. Some
B.Cu stretches use the farther In1.Cu reference across openings in the In2.Cu fill.
The SEL.CV jack sleeve has a B.Cu ground connection and an AGND pour path
around the display's DGND area. Removing the old crossing recovered 29.1 mm²
of DGND copper in that area with no open connections.

The Seed-side audit removed three redundant AGND crossings and recovered another
17.2 mm² of DGND copper. R313 retains its In2.Cu ground connection and front
alternate-land tie. Seed3's analog ground and NT1 retain their existing paths
through the other layers. The D201 ground pad retains its local via and AGND
reference. Removing the AGND diagonal near D201 also allowed removal of its
unused branch on F.Cu and its unused via. All four codec return-path projections
match the preceding layout. The SEL.CV gate returns to DGND beside its local decoupling.
D8 uses its existing bypass receiver return. Keep the display returns on DGND through
the local regulator, PCA9531 and digit switches.

The guarded SEL.CV summing-node copper remains on F.Cu. The last 35.64 mm of the
preset ADC route stays on the outer layers across the display fanout. Include
ADC settling and both codec noise measurements with the display and USB active
in [bench qualification #109](https://github.com/tahoma/t3k-diy-euro/issues/109).
[All four copper layers](figures/native-board-layers/dev-v1-copper.svg)

![Dev v1 routed copper on all four layers](figures/native-board-layers/dev-v1-copper.png)

## Product parity layout review

KiCad 10.0.8 reports zero ERC findings, DRC violations, unrouted items and
schematic-parity differences with refill. The front-silkscreen audit checks 615
printed references against 666 assembly envelopes and finds zero overlaps.
The package audit verifies 281 resistor, 63 capacitor and 51 axial diode
dual-land footprints. The layout preserves the 250 × 190 mm outline and all
75 plated slots. The smallest nominal via ring is 0.15 mm. Review a fresh
Gerber and plated/non-plated drill export with CAM before placing an order.

## Plug detector placement and routing

The eight CV and bypass jack axes stay at their original locations. The
detectors and their individual isolation links are all on the component
face. New signal copper stays on F.Cu and B.Cu. The detector
returns use DGND with the existing In1.Cu split and NT1 ground bond. The longer
presence flag runs skirt the established audio and CV routing. Scope the flag
at its shunt and J9 while switching neighboring controls during bench tests.
[Probe locations and checks](dev-v1-bringup.md#plug-insertion-checks)

The quote layout clears 21 dangling-copper reports from earlier routing.
Twelve flagged track ends were on AGND and DGND. Five were on the right
bypass command, parameter CV paths, and display driver. The other four
reports were for vias with routed copper on just one outer layer.
Trimmed branches now stop at their last live pad, via, or junction. The
right bypass command retains its connection to JP11 at an explicit
junction. The ground cleanup preserves the active taps, the AGND stitching
via at (150.2, 169.8) mm, and the NT1 bond.

With zones refilled, KiCad reports zero DRC findings, open connections,
and schematic parity differences. The glyph audit found zero overlaps
between 622 front reference labels and the fitted-part envelopes. The
part and touch clearance, contact sequence, and powered behavior are
[#109](https://github.com/tahoma/t3k-diy-euro/issues/109) checks.

## Bare-board quote and release review

Dev v1 uses the through-hole 16-pin J5 and the front-mounted JP82/JP83 power
selectors. Follow the [source selection and 16-pin mapping](dev-v1-board-interface.md#dev-v1-bench-power-draft-14)
and the [optional Select Bus bring-up](dev-v1-midi-select-bus.md#standalone-dev-v1).
The shifted inlet and source selectors use local outer-layer reroutes. The
Select Bus sense node runs on F.Cu for about 12.1 mm, with the primary In1.Cu
DGND reference beneath its comparator area. Select Bus fault response,
powered-off loading and bit timing are bench checks in #109.
J5's body projection clears an 8 mm H1 washer by about 1.0 mm, and the
specified mated IDC socket stays inside the header's projected envelope.
Check ribbon bend, screw-tool access and plug withdrawal on the first board.
[Würth header drawing](https://www.we-online.com/components/products/datasheet/6120xx21621.pdf) ·
[Mating socket drawing](https://www.we-online.com/components/products/datasheet/6120xx23021.pdf)

Quote the 250 × 190 mm bench layout as four-layer 1.6 mm FR-4, with
1 oz outer copper, 0.5 oz inner copper, lead-free HASL and white top
silkscreen as the starting profile. Confirm the shop's standard stack,
finish and delivered price for five boards. Ask CAM to verify the separate
plated/nonplated drill files, the 0.60 mm nominal minimum slot width and its
finished tolerance, and the 0.30 mm via drill on a 0.60 mm pad (0.150 mm
nominal annular ring).
[JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities?type=1)

The native stackup and Gerber job record 35 µm outer copper and 17.5 µm
nominal inner copper. The CAD model uses 0.480 mm prepreg on either
side of a 0.515 mm core to keep the nominal 1.60 mm overall thickness.
Quote the shop's standard 1.60 mm construction with the specified
copper weights. Confirm its actual dielectric construction during CAM
review. The board has no controlled-impedance requirement.

Use plated slots at least twice as long as they are wide for JLCPCB. Keep the
250 × 190 mm outline and the pot, Qingpu jack and encoder centers. The eight
Same Sky `SJ3-35053D` CV and bypass jacks already meet the ratio. The right-angle
J1701 uses its own manufacturer's land pattern for the independent MIDI switch.

| Plated slots                       | Count | Width × length | Layout detail                                                            |
| ---------------------------------- | ----: | -------------- | ------------------------------------------------------------------------ |
| Alpha RD901F parameter pot tabs    |    12 | 1.10 × 2.30 mm | Orient along the line joining the two tabs, as on the Alpha drawing.     |
| Qingpu WQP518MA jack sleeve tabs   |     5 | 0.90 × 1.80 mm | Keep the slot axis and the existing copper land.                         |
| ACZ11 SEL encoder mechanical tabs  |     2 | 2.20 × 4.40 mm | Retain tab width and enlarge the copper land. Route around the new land. |
| Same Sky SJ3-35063BG MIDI contacts |     6 | 0.80 × 1.60 mm | Keep the slot axes in the manufacturer's mounting drawing.               |

The separate Excellon export contains 75 plated slots, all at least twice
as long as they are wide. The closest adjacent drill to a pot, Qingpu,
encoder or MIDI slot in the table is 0.557 mm away, edge to edge, at J1701's
detect contact. In #109, seat actual Alpha and ACZ11
tabs to verify the rounded slot ends, plating tolerance and soldered
retention. Verify J1701 cable entry and withdrawal with the surrounding
bench hardware installed.
[Top-entry jack fit and presence circuit](dev-v1-control-sections.md#dev-v1-plug-insertion-sensing) ·
[MIDI plug presence](dev-v1-midi-select-bus.md#trs-midi-plug-presence) ·
[Alpha drawing](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5) ·
[ACZ11 drawing](https://www.sameskydevices.com/product/resource/acz11.pdf#page=4) ·
[JLCPCB slot rules](https://jlcpcb.com/capabilities/Capabilities?type=1)

Review the regulator and fault-current paths, long ADC routes and their
returns, slot and hole fit, silk after mask subtraction, and the source
matched Gerber and separate PTH/NPTH drills. Use the staged purchasing
BOM and first-power plan for the initial mono bench build. Assembly,
powered checks and SEL.CV leakage measurements follow in #109.
[Dev v1 design scope](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[Purchasing BOM](dev-v1-purchasing-bom.md) ·
[First-power plan](dev-v1-bringup.md)

### Passive package audit before fabrication

The complete PCB has 342 resistor and capacitor dual-land sites, with 280 fixed resistors and 62
capacitors. That includes every DNP reference. Fit one component per
populated reference. Each SMT pad pair connects to the same two nets
as the leaded pads. All 342 SMT alternatives and all through-hole bodies
assemble on the front. The SMT
lands have solder-mask openings for hand soldering and no paste
apertures. The purchasing BOM identifies each package and face.

All 58 radial ceramic capacitors use centered perpendicular SMT pads.
Separate openings leave a solder-mask web at the 2.5 mm lead pitch.
The CV receiver banks use the 0603 cross. Eight sites use a 1206 cross.
The 16 Panel ID resistors use the same centered front-side 1206 footprint.
Their 0.90 mm designators sit outside the bank outline. The vertical
labels serve the left column and the horizontal labels serve the right
column. R314 is printed above the adjacent R69 courtyard.
Across the board, 273 resistors share the centered 1206 pattern.

![Consistent through-hole and 1206 lands next to the Panel ID selector](figures/dev-v1-panel-id-lands.png)

[Panel ID vector drawing](figures/dev-v1-panel-id-lands.svg)

The [capacitor footprint review](figures/dev-v1-capacitor-lands.svg) turns
each lead-hole axis horizontal at the same scale.
The 90° angle is measured between the two pad-center axes.

Four polarized 10 µF positions, C80/C81/C82/C1220, have front SMT
lands for 5 mm cans. Each 4.3 mm SMT pair turns 90° relative to the
plated leads. A centered pattern would overlap the copper of the 2 mm
pitch lead pattern. Offset the pair to keep the specified can lands,
separate solder-mask openings and the polarity mark. C81's positive
terminal goes to AGND and its negative terminal to the negative rail.
Check standoff clearance and regulator behavior
with the intended capacitors installed. The C901/C931/C961 and C1102
leaded holes keep their specified drill size and use a nominal 0.30 mm
radial annulus to clear the new pad copper. Check voltage rating,
dielectric and effective capacitance under bias when selecting parts.
Keep C0G for the 15 pF and 20 pF audio positions.

The SEL.CV summing net remains on the top copper without a via. Verify
leakage and the full 61-slot transfer with the actual footprint, assembly
cleaning and the 1 kΩ source under #109.
[Resistor assembly guidance](dev-v1-resistor-footprints.md) ·
[Dev v1 bench qualification](https://github.com/tahoma/t3k-diy-euro/issues/109)

### Axial diode assembly options

All 51 axial diode sites keep their plated leads and have a front SMT
option. Seat one package per reference. Pad 1 and the striped device end
are the cathode for both choices. The Vishay SOD-123 drawings number that
physical terminal 2. The PCB numbers follow the schematic's cathode and
anode pins. The FX LEDs and numeric display retain their optical footprints.

| Native parts and sites                  | SMT assembly candidate  | Package  | Bench comparison                                                       |
| --------------------------------------- | ----------------------- | -------- | ---------------------------------------------------------------------- |
| 10 BAT46 audio and bypass diodes        | Vishay BAT46W-E3-18     | SOD-123  | Dry noise and distortion, bypass gate thresholds.                      |
| 3 BAT85S sense and Baker clamps         | Vishay BAT54W-E3-18     | SOD-123  | Rail trip and fault release.                                           |
| D1701 optional 1N4148                   | Vishay 1N4148W-E3-08    | SOD-123  | Optional MIDI receiver detection.                                      |
| D1101–D1104 SEL.CV clamps               | onsemi FDLL3595         | MiniMELF | Product part. Measure settled leakage and all 61 slots, including 0 V. |
| D1130 SEL.CV core rail inhibit          | Vishay BAT54W-E3-18     | SOD-123  | Product part. Qualify both rail startup and shutdown orders.           |
| D1720 1N3595 Select Bus clamp           | onsemi FDLL3595         | MiniMELF | Unpowered bus loading and negative fault clamp.                        |
| D80–D84 and D1100 power Schottky diodes | Nexperia PMEG4010ER,115 | SOD-123W | Forward drop, heating, inrush and reverse leakage.                     |
| 16 1N4148 presence-detector diodes      | Vishay 1N4148W-E3-08    | SOD-123  | Ring bias isolation, reverse base clamp and leakage.                   |
| 9 BAT46 presence-detector diodes        | Vishay BAT46W-E3-18     | SOD-123  | Detector rail clamp, output LOW and powered-off leakage.               |

Fit D1100–D1104 and D1130 in their SMT lands for the shared SEL.CV circuit.
The other diodes default to axial parts. Compare alternate packages separately in #109. Check the
warm 100 mV/1 kΩ backfeed limit at the inactive supply, and verify SEL.CV
isolation with jack faults and partial power. Keep D84, D1701 and D1720 empty
until their optional tests. The F.Cu guard and via-free SEL_SUM route
remain the reference for comparing the low-leakage diodes.

Four SOD-123 sites (D7, D51, D201 and D211) use a local offset or rotated
land pair and short outer-layer ties to preserve the existing plated
leads. See the [routing checks](#four-layer-routing-and-ground-reference)
for the current board results.
[BAT46W](https://www.vishay.com/docs/86406/bat46w.pdf) ·
[BAT54W](https://www.vishay.com/docs/86408/bat54w.pdf) ·
[1N4148W](https://www.vishay.com/docs/86356/1n4148w.pdf) ·
[FDLL3595](https://www.onsemi.com/pdf/datasheet/fdll3595-d.pdf) ·
[PMEG4010ER](https://assets.nexperia.com/documents/data-sheet/PMEG4010ER.pdf)

## Assembly silkscreen

Top-side marks outline the fitted Seed3 and the Panel ID resistor bank.
Breaks keep the lettering, contact areas and USB approach clear. The
Seed3 marks show the module envelope across both socket rows.

The 28 conventional DIP sites and all eight TO-92 IC sites have exterior
pin-1 dots. A triangle identifies the PCA9531 pin-1 corner. The
electrolytic leaded and SMT options have external bars at the negative
end, matching the package stripe. Axial diode and FX LED bars identify
the cathode. D201 and D51 have independent bars for their leaded and SMT
options. D2900, D3006 and D3014 use the visible cathode `K` in their
tight silkscreen areas.

Run `python3 tools/check_dev_v1_silk_clearance.py` from the repository root.
It tests KiCad's plotted reference strokes against same-face courtyards
and the nominal fitted Seed3 and pot washer envelopes. The current
layout has **621 printed references and zero overlaps**. Use the assembly
layers for references without silkscreen. Standard KiCad DRC separately checks silk against solder mask
and nearby ink. Check an actual-size print with the intended parts at
the first assembly.

## Seed3 seating and probe access

The SPI header J8, reserved-presence header J9 and SPI power jumper JP2
sit beside the fitted module. Probe the posts from above. The nominal
Seed3 projection clears the J8 and JP2 courtyards by at least 0.68 mm
and the J9 courtyard by at least 2.88 mm in plan view. Check the actual
lead housings and probe clips on the assembled board in #109.
[Breakout pinout](dev-v1-bringup.md#seed3-bench-breakouts)

![Dev v1 bench breakout posts beside the fitted Seed3 projection](figures/dev-v1-seed3-breakouts.png)

[Editable vector](figures/dev-v1-seed3-breakouts.svg)

![Dev v1 with the Seed3 installed](figures/dev-v1-seed3-installed.png)

![Annotated top view of the Seed3 and nearby probe posts](figures/dev-v1-seed3-probe-access.png)

The mockup uses the routed Dev v1 PCB and Electrosmith's Seed3 STEP.
Its 2.0 mm nominal male-header shoulder
rests on the generic 8.5 mm sockets, putting the Seed3 PCB underside
about 10.5 mm above the carrier. The render shows the optional TP1–TP4
power posts fitted. JP201 is shown without its removable shunt.
[Electrosmith CAD files](https://docs.daisy.audio/hardware/Seed3/#cad-files)

All probe posts lie outside the Seed3 outline. TP201, the left codec input,
is the closest, at 6.1 mm from the module outline to the post center and
about 4.8 mm to the edge of its plastic base. There is only about 1.1 mm
between the bare TP201 and JP201 header bases. Approach TP201 from the
open side, away from JP201. The panel-ID and analog-ground posts are
over 9 mm from the left edge of the Seed3. The USB-C receptacle sits
about 2.6 mm inside the carrier edge. The centered 12 mm-wide straight
plug approach clears the nearby footprint projections.

Confirm probe-body and lead clearance using the selected sockets, actual
hooks, an installed JP201 shunt, and a USB plug during #109. The pictured
gaps are nominal CAD measurements. Use KiCad CLI and Pillow to reproduce
the figures with the [render source](figures/render-dev-v1-seed3.py).
