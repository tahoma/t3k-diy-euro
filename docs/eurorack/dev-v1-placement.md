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

## Before routing

- Confirm the two bypass toggle footprints and the optional TRS MIDI jack.
  Decide whether the DNP J4 connector needs its existing footprint or a
  through-hole live-bench alternative. Park the DNP devices outside the
  basic signal-routing assumption until the configuration is reviewed.
- Resolve the two VSSOP footprint sites which have 0.15 mm land spacing
  against the 0.20 mm board clearance rule. Keep the provisional U1103 and
  U1221 off the placement until the package or fabrication rule is decided.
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

## Placement verification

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
