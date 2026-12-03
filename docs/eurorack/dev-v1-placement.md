# Standalone Dev v1 placement draft

Open the [standalone KiCad project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro)
or the [native placement](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb).
See [the integrated protection layout](#native-protected-cv-integration) below.
The working integrated layout uses a provisional **250 × 190 mm** enclosure-free bench outline. The board has four M3 clearance
holes, an approach at the top edge for the Seed's onboard USB cable, and
six control columns that keep each CV jack with its pot and probes.
[Annotated floorplan](figures/dev-v1-pcb-floorplan.png) ·
[Editable diagram](figures/dev-v1-pcb-floorplan.svg) ·
[KiCad 3D study](figures/dev-v1-pcb-iso.png)

In the first size comparison, all 500 eligible electrical footprints fit
at 220 × 155 mm. The 200 × 140 mm and 210 × 150 mm trials left 127 and 38
of those candidates unplaced. This screen held packing style and access
reservations constant, before mapping the new jack and encoder footprints.
Recheck the envelope after parts and routing are settled. The area-only
[pricing model](v1-design-bom.md#standalone-dev-v1-pcb-allowance) compares the
three sizes on the same basis.

After assigning the 14 control footprints and sharing the ordinary CV fault
switches, the full-CV placement study contained 502 of 508 electrical footprints
and all four M3 holes. Sharing the fault switches recovered 320 mm² of courtyard area with
the surviving components kept in place.

The initial placement keeps power and VIN service near the supply entry,
leaves probe-post access around the signal groups, and keeps the optional
raw Select Bus input and standalone 5 V feed away from the Seed receiver.
USB handling, tall components, soldering access and clips need a physical fit
check. The trial geometry does not establish a fabricated outline or a final
layer count.

## Layout checks

- Keep the J5 supply entry, regulator loop and rail decoupling close.
  Preserve the single AGND/DGND bond, clean codec returns and quiet H21
  reference. Leave room for guarded SEL.CV routing and for the return paths
  of the optional display and serial receiver.
- Reserve access for ADC-source shunts and a temporary bounded test harness.
  Verify USB cable reach, insert/remove stroke and hand clearance with the
  received Seed and real controls. Route and verify in stages, beginning
  with supply and left audio. Check stock pedal compatibility before enabling
  optional sections.
- Use the [first-power and stock smoke plan](dev-v1-bringup.md) for the
  assembled board. Final BOM, DRC, polarity and netlist review belong to #108.
  Record powered rail, backfeed and signal results in #109.

## Initial placement verification

KiCad physical DRC reported zero findings. Schematic parity reports six
missing footprints only, for J4, J1701, SW1, SW2, U1103 and U1221. The XML
comparison verified all 1,333 logical pad assignments on the placed parts.
KiCad's DRC report lists 499 unrouted entries. The board connectivity API
counts 1,133 open pairs in the placement baseline. It is a placement review
source.

## First routing pass

The raw ±12 V input has seven 1.00 mm front-copper segments without vias.
J5 pins 1 and 2 reach D81.1. J5 pins 9 and 10 reach D80.2 and D82.2.
That reduces the connectivity count to 1,128 open pairs. Physical DRC still
reports zero violations and the same six footprint omissions.
[Raw input copper](figures/dev-v1-raw-power-routing.png)

## Regulator and decoupling

C82 and C83 sit below U80. Moving three resistors to their own signal blocks
made room for the short capacitor paths while keeping J5, U80, D82, D83 and
the seven existing raw-input traces in place. Seventeen new 1.00 mm traces
connect D82 to the regulator input, the output to D83, and each capacitor to
U80's supply and return pads. Through-hole pads connect layers at the
component leads. The measured copper path including return is 13.37 mm for
C82 and 10.08 mm for C83. Physical DRC still reports zero findings. The
board connectivity API counts 1,122 open pairs.
[Regulator copper](figures/dev-v1-converter-routing.png)

## First-power branches

The local power pass connects the converter and optional J6 feeds to their
JP80 throws, TP1 and TP2 to their respective sides of JP1, and the first
positive protection probe to D80/C80. J5 return pins 3–8 are tied together
at the header. This adds 34 front- and back-copper segments with no new
vias and reduces the board connectivity count to 1,110 open pairs.

Complete the J5, U80 and J6 system returns, the AGND bond, negative
protection and remaining rail probes, JP80 common to JP1, and JP1 to the
Seed. Confirm copper thickness, thermal margin and switching behavior
before first power.

## Left audio jack isolation

The input tip connects to JP3.1 and TP108. The output tip connects to JP4.2
and TP106. Fifteen 0.80 mm front-copper segments make these two routes without
vias and leave the existing power copper untouched. The board connectivity API
counts 1,106 open pairs. The shunts still isolate the left audio stage.

The jack sleeves, analog return and codec-side signal paths remain open.
Group the left input amplifier and its feedback parts and the output driver
and its feedback parts before routing those nodes. Check guard and reference
current paths with the return layout.

## Earlier full footprint trial

The [control fit trial](dev-v1-control-footprints.md#remaining-bench-controls-and-connectors)
adds the two through-hole toggles, optional TRS MIDI jack and through-hole
J4. J4 and J1701 remain DNP. The trial adds both original active parts with
KiCad's TI DGK footprint `Package_SO:Texas_S-PDSO-G8_3x3mm_P0.65mm`. Its
0.45 mm lands at 0.65 mm pitch meet the 0.20 mm copper rule without a
clearance exception. This footprint still calls for fine-pitch soldering.
Check the chosen fab's copper and solder-mask limits and the bench soldering
method. Confirm availability and review any alternative before changing
the amplifier or translator.
[TI OPA2391 datasheet and DGK drawing](https://www.ti.com/lit/ds/symlink/opa391.pdf) ·
[TI TCA9800 datasheet and DGK drawing](https://www.ti.com/lit/ds/symlink/tca9800.pdf)

TP80, TP81, TP201–TP203, TP481 and TP482 use 2.54 mm through-hole header
posts in place of the seven inherited flat test pads. This gives the draft
54 posts for hook probes. Check probe access and exposed conductive hardware
with modules, cables and adjacent shunts installed.

All 508 electrical footprints and four mounting holes now have trial
positions. Regroup the SEL.CV summing-node parts and confirm cleaning and
leakage controls before routing that high-impedance path. The physical and
schematic-parity reports are clear. The 73 existing segments are unchanged.
Including the six newly placed footprints, the board connectivity API counts
1,133 open pairs. Copper routing and mechanical qualification remain in
progress.

## Left amplifier placement

Move C204 next to the U20 output amplifier, put the source selector
JP201 closer to the Seed, and move the R205 summing resistor and R204
shunt toward their respective signal nodes. The two C204 pad-to-U20
distances fall from 20.2 mm and 23.6 mm to 4.0 mm each. The H18-to-JP201
input distance falls from 43.6 mm to 20.2 mm. JP201 output to R205 grows
from 23.8 mm to 34.1 mm, so the combined wet-side selector path improves
from 67.3 mm to 54.3 mm. These are straight-line distances between pad
centers. The change preserves all 73 routed segments.

Bring the input feedback and clamps nearer U20 before routing the
active stage. Place the R203/R204 codec divider and local decoupling as
a group and give the low-level signal nodes a quiet analog return.

## Earlier through-hole amplifier trial

This trial changed both bypass comparators to the product LM2903P circuit,
the six parameter CV amplifiers to MCP6022-I/P DIP, and the shared pot
reference to a TO-92 LM4040 and DIP AD823ANZ buffer. It placed 511 linked
electrical footprints and four mounting holes, and kept the 220 × 155 mm
outline, 73 routed segments and 151 control, connector, probe and fixture
positions.

The trial moved 19 unrouted passives. The HIGH amplifier moved 116 mm
from its former location and the pot reference amplifier moved 58 mm.
The HIGH amplifier, SEL.CV reference and right bypass comparator's
unused-input resistor needed closer grouping. KiCad reported zero ERC,
physical DRC or schematic-parity findings and 1,136 open connections.

## Through-hole single-board layout

Dev v1 uses the onboard display, isolated through-hole controls and probe
posts. All accessory test paths are local except external power and the
optional 3.3 V I²C port. The display driver and readout are placed in the
SEL area. Four unrouted encoder resistors moved by 7–12 mm to make room
for the DIP expander. The 73 existing routed segments and 220 × 155 mm
outline were preserved.

The current package check covers the 33 dual-land through-hole tuning
sites. [ADR 0010](decisions/0010-dual-land-passives-and-four-layer-routing.md)
extends the footprint choice to eligible fixed-value passives and moves
routing to four copper layers. The board-level ground tie is copper. The ordinary CV
and SEL.CV conditioners need a through-hole design that meets the existing
transfer, fault and mixed-power specifications. Their existing probe
posts and default-open Seed links stay accessible. The earlier circuits
remain as separate design studies.
[Current assembly and copper views](#current-assembly-and-copper-views) ·
[Display and accessory circuit](dev-v1-indicators.md) ·
[CV electrical targets](protected-cv-prototypes.md)

This checkpoint has 325 electrical footprints and four mounting holes.
KiCad 10.0.8 reports zero configured ERC, physical DRC or schematic
parity findings. The existing project rule settings are unchanged.
All 73 routed segments are retained, with 499 unrouted entries in the
CLI report. Routing, the complete BOM, and fabrication outputs remain
open under [#108](https://github.com/tahoma/t3k-diy-euro/issues/108).
Use [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) for the
assembled board checks.

### Power, audio and control routing

The four-layer Dev v1 draft now routes the rack and service power return,
JP80 through the open-by-default JP1 link to Seed VIN, the two rail probes,
and the protected bipolar feeds to the left codec amplifier and the optional
analog bypass. Move the VIN bypass capacitor to the corner of the Seed socket.
The AGND and DGND paths meet at NT1 with a via on each side of the copper
bond. Keep the rack/service isolation and shunt choices from the
[first-power plan](dev-v1-bringup.md).

Group the audio feedback and local decoupling around U20 and U21. The
left jack, codec, gain and optional dry-switch routes use F.Cu and B.Cu.
The right audio pass connects the corresponding right jack and codec
paths, both protected analog supplies, and its AGND return. Route all
sixteen panel ID shunt positions, the pull-up from H21,
the filter, the ID probe and their analog return. The two inner layers
carry the core power and much of the ID breakout. No schematic pin, option
or footprint package changed.

Complete the encoder contact, isolation and filter routes to Seed3.
Route the SEL.CV tip and normal to their own raw probes, and the stimulus
probes to the disconnected sides of their jumpers. Keep the raw jack
separate from both ADC and D26. Connect the two gate/toggle bypass
receivers, their isolated supply branches and the two FX indicator
circuits. Short same-net traces connect the axial or radial leads with
the matching SMT lands at all 33 previously captured alternate sites.

![Dev v1 routing checkpoint with all four copper layers](figures/dev-v1-routing-checkpoint.png)

KiCad 10.0.8 reports zero configured ERC, physical DRC and schematic parity
findings. The draft keeps all 329 footprints and the original 73 tracks,
and now has 2,282 track segments and 19 vias. The board ratsnest fell
from 620 to 227 connections. The Dev v1 package checker passed with
33 native passive alternate sites. The broader dual-land and CV overlays
remain placement evidence. Trial ADC escapes reached five Seed pins only
with 162–208 mm traces. The next placement pass should bring the ADC
shunts and pulldowns closer to Seed3 for short local escapes. Finish the
return geometry, pot/CV and display routing, and native capture of the
isolated protection blocks before BOM and fabrication review. Check the
long gate probe branches and codec return paths during #109.
[Dev v1 design #108](https://github.com/tahoma/t3k-diy-euro/issues/108)

### Native protected CV integration

Dev v1 now has all six leaded parameter receivers, their regulator and
rail supervisor, the buffered SEL.CV input, the independent normal-contact
detector and both Seed isolation paths in native KiCad. This added 175
electrical footprints and took the board to 540 footprints including the
four mounting holes. [Schematic and bench interfaces](dev-v1-control-sections.md#protected-conditioning-at-the-bench)

The 220 × 155 mm fit scattered critical analog parts into distant
pockets. The 250 × 190 mm working outline keeps six receiver groups in the
lower strip and SEL.CV to the right of its existing jack. The summing node
stays on top copper, with no vias. Review guard geometry, connector reach,
mounting, and fabrication pricing before settling the outline.

The routing candidate closes the remaining 250 connections from PR #153.
It routes the six parameter transfers from their pots and jacks through
the protected receivers, probes and Seed-side shunts. It also completes
the shared supplies, SEL.CV and D26 paths, display I²C and optional MIDI.
The linked In1.Cu AGND fill serves the CV and SEL sections. NT1 is the
AGND–DGND bond. The SEL.CV summing-node copper stays on
F.Cu with a local VREF_A guard and no vias. A rule area clears the
back and both inner copper pours beneath the guard.

The native layout gives every fixed resistor, capacitor and axial diode
a leaded and an SMT land on the front face, including DNP sites. The drawing shows
the assembly lands and surrounding copper. Use the PCB designators on
silkscreen or F.Fab to identify individual positions. The board name
and writable serial field sit in the open lower-right corner of the front face.

![Dev v1 front assembly lands and rear copper](figures/dev-v1-dual-land-faces.png)

[Editable rendering source](../../hardware/eurorack/cv-placement/render-dev-v1-dual-land-faces.mjs) ·
[Full-resolution vector](figures/dev-v1-dual-land-faces.svg)

### Current assembly and copper views

The bare board and both assemblies use the same native PCB. The two
assemblies show the leaded or SMT choices at fitted resistor, capacitor
and axial diode sites. Each populated view shows all 30 DIP sockets, with 27 ICs seated.
U610, U1701 and U1720 are empty for later bypass, MIDI and Select Bus experiments. The
socket leads use the corresponding DIP IC holes. The top legend marks
the bench supplies, probes and lower-right serial field.

The renders use generic KiCad socket bodies scaled to the specified
4.2 mm and 5.1 mm seating heights. The oblique detail shows the empty
U610 socket beside seated ICs. Confirm actual fit and extraction access
with the received parts on the first board.

| Socket                      | Full fixture | First power | Empty socket in full fixture |
| --------------------------- | -----------: | ----------: | ---------------------------- |
| DIP-4, 7.62 mm row spacing  |            2 |           0 |                              |
| DIP-6, 7.62 mm row spacing  |            1 |           0 | U1701                        |
| DIP-8, 7.62 mm row spacing  |           25 |           1 | U610, U1720                   |
| DIP-14, 7.62 mm row spacing |            1 |           0 |                              |
| DIP-28, 7.62 mm row spacing |            1 |           0 |                              |

[Dev v1 purchasing BOM](dev-v1-purchasing-bom.md) ·
[First-power assembly checks](dev-v1-bringup.md#unpowered-inspection-and-initial-link-state)

![Current Dev v1 bare board and both assemblies, including axial diode alternates](figures/dev-v1-current-assembly.png)

[Full-size bare board](figures/dev-v1-current-bare.png) ·
[Through-hole assembly](figures/dev-v1-current-through-hole.png) ·
[SMT resistor, capacitor and diode assembly](figures/dev-v1-current-smt-passives.png) ·
[Oblique socket detail](figures/dev-v1-dip-socket-detail.png) ·
[All-layer copper vector](figures/dev-v1-routing-layout.svg) ·
[Assembly rendering source](../../hardware/eurorack/cv-placement/dev-v1-dual-land-study.mjs)

### Four-layer routing and ground reference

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
for AGND, stitched to the main analog reference. The original front-side rack
input and regulator capacitor loops retain their local geometry. The layer
check found zero signal tracks on In1.Cu or In2.Cu and zero supply tracks on In1.Cu.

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
match the preceding layout. Keep the DGND crossings that connect R1120, the
U1221 I²C translator, and the D8 bypass clamp. Isolated KiCad refill trials
reported one open for each of those three branches when removed.

The guarded SEL.CV summing-node copper remains on F.Cu. The last 35.64 mm of the
preset ADC route stays on the outer layers across the display fanout. Include
ADC settling and both codec noise measurements with the display and USB active
in [bench qualification #109](https://github.com/tahoma/t3k-diy-euro/issues/109).
[All four copper layers](figures/dev-v1-routing-layout.svg)

### Plug detector placement and routing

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

![Dev v1 with the eight top-entry jack models](figures/dev-v1-top-entry-jacks-installed.png)

### Bare-board quote and release review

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
Generate the quote archive from the revised routed board.
[Würth header drawing](https://www.we-online.com/components/products/datasheet/6120xx21621.pdf) ·
[Mating socket drawing](https://www.we-online.com/components/products/datasheet/6120xx23021.pdf)

Quote the 250 × 190 mm bench layout as four-layer 1.6 mm FR-4, with
1 oz outer copper, 0.5 oz inner copper, lead-free HASL and white top
silkscreen as the starting profile. Confirm the shop's standard stack,
finish and price at its actual minimum lot. These are quote inputs.
[JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities?type=1)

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
as long as they are wide. The closest drill to any of the 25 changed slots
is 0.557 mm away, edge to edge, at J1701's detect contact. Include the drill
check with the matching quote package. In #109, seat actual Alpha and ACZ11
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

#### Passive package audit before fabrication

The complete PCB has 348 resistor and capacitor dual-land sites, including 283 fixed resistors and 65
capacitors. That includes every DNP reference. Fit one component per
populated reference. Each SMT pad pair connects to the same two nets
as the leaded pads. All 348 SMT alternatives and all through-hole bodies
assemble on the front. The SMT
lands have solder-mask openings for hand soldering and no paste
apertures. The purchasing BOM identifies each package and face.

All 61 radial ceramic capacitors use centered perpendicular SMT pads.
Separate openings leave a solder-mask web at the 2.5 mm lead pitch.
The CV receiver banks use the 0603 cross, and eight sites use a
1206 cross. Route around the selected lands before settling the copper.
C1109 moved 0.40 mm to keep the leaded and alternate bodies clear.
The 16 Panel ID resistors use the same centered front-side 1206 footprint.
Their 0.90 mm designators sit outside the bank outline. The vertical
labels serve the left column and the horizontal labels serve the right
column. R314 is printed above the adjacent R69 courtyard.
Across the board, 276 resistors share the centered 1206 pattern.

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
C82 moved 1.6 mm and C1220
moved 14.6 mm and rotated for clearance with either package. These were
the only changes to the through-hole placements in the single-face pass.
Check standoff clearance and regulator behavior
with the intended capacitors installed. The C901/C931/C961 and C1102
leaded holes keep their specified drill size and use a nominal 0.30 mm
radial annulus to clear the new pad copper. Check voltage rating,
dielectric and effective capacitance under bias when selecting parts.
Keep C0G for the 15 pF and 20 pF audio positions.

KiCad 10.0.8 reported zero configured ERC, physical DRC, unconnected
pads and schematic parity findings with both the saved and refilled
copper during the earlier single-face update. The 345 resistor and capacitor
sites include 17 DNP resistors and eight DNP capacitors. The board retains
the 250 × 190 mm outline. Run those checks again on the presence-enabled route.

The SEL.CV summing net remains on the top copper without a via. Verify
leakage and the full 61-slot transfer with the actual footprint, assembly
cleaning and the 1 kΩ source under #109. Pull Gerbers and drill files from
the reviewed source after the package audit. Earlier exports predate
the completed dual-land board.
[Resistor assembly guidance](dev-v1-resistor-footprints.md) ·
[Dev v1 bench qualification](https://github.com/tahoma/t3k-diy-euro/issues/109)

#### Axial diode assembly options

All 50 axial diode sites keep their plated leads and have a front SMT
option. Seat one package per reference. Pad 1 and the striped device end
are the cathode for both choices. The Vishay SOD-123 drawings number that
physical terminal 2. The PCB numbers follow the schematic's cathode and
anode pins. The FX LEDs and numeric display retain their optical footprints.

| Native parts and sites                  | SMT assembly candidate  | Package  | Bench comparison                                         |
| --------------------------------------- | ----------------------- | -------- | -------------------------------------------------------- |
| 10 BAT46 audio and bypass diodes        | Vishay BAT46W-E3-18     | SOD-123  | Dry noise and distortion, bypass gate thresholds.        |
| 3 BAT85S sense and Baker clamps         | Vishay BAT54W-E3-18     | SOD-123  | Rail trip and fault release.                             |
| D1701 optional 1N4148                   | Vishay 1N4148W-E3-08    | SOD-123  | Optional MIDI receiver detection.                        |
| D1101–D1104 1N3595 SEL.CV clamps        | onsemi FDLL3595         | MiniMELF | Settled leakage and all 61 slots, including 0 V.         |
| D1720 1N3595 Select Bus clamp           | onsemi FDLL3595         | MiniMELF | Unpowered bus loading and negative fault clamp.          |
| D80–D84 and D1100 power Schottky diodes | Nexperia PMEG4010ER,115 | SOD-123W | Forward drop, heating, inrush and reverse leakage.       |
| 16 1N4148 presence-detector diodes      | Vishay 1N4148W-E3-08    | SOD-123  | Ring bias isolation, reverse base clamp and leakage.     |
| 9 BAT46 presence-detector diodes        | Vishay BAT46W-E3-18     | SOD-123  | Detector rail clamp, output LOW and powered-off leakage. |

The existing axial parts remain the first-power build choices. Fit the
SMT alternatives when comparing the two packages in #109. Check the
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

### Assembly silkscreen

Top-side marks outline the fitted Seed3 and the Panel ID resistor bank.
Breaks keep the lettering, contact areas and USB approach clear. The
Seed3 marks show the module envelope across both socket rows.

Run `python3 tools/check_dev_v1_silk_clearance.py` from the repository root.
It tests KiCad's plotted reference strokes against same-face courtyards
and the nominal fitted Seed3 and pot washer envelopes. The current
layout has **527 printed references and zero overlaps**. The 16
references without silkscreen remain identifiable on the assembly
layers. Standard KiCad DRC separately checks silk against solder mask
and nearby ink. Check an actual-size print with the intended parts at
the first assembly.

### Seed3 seating and probe access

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

The mockup uses the Dev v1 PCB from [PR #134](https://github.com/tahoma/t3k-diy-euro/pull/134)
and Electrosmith's Seed3 STEP. Its 2.0 mm nominal male-header shoulder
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
