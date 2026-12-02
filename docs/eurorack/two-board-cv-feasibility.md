# Two-board CV placement feasibility

The product targets in [ADR 0011](decisions/0011-single-product-v1-layouts.md)
are 8 HP T3K Mono and 10 HP ST3K Stereo with one SMT assembly face per PCB.
The wider screen supplies placement geometry for the native KiCad pass.
Verify routing, tolerances, the assembled 39.8 mm PROG clearance, and the
product BOM. The compact screens below record the two-face Processor
comparison and the sites displaced by the PROG service reserve.
[#35 placement](https://github.com/tahoma/t3k-diy-euro/issues/35) ·
[#20 packaging](https://github.com/tahoma/t3k-diy-euro/issues/20) ·
[#21 PROG](https://github.com/tahoma/t3k-diy-euro/issues/21)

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
| Dev v1 standalone                              |         247/247 | Through-hole on the bench outline. Candidate pads still need native schematic integration.                                        |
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
footprints on its I/O-facing side. The count includes 34 existing sites
and the provisional local reference, D26 receiver and moved SEL.CV
guard parts scoped in [#16](https://github.com/tahoma/t3k-diy-euro/issues/16).
Through-hole parts still enter from whichever face their mechanical
function requires. The 40.34 mm Mono faceplate allows **0.67 mm per
side** between the nominal Processing outline and faceplate edges.

| PCB                      | SMT face        | Movable sites placed | Included in the count                         |
| ------------------------ | --------------- | -------------------: | --------------------------------------------- |
| Shared Processing        | I/O-facing      |              208/208 | Existing circuits and revised CV receivers.   |
| 8 HP T3K Mono I/O        | Processing side |              100/100 | 79 CV/support sites and 21 baseline sites.    |
| 10 HP ST3K Stereo I/O    | Processing side |              151/151 | 86 CV/support sites and 65 baseline sites.    |

The I/O placement includes the centered SEL controls and rotated jack
landing envelopes. The Stereo count includes two baseline through-hole
capacitors on the control face. The eight sensitive SEL.CV sites stay
within 9.37 mm of the Mono jack and 9.01 mm of the Stereo jack in XY.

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
tails before stack allowances. J2 clears the lower I/O solder-tail
envelopes by about 1.01 mm with the selected jack rotations. The flow
into native KiCad placement starts with these datums, then the Seed3
socket, rotated jack land patterns, power and audio blocks, and finally
the protected CV groups. Verify connector guidance and solder-tool
access together with that pass. [Current panel sketches](front-panel-sketch.md#single-sided-assembly-study)

Routing, fabrication tolerances, the narrow Processing shoulder beside
the PROG cutout, the bend at the extender and the full **39.8 mm**
assembled depth remain open. Plated tails cross the Mono fan-out
reserves at each mate. Split the copper escape around those tails and
verify the guide holes and standoff bodies across all boards. Quote the
larger boards and single-sided assembly together to estimate the net
manufactured cost change.
The protected CV receivers and shared rails retain their electrical review
gates. [PROG and Seed3 motion](usb-c-adapter.md#moving-the-seed3-toward-the-face)

## Electrical cut and routing gates

Keep each channel's pot overlap limiter and rack attenuator on the I/O
board. Put each remaining ordinary CV cell on the Processor as a unit,
including both isolation contacts, the amplifier, its feedback and the
ADC limiter and shunt. The I/O board keeps the six buffered wipers, pot
references and all 42 SEL.CV/D26 candidate sites. Keep all 58 shared
support slots on the Processor for the capacity check.

The allocation crosses one selected analog signal per ordinary channel.
The existing six J2 contacts are allocated to bounded Seed-ready signals.
The trial attenuator produces bipolar signals. Keep them off that
interface until the revised domains, local supplies, ground returns and
power-loss behavior are agreed. Prove both mismatched mating directions
electrically safe, or prevent mixed mating mechanically. Keep the SEL.CV
guard and output reference local, budget the supplies and enable signals
for the I/O circuitry, and preserve D26, the SPI expansion and the other
reserved presence contacts. The envelopes assign no signal pad nets.
[J1/J2 contract](dev-v1-board-interface.md#j2-lower-connector-20-logical-contacts) ·
[CV circuit trials](through-hole-cv-study.md)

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
