# Two-board CV placement feasibility

The product targets in [ADR 0011](decisions/0011-single-product-v1-layouts.md)
are 8 HP euT3K Mono and 10 HP euT3Ks Stereo with one SMT assembly face per PCB.
The wider screen supplies placement geometry for the native KiCad pass.
Verify routing, tolerances, the assembled 39.8 mm PROG clearance, and the
product BOM. The compact screens below record the two-face Processor
comparison and the sites displaced by the PROG service reserve.
[#35 placement](https://github.com/tahoma/t3k-diy-euro/issues/35) ·
[#20 packaging](https://github.com/tahoma/t3k-diy-euro/issues/20) ·
[#21 PROG](https://github.com/tahoma/t3k-diy-euro/issues/21)

## Native KiCad proof of concept

The wide product layouts now use the real schematic footprints and nets
for power, audio, bypass, the six pot/CV links, SEL.CV and its presence
signal, encoder, display, FX, and panel ID. The ordinary CV links land
on J2.9/.10/.12/.13/.14/.16 and pass through the Processor receiver
circuits before reaching Seed header H22–H27. The buffered SEL.CV link
uses J2.17 and the receiver on H28. The separate qualified presence
receiver drives H33/D26. Physical J1/J2 datums are (106.00, 39.65) mm
and (97.25, 49.50) mm across the wide boards and Dev v2. J1.27 and J1.29
are reserved physically and electrically for MIDI RX and plug detect.
J1.6/.7 carry the single I²C bus for the display and future expansion.

| Board           | Schematic footprints on outline | Open pad connections | Schematic parity findings |
| --------------- | ------------------------------: | -------------------: | ------------------------: |
| Dev v1 baseline | All                             | 0                    | 0                         |
| Dev v2          | 271 / 271                       | 0                    | 0                         |
| Processing v1   | 196 / 196                       | 100                  | 0                         |
| Mono v1         | 167 / 167                       | 40                   | 0                         |
| Stereo v1       | 216 / 216                       | 153                  | 0                         |

Counts come from the native KiCad 10.0.8 boards with refill and
schematic parity. Board-only support holes are outside the schematic
count. Dev v2 has no DRC findings. Processing has footprint and
silkscreen warnings. Mono has 40 mechanical and two thermal findings.
Stereo has 39 mechanical and seven thermal findings. The jack rotations
reopened traces on both panels. The counts include remaining display
connections on both product I/O boards.
Dev v1 has zero DRC findings. Its Qingpu fabrication drawing correction
produces identical Gerber and drill geometry to the quote baseline.

The Mono route keeps both left audio links, buffered SEL.CV and
panel ID continuous across J2 and closes three local CV op-amp
feedback connections and the SCL bus. Stereo connects all four J2 audio links,
both analog rails and the right-channel feedback network. The Stereo
SEL.CV summing node stays on the rear copper without a via. The
right codec-output route still needs length and transition review.

Processing routes both MIDI signals around the provisional PROG cutout.
J1.27 reaches H15/D14 through R4, with R5 holding RX high when the front
end leaves the contact open. J1.29 reaches H7/D6, with R6 holding detect
low. Dev v2 exposes the signals on TP1801 and TP1803. Mono and Stereo
name the contacts and leave them open on the v1 front ends.

After refill, KiCad closes both connections with zero schematic parity
findings, copper-rule errors, or new opens elsewhere. The cutout, parts,
and existing routes retain their positions. The new RX path is 175 mm
with 12 vias and the new plug-detect path is 84 mm with seven vias.
The cuts and existing CV routes constrain the two outer layers. The
draft uses In2 for 73 mm of RX and 53 mm of plug detect, with In1 kept
for ground. The In2 and rear-layer routes change reference domains.
Review the RX detour and its return before layout acceptance in
[#55](https://github.com/tahoma/t3k-diy-euro/issues/55). On fabricated
hardware, check UART edges and idle, detect transitions, and injection
into audio and SEL.CV with the display and I²C active.

The remaining Processing ground work includes getting the Seed VIN
bypass capacitor C1 and regulator capacitor C82 back to DGND within
their local power layouts. Stereo needs space for both I²C traces in
the left-edge channel. In2 carries +12 V there, and In1 provides
AGND in that part of the board. Keep a continuous digital return
through the relocated bus corridor.

The wide MCP23017 package did not have a legal position on Mono. The
routing proof uses a single PCA9531D in a 1.27 mm SOIC-16 on each
product PCB. Its companion packages fit on the same rear face.
Mono locates it at (120.00, 38.00) mm at 0°, with 0.360 mm to the
nearest rear courtyard and 0.432 mm to the nearest front plated pad
in the driver placement screen.
Stereo locates it at (106.00, 121.25) mm at 90°, with 0.311 mm
minimum modeled body-to-land clearance after relocating the support
and five rear components. No new native clearance, drill or courtyard
findings involve the Stereo test packages. The trial releases the
existing expander and bus-translator area. It assigns seven outputs to
segments and one to complementary digit select. The decimal points
would be unused. Qualify the circuit, including startup blanking and
partial-power behavior, before implementing the new display driver.
The decimal points are unconnected. The product schematic hierarchies
pass ERC with zero errors. Native netlist checks cover all seven segment sinks
and the complementary digit select. The circuit runs the driver and
both digit anodes from one local 3.3 V regulator fed by switched
`CTRL_5V`. A common supply lets both sides of the display turn off
together. All segment outputs release at reset, so the display starts dark.
Two local 4.7 kΩ I²C pull-ups use the same 3.3 V rail. The shared
Processor has no unswitched display-bus pull-ups. Dev v2 implements
the same circuit with bench shunts for display power, SCL and SDA.
The pinned libDaisy uses open-drain with internal pulls disabled.
The STM32H750 ROM also configures PB9 as open-drain with no pull.
Bench checks cover brightness, digit ghosting and behavior as rack,
USB and optional bench accessories are powered in either order.
[PCA9531 datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9531.pdf) ·
[STM32 bootloader pin table](https://www.st.com/resource/en/application_note/an2606-stm32microcontroller-system-memory-boot-mode-stmicroelectronics.pdf#page=343) ·
[Display driver candidates](component-datasheets.md#mated-board-placement-and-routing-prototypes)

All 150 same-number J1/J2 pad centers match across the three
mated pairs in CAD. Run
[`tools/check_dev_v2_mating.py`](../../tools/check_dev_v2_mating.py)
with the two product board paths to check pad centers and logical net
assignments. The script also checks the intentionally unused product
contacts and Mono's grounding of the right codec input.
Keep checking the difference between plated-hole, courtyard and
physical body envelopes. Horizontal bypass-toggle throw keeps the
artwork centers and improves the room behind the face. The stock
actuator travel projects to ±5.24 mm, giving 2.43 mm to a Ø10 mm
gate plug on Mono and 1.76 mm on Stereo. Check the actual toggle
pivot, larger plug barrels and assembly tolerances.
The Qingpu fabrication outline now matches its off-center housing in
the STEP model. Include the protruding sleeve contact in body checks.
The fixed-center rotation study clears the STEP envelope by 0.517 mm
on Mono and 0.504 mm on Stereo. The Mono reflow moves the SEL.CV rail
relay and keeps the input amplifier in place. The Stereo reflow moves
the right audio amplifier and keeps its two input clamps in the same
local region. These are nominal modeled margins. Check the stock jack
lot, panel-hole registration and assembly yaw on fitted hardware.
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) ·
[E-Switch 100 drawing](https://configured-product-images.s3.amazonaws.com/Datasheets/100.pdf)

Check the physical shafts, jack axes, LED lenses and display centers
against the artwork with
[`tools/check_eurorack_panel_registration.py`](../../tools/check_eurorack_panel_registration.py)
using the KiCad Python environment. The Alpha pot origin is pin 1.
For the −90° installation, the origin is 2.50 mm right and 7.50 mm up
from the required shaft center. The initial native Stereo pass used the
shaft coordinates as the footprint origins. The corrected placement and
partial reroute register all 25 Stereo centers and 20 Mono centers to
the approved artwork.

Use each project's native `kicad-cli pcb drc --schematic-parity` to
count the remaining pad connections and rule findings. Keep signals on
the outer layers, the return planes on In1, and the power distribution
and spare ground fill on In2. Processing's redrawn In1 boundary gives
both CV receiver banks continuous AGND. The separate DGND region
remains continuous to the digital circuits, with NT1 the single bond.
Review the actual audio feedback and
bypass loops, the via-free guarded SEL.CV summing node, and the return
paths at plane transitions. A complete placement and routing proof
requires every footprint on the board, zero unintended open nets, and
mechanical clearance through the assembled stack. Check actual J1/J2
bodies, plated tails, mating travel, and the 39.8 mm PROG envelope.

### Upper J2 and stack support

J2 is at (97.25, 49.50) mm at −90° on the Processor front and I/O
back. A lower location would put the untrimmed 1.32 mm SLM tails into
the modeled 1 mm gap behind several jacks. J1 and J2 courtyards come within 0.345 mm on both
panel layouts. The projected SLM tail has at least 0.477 mm to the
Mono GAIN pot body and 2.710 mm to the Stereo GAIN pot body. Those
figures use the corrected Stereo shaft positions. Verify actual solder
fillets, mating travel and access before finalizing the connector.
[Samtec SLM mechanical drawing](https://suddendocs.samtec.com/prints/slm-1xx-01-x-x-mkt.pdf)

The shared Processor can carry two screened M2 holes and use one
per panel. The Mono candidate at (97.50, 84.375) mm clears the nearest
pot by 0.321 mm. The Stereo candidate at (105.75, 92.625) mm clears the
nearest fixed part by 0.341 mm and leaves the lower display-driver
pocket available. The Processor places both 2.2 mm non-plated holes.
Use only the stock mount for the fitted front panel. Check tool access
and board stiffness before selecting this assembly geometry. Dev v2
connects all 50 mating contacts, with an In2 feed for J2's analog
return and outer-layer signal routes.

## What fits

The compact screen keeps the earlier panel controls, J1/J2 datums,
28 × 113 mm Processor, closed under-Seed reserve and v2 placement keepouts.
It counts the full 247-site protected CV candidate inventory, including
the 58 shared rail, reference and supervision slots. It also represents
each board's movable baseline electronics and the fixed footprints.
The selected trial uses a 0.25 mm raster, a 0.5 mm edge setback,
opposite-face plated-tail projections with 0.15 mm allowance and
0.20 mm added to each trial envelope's dimensions. Stereo also
reserves 1 mm fan-out strips at J1/J2.
[Original placement ledger and Dev fixture trials](full-cv-placement.md)

| Layout                                         | CV sites placed | Finding                                                                                                                           |
| ---------------------------------------------- | --------------: | --------------------------------------------------------------------------------------------------------------------------------- |
| Dev v1 standalone                              |         247/247 | Bench envelope capacity screen. Dev v1 now has a natively placed and routed board.                                                |
| Dev v2 + Processor v2, earlier bench trial     |         247/247 | Fits on the roomy fixture. This uses its earlier 189/58 partition.                                                                |
| 6 HP Mono, fixed through-hole baseline         |          No fit | 4,244 mm² usable across four faces versus 6,381 mm² of CV courtyards. Reclaiming the entire under-Seed reserve adds just 182 mm². |
| 6 HP Mono, one SMT face per board              |         135/247 | Best run for the electrical cut below. All 112 missed sites are on the Processor.                                                 |
| 6 HP Mono + shared two-face SMT Processor      |         247/247 | Full envelope fit with the standard reserves and 55 existing movable sites placed.                                                |
| 8 HP Stereo + same shared two-face Processor   |         247/247 | Identical Processor XY and allocation. All 65 movable Stereo I/O sites fit.                                                       |
| 6 HP Mono, full UF006446 service-sweep reserve |         216/247 | All 55 movable sites still have positions. Thirty-one CV sites miss.                                                              |
| 6 HP Mono, tapered PROG sensitivity            |         232/247 | Illustration of a shorter/narrower service reserve. Fifteen CV sites miss.                                                        |

The compact trials place **81 CV sites on the rear of each I/O board**,
**73 on the Processor's I/O face** and **93 on its rack face**. The same
Processor result serves both panel variants. The rack face fits 54
0603 resistors, 18 0805 capacitors, five 1206 capacitors, four SOD-123
diodes and 12 SOT-23 sites. The Seed pocket stays closed. Use
manufacturer-derived AQW212EHAX and AQY212EHAX land envelopes in the
fit pass. The passives use compact single lands in this SMT study.
Final part selection, lead access, soldering and the product BOM still
require review.
[Panasonic AQW21 drawing](https://industry.panasonic.com/ac/cdn/e/control/relay/photomos/catalog/semi_eng_ge2a_aqw21_e.pdf#page=6) ·
[Panasonic package guide](https://industry.panasonic.com/ac/cdn/e/control/catalog/semi_eng_selection.pdf#page=88)

![Mono and shared Processor placement](figures/mono-cv-two-board-fit.png)

[Editable Mono diagram](figures/mono-cv-two-board-fit.svg) ·
[Mono machine-readable placement](../../hardware/eurorack/cv-placement/two-board/mono-frontier-placement.json)

![Stereo and the same shared Processor placement](figures/stereo-cv-two-board-fit.png)

[Editable Stereo diagram](figures/stereo-cv-two-board-fit.svg) ·
[Stereo machine-readable placement](../../hardware/eurorack/cv-placement/two-board/stereo-frontier-placement.json)

## 8 HP Mono and 10 HP Stereo, one SMT face per PCB

The wider panel pair gives each PCB one SMT assembly face in the placement screen. A
**39.00 × 113 mm** common Processing PCB places **208/208** movable
footprint envelopes on its I/O-facing side. The count includes 34 existing sites
and the provisional local reference, D26 receiver and moved SEL.CV
guard parts scoped in [#16](https://github.com/tahoma/t3k-diy-euro/issues/16).
Through-hole parts still enter from whichever face their mechanical
function requires. The 40.34 mm Mono faceplate allows **0.67 mm per
side** between the nominal Processing outline and faceplate edges.

| PCB                      | SMT face        | Movable sites placed | Included in the count                         |
| ------------------------ | --------------- | -------------------: | --------------------------------------------- |
| Shared Processing        | I/O-facing      |              208/208 | Existing circuits and revised CV receivers.   |
| 8 HP euT3K Mono I/O      | Processing side |              100/100 | 79 CV/support sites and 21 baseline sites.    |
| 10 HP euT3Ks Stereo I/O  | Processing side |              151/151 | 86 CV/support sites and 65 baseline sites.    |

The I/O placement includes the centered SEL controls and rotated jack
land envelopes. The euT3Ks through-hole capacitors C212 (right audio
rail bypass) and C50 (right bypass filter) now mount on the
Processing-facing side, with their plated tails on the panel face.
The closest new body has 0.15 mm to an already padded encoder tail
in the nominal screen. The 27 mm trial span from C212 to U21 still
needs tighter placement for the native audio layout. The eight
sensitive SEL.CV sites stay within 9.37 mm of the Mono jack and 9.01 mm
of the Stereo jack in XY.

Both I/O boards use the same **8.59 × 14.50 mm right-edge PROG notch**,
from 13.00 to 27.50 mm below the panel top. It covers the trial deep
8 × 14 mm socket body with 0.25 mm allowance and opens to the board
edge. The shallow mounting flange sits in front of the I/O PCB.
Processing has a separate, larger cable and withdrawal cut. Check the
actual cable mold, corner radius and copper setback in #20 and #21.

The trial moves the connector pair left and the Seed3 socket 12.00 mm
right and 4.50 mm down. The Processing screen reserves the shifted
11.18 × 37.2 mm PROG withdrawal envelope, another 0.50 mm around the
cutout and 1 mm routing strips at both mates. It uses a 0.5 mm component
edge setback and 0.20 mm allowance per footprint dimension. Power parts,
test points and the reserved MIDI space move to free the edges of the
cable and Seed envelopes. Roughly 11% of usable planar area remains
after packing, in small pockets.

Connector centers use the same panel centerline on both I/O boards and
the shared Processing PCB. X increases rightward and Y is measured down
from the top of the faceplate.

| Connector | X from centerline | Y from panel top | KiCad study X, Y     |
| --------- | ----------------: | ---------------: | -------------------- |
| J1        |          −8.00 mm |         17.65 mm | (106.00, 39.65) mm   |
| J2        |          −7.75 mm |         99.50 mm | (106.25, 121.50) mm  |

The projected J1 body has about 1.04 mm or more to the display solder
tails before stack allowances. The early screen gave the lower J2
about 1.01 mm to the simplified jack-tail envelopes. The native part
geometry exposes the front-side solder clearance in the
[native proof](#native-kicad-proof-of-concept). Verify connector guidance
and solder-tool access before selecting the final mate.
[Current panel sketches](front-panel-sketch.md#single-sided-assembly-study)

Routing, fabrication tolerances, the narrow Processing shoulder beside
the PROG cutout, the bend at the extender and the full **39.8 mm**
assembled depth remain open. Plated tails cross the Mono fan-out
reserves at each mate. Split the copper escape around those tails and
verify the guide holes and standoff bodies across all boards. Quote the
larger boards and single-sided assembly together to estimate the net
manufactured cost change.
The protected CV receivers and shared rails retain their electrical review
gates. [PROG and Seed3 motion](usb-c-adapter.md#moving-the-seed3-toward-the-face)

### Processing circuit locality

A second placement pass used the native Processing schematic netlist
and trial footprint pad centers to bring the left-audio feedback,
clamps and bypass capacitors closer to U20. It also moved the Seed VIN
bypass capacitor toward the VIN and ground pins. The six provisional
CV cells use the input isolation, amplifier, filter and ADC-shunt
relationships from the parameter circuit model as placement guides.
The same 208 courtyard envelopes fit on one face within the existing
board outline, connector datums and PROG reserves.
[Parameter circuit model](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter-cell-through-hole.cir)

| Left-audio pad pair                   | Packed trial | Circuit-local trial |
| ------------------------------------- | -----------: | ------------------: |
| U20.1 to R202.2, input feedback       |      26.5 mm |              4.1 mm |
| U20.1 to C203.2, input feedback       |      62.9 mm |             12.7 mm |
| U20.7 to R206.2, output feedback      |      51.1 mm |              6.7 mm |
| U20.7 to C204.2, output feedback      |      54.1 mm |             12.5 mm |
| U20.8 to C201.1, positive rail bypass |      15.1 mm |             13.3 mm |
| U20.4 to C202.1, negative rail bypass |      55.9 mm |              8.8 mm |

These are straight-line spans between estimated pad centers. For the
native placement, place feedback and bypass parts against their IC
pins, then route those loops and the converter supply/return loops
before packing the remaining passives. Check the J2 pad escape, the
route to each Seed ADC and a continuous analog return. Inspect the
critical routes individually and use schematic parity and DRC to
review the completed placement. The [native proof](#native-kicad-proof-of-concept)
now includes the assigned pad nets. Finish the routes and verify
the implemented loop lengths before qualifying single-sided assembly.
[#34 schematic integration](https://github.com/tahoma/t3k-diy-euro/issues/34) ·
[#35 placement review](https://github.com/tahoma/t3k-diy-euro/issues/35)

## Electrical cut and routing gates

Keep each channel's pot overlap limiter and rack attenuator on the I/O
board. Put each remaining ordinary CV cell on the Processor as a unit,
including both isolation contacts, the amplifier, its feedback and the
ADC limiter and shunt. The I/O board keeps the six buffered wipers, pot
references and all 42 SEL.CV/D26 candidate sites. Keep all 58 shared
support slots on the Processor for the capacity check.

Each ordinary channel uses one J2 contact for the selected attenuated
signal. The six contacts feed protected Processing receivers before they
reach the Seed ADC. Capture the local supplies, quiet returns and
power-loss behavior on all four mated boards together. Keep the SEL.CV
summing-node guard and reference on I/O and its ADC-side protection on
Processing. Preserve D26 and every reserved CV and bypass presence
contact. Keep dedicated MIDI on J1.27/.29 and expansion on the panel
I²C bus. The envelopes assign no signal pad nets.
[J1/J2 contract](dev-v1-board-interface.md#j2-lower-connector-20-logical-contacts) ·
[CV circuit trials](through-hole-cv-study.md) ·
[Inter-board electrical and mating review](interboard-cv-review.md)

On Mono, the first eight SEL.CV summing and guard parts fit together
within 9 mm of the available rear pocket. The closest projected SOIC-8
seat is about 27.9 mm from the jack center. Route the low-impedance
jack source to the 2.2 MΩ resistor and guard the short high-impedance
node locally. On Stereo, the same eight candidate sites fit within
9.18 mm of the jack center. Check actual routed length, leakage,
insertion and 61-slot selection during circuit qualification.

## Clearance and decision gates

The UF006446 straight-withdrawal reserve was screened independently.
The full 11.18 × 37.2 mm projected sweep reduces Mono to 216 candidate
sites. A test taper from 11.18 to 6.4 mm improves that to 232.
The suggested 4.5 mm Seed shift at fixed J2 puts the J3 H20 ground
drill 0.799 mm from the J2.6 audio output drill. Their radii sum to
0.95 mm, giving 0.151 mm overlap before the annular rings. Keep this
movement out of the native layout. Stereo also retains the projected
display-to-J1 overlap, roughly 14.00 × 2.08 mm in XY. Check that
intersection in the assembled stack and rerun both placement maps
with the accepted cable, body heights, solder tails, tolerance,
tool access and connector travel at 39.8 mm.
[PROG and Seed3 motion](usb-c-adapter.md#moving-the-seed3-toward-the-face)

The two-board packing result supports continuing the common Processor
trial. The next decision depends on a legal cable route and native
routing for the six CV links. A same-gap partial Params board can
be reconsidered if the two-board layout still runs short. Its
available gross area is about 2,137 mm², and the current populated
I/O layouts lack a common pocket for the trial 24-pin mate. An
additional full stack spacing would reach about 47 mm before the
cable. Any adopted daughterboard also needs its own clearance,
interface, assembly and cost review.
[Params envelope and connector](full-cv-placement.md#optional-params-daughterboard)

## Replay the placement screens

Start from the saved overlays in `build/eurorack-cv-fit` from the
[original replay](full-cv-placement.md#regenerate-the-kicad-overlays).
Run the commands from the repository root. The reader accepts
`KICAD_FOOTPRINTS` if KiCad libraries are installed elsewhere.

```sh
repo=$PWD
study="$repo/hardware/eurorack/cv-placement/two-board"
out="$repo/build/eurorack-two-board-fit"
mono_result=smt-frontier-3face-exact-margin0.2-guard9-109_110.json

node "$study/read-placement-geometry.mjs" "$repo" "$out"
TRIALS=8 MODE='^smt-frontier-(2face|3face)$' PHOTOMOS=exact CV_MARGIN=.20 \
  NATIVE_FIRST=8 GUARD_RADIUS=9 GUARD_ANCHOR=109,110 \
  node "$study/pack-mono.mjs" "$out"
node "$study/draw-mono.mjs" "$out" "$mono_result"
(
  cd "$out"
  MONO_RESULT="$out/$mono_result" MONO_FORM=left SELECT_TRIALS='shared core guard' \
    node "$study/pack-stereo.mjs" "$repo"
  node "$study/draw-stereo.mjs" result-stereo-with-mono-shared-core-guard-12.json \
    geometry.json stereo-cv-placement.svg
)

for sweep in full tapered; do
  PROG_SLOT="$sweep" node "$study/read-placement-geometry.mjs" "$repo" "$out/$sweep"
  trials=8
  if [ "$sweep" = tapered ]; then trials=7; fi
  TRIALS="$trials" MODE='^smt-frontier-3face$' PHOTOMOS=exact CV_MARGIN=.20 \
    NATIVE_FIRST=8 GUARD_RADIUS=9 GUARD_ANCHOR=109,110 \
    node "$study/pack-mono.mjs" "$out/$sweep"
done
```
