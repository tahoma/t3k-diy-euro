# Standalone Dev v1 placement draft

Open the [standalone KiCad project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro)
or the [native placement](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb).
The current bench envelope is **220 × 155 mm**. The board has four M3 clearance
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
switches, the draft contains 502 of 508 electrical footprints and all four M3
holes. Sharing the fault switches recovered 320 mm² of courtyard area with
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
