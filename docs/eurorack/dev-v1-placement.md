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
[Current native render](figures/dev-v1-through-hole-bench.png) ·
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

### Routing and assembly before CV integration

The preceding layout had 3,846 track segments and 122 vias. KiCad reported 22
unrouted connections across the four copper layers. The amber lines below
mark unresolved connections in the captured schematic. This checkpoint predates the native protected CV blocks. [Routing checkpoint](dev-v1-control-sections.md#routing-checkpoint)

![Dev v1 copper and remaining connections](figures/dev-v1-routing-layout.png)

![Bare Dev v1, through-hole assembly and SMT-passive assembly](figures/dev-v1-current-assembly.png)

[Full-size bare board](figures/dev-v1-current-bare.png) ·
[Through-hole assembly](figures/dev-v1-current-through-hole.png) ·
[SMT-passive assembly](figures/dev-v1-current-smt-passives.png) ·
[Routing vector](figures/dev-v1-routing-layout.svg)

Both assembled views include Seed3, the through-hole ICs and the mechanical
parts. The SMT-passive view fits the chip model in place of the leaded model
at the PCB's 79 native dual lands (72 resistors and seven capacitors). This pass added
34 axial/1206 choices while retaining the through-hole pad locations and
existing copper.
The broader [placement study](figures/dev-v1-dual-land-assembly.png)
added trial footprints to a separate overlay. Check footprint-library
and schematic parity, alternate pad connectivity, courtyard, mask and
silkscreen before promoting additional sites into the normal PCB.

The top legend identifies 362 of the 365 footprints, marks bench
supplies and probes, and places the board name and a 25.6 × 4.1 mm
white serial field in the upper-right corner. Use the schematic and
KiCad assembly view to locate C1223, R1201 and R1222. Read R309, R311
and R313 before installing the resistor bodies. Check print legibility
and the serial-field ink finish at the first-board inspection.
[Assembly legend guidance](fabrication-waves.md#circuit-board-assembly-legends)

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
The two regional In1.Cu AGND fills share the existing board return and
preserve the AGND–DGND net tie. The SEL.CV summing-node copper stays on
F.Cu with a local VREF_A guard and no vias. A rule area clears the
back and both inner copper pours beneath the guard.

KiCad 10.0.8 reported zero unrouted connections, physical DRC findings
and schematic parity findings with the saved copper and after refill.
Configured ERC reported zero findings, and the package check counted
196 passive alternate lands. The existing project rule severities remain
in force. The top silkscreen shows 528 of 540 designators and retains the
writable serial field. Use the assembly layers for the remaining designators.
[Assembly options](figures/dev-v1-protected-cv-assembly.png) ·
[Top silkscreen](figures/dev-v1-protected-cv-silkscreen.png)

![Dev v1 copper after protected CV integration](figures/dev-v1-protected-cv-routing.png)

### Bare-board quote and release review

Quote the 250 × 190 mm bench layout as four-layer 1.6 mm FR-4, with
1 oz outer copper, 0.5 oz inner copper, lead-free HASL and white top
silkscreen as the starting profile. Confirm the shop's standard stack,
finish and price at its actual minimum lot. These are quote inputs.
[JLCPCB capabilities](https://jlcpcb.com/capabilities/Capabilities?type=1)

The drill data includes 56 plated slots. Thirty have a length less than
twice their width. Ask the fabricator to confirm those short slots in the
CAM review, including the 0.8 × 1.5 mm slots on J1701, before changing
footprints or ordering. JLCPCB publishes a 2:1 requirement for plated
slots. PCBWay lists shorter slots as a separate process tier.
[JLCPCB slot rules](https://jlcpcb.com/capabilities/Capabilities?type=1) ·
[PCBWay slot rules](https://www.pcbway.com/capabilities.html)

Review the regulator and fault-current paths, long ADC routes and their
returns, slot and hole fit, silk after mask subtraction, and the source
matched Gerber and separate PTH/NPTH drills. Use the staged purchasing
BOM and first-power plan for the initial mono bench build. Assembly,
powered checks and SEL.CV leakage measurements follow in #109.
[Dev v1 design scope](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[Purchasing BOM PR](https://github.com/tahoma/t3k-diy-euro/pull/156) ·
[First-power plan](dev-v1-bringup.md)

#### Passive package audit before fabrication

The current PCB has 196 dual-land sites, including 32 capacitors and 164
resistors. New CV cells account for 89 sites. Of the 30 previously
single-land nonpolar capacitors with 2.50 mm lead
pitch, 19 now have compact perpendicular 0603 lands. The drill centers
and holes are shared with the original through-hole position. Keep the
specified dielectric, voltage rating and capacitance under bias. Use
C0G for the 15 pF and 20 pF audio capacitors and check the response on
the assembled board.

| Added alternatives | References                                                                                      |
| ------------------ | ----------------------------------------------------------------------------------------------- |
| Compact capacitors | C1, C2, C52, C60–C62, C83, C202–C204, C212, C900, C930, C960, C1223, C1230, C1701, C2602, C2603 |
| Existing resistors | R4, R53, R54, R205, R206, R211, R212, R216, R2604                                               |

C9, C201, C211, C213, C214, C610, C611 and C1222 intersect existing copper
with the new lands. The other three, C901/C931/C961, share a schematic
footprint assignment. A local encoder trace jog was checked on the
previous PCB for C931 and would enable that group. R309 needs a reference
label move. R930 fits individually and shares a footprint assignment with
R900 and R960, where the alternate lands conflict with existing traces.
The remaining single-land resistor sites need local copper changes or
more clearance. Keep C80, C81, C82 and C1220 polarized leaded parts until
electrolytic fit, ESR and supply behavior have been checked. Keep the
leakage-sensitive SEL.CV parts on single footprints.
[Full resistor fit checklist](dev-v1-resistor-footprints.md)

### Seed3 seating and probe access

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
