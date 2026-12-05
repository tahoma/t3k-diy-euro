# Working front-panel sketches

Initial sketch: [#44](https://github.com/tahoma/t3k-diy-euro/issues/44).
Current layout and mechanical integration: [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

## Working bottom-PROG layout

Both panels put horizontal PROG at the bottom, PRESET and SEL together
at the top, and GAIN / THRSH / VOL above LOW / MID / HIGH. Mono keeps
SEL.CV between IN and OUT. Stereo puts SEL.CV in the top row.

The six pots share row centers at **Y33.25 and Y49.25 mm**. The 16.00 mm
pitch keeps the knob block together while giving the BYP row more room.
Mono uses columns at **X7.35 / 20.17 / 32.99 mm**, measured from the left edge.
The 12.82 mm pitch leaves **4.32 mm** between nominal Ø8.5 mm knobs and
**0.82 mm** between Ø12 mm washers. Check finger access with adjacent
modules and the intended knobs. Each pot sits over its corresponding
CV column. The upper mate clears the nearest pot by **3.89 mm** in
projection. The M2 spacer and its front head clear the nearest pot
by **0.63 mm** and **0.70 mm** respectively.

Both faces use the same row centers and legend baselines. Keep the
vertical spacing in the shared source so changes to fit or balance
apply to both widths.

| Row                  | Center Y (mm) | Legend baseline Y (mm) |
| -------------------- | ------------: | ---------------------: |
| Bypass               |         63.00 |                  69.20 |
| GAIN/THRSH/VOL CV    |         77.00 |                  83.50 |
| LOW/MID/HIGH CV      |         91.00 |                  97.25 |
| Audio / Mono SEL.CV  |        105.00 |                 111.55 |

Use **14.00 mm row pitch** and orient every Qingpu jack at **180° in
KiCad, sleeve toward the top**. This includes gate and SEL.CV jacks.
The modeled coincident-column gaps are **1.37 mm** at the closest
housing/terminal, **1.10 mm** between copper lands and **0.05 mm**
between the existing nominal rectangular courtyards. The Mono toggle
and gate sit between jack columns at X13.96 and X26.63 mm.
Each direct-mount LED moves 0.60 mm toward its toggle from the nominal indicator
center, to X19.82 mm on Mono and X12.65/X36.65 mm on Stereo. The group
legends are BYP, BYP.L and BYP.R. The LEDs light while processing.

A threaded E-Switch 200M toggle with a stock 0.80 mm shim and a raised
SunLED 2 mm through-hole indicator fit the modeled bypass row on both
faces. Keep up/down toggle travel in the sketch. The LED nose sits just
behind the face in a plain round drill.
See the [compact bypass stack check](front-panel-z-stackup.md#compact-bypass-fit-on-both-bottom-prog-stacks)
for the actual part drawings, pin reach and optical checks before
changing the native PCBs.

![Wide Mono and Stereo panels with horizontal PROG at the bottom](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.png)

| Center from top-left | 8 HP euT3K Mono    | 10 HP euT3Ks Stereo |
| -------------------- | ------------------ | ------------------- |
| PRESET display       | (11.35, 13.05) mm  | (11.70, 13.05) mm   |
| SEL                  | (30.00, 14.45) mm  | (40.30, 14.45) mm   |
| SEL.CV               | (20.42, 105.00) mm | (26.85, 14.45) mm   |
| Horizontal PROG      | (20.17, 118.00) mm | (25.25, 118.00) mm  |

The panel generator checks the visible hardware and mounting envelopes,
including the PROG screws at 16 mm pitch and the available rack-slot travel.
Both PRESET displays move up 1.20 mm for the 22-contact upper mate.
The PROG center, screw pattern and rear envelope are provisional until the
stock extender and rack clearance are checked. See the
[shared placement and seating study](usb-c-adapter.md#shared-mechanical-placement-and-seating)
for the connector, standoff and Seed3 coordinates. The native CAD transfer
places those datums, compact bypass parts and the rest of the front
hardware together after the mechanical review.
[Editable artwork](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.svg) ·
[Study centers](../../hardware/panel/concept/wide-placement/bottom-prog.json)

## Wide reference artwork and rack slots

The bottom-PROG layout inherits the wordmarks and rack slots from the
wide one-SMT-face placement screen.
The centered wordmarks join the same lowercase cursive `eu` outline to
the solid capitals at matching print height. The `u` tucks beneath the
T crossbar. Stereo joins a cursive `s` to the lower K arm. Each panel has
four rack slots centered on the fixed threaded-strip grid. The rows
are 3.00 and 125.50 mm below the top edge. The columns are 7.47 and 32.87 mm
from the finished left edge on euT3K, and 7.47 and 43.03 mm on euT3Ks.
The horizontal spans are five and seven 5.08 mm rack pitches.
All slots are 5.4 × 3.2 mm, allowing ±1.20 mm nominal horizontal travel
for an M3 shank. In #20, check that all four
screws start freely on a fixed-strip rack before releasing the panel.
[Wordmark dimensions and print checks](panel-print-requirements.md) ·
[Doepfer A-100 rack geometry](https://doepfer.de/a100_man/a100m_e.htm) ·
[EIS mounting-hole and rail tolerances](https://lzxindustries.net/eis/spec/part-core.html#mounting-holes)

The [wide upper-PROG reference](../../hardware/panel/concept/wide-placement/wider-fronts.svg)
shows the preceding placement proof. Its coordinates below describe that proof.

| Center from top-left | 8 HP euT3K Mono    | 10 HP euT3Ks Stereo |
| -------------------- | ------------------ | ------------------- |
| SEL                  | (20.17, 27.40) mm  | (32.25, 27.40) mm   |
| SEL.CV               | (20.42, 115.85) mm | (18.25, 26.90) mm   |
| PROG                 | (35.50, 20.25) mm  | (45.66, 20.25) mm   |

The native jack housings sit square to the PCB edges. The three upper
Stereo CV jacks sit at y = 93.85 mm from the panel top and align with
the matching pot columns. The rear projection uses native through-hole
pad bounds and J1/J2 body locations. Check registration when moving
component shafts or rotating housings. Both I/O trials use an
8.59 × 14.50 mm edge notch behind PROG. The placement study sets the shared connector datums and the
39.00 mm Processing outline. Routing, actual extender dimensions,
assembled fit and manufacturing costs still need verification.
[Editable front view](../../hardware/panel/concept/wide-placement/wider-fronts.svg) ·
[Rear projections](../../hardware/panel/concept/wide-placement/wider-rear-projections.png) ·
[Placement and mating results](two-board-cv-feasibility.md#8-hp-mono-and-10-hp-stereo-one-smt-face-per-pcb)

## PROG packaging

Keep the local edge reliefs and protect space around knobs and patched
jacks. Use the [under-Seed placement and seating study](usb-c-adapter.md#shared-mechanical-placement-and-seating)
and [bench assembly order](usb-c-adapter.md#bench-assembly-order)
for the working layout.

## Compact routing references

This section records the earlier 6 HP Mono and 8 HP Stereo layouts used
in the native KiCad drafts. Dimensions and fit figures below refer to
those compact layouts. Recheck the board stack and patched ergonomics on
the 8 HP and 10 HP targets under #20.

The [faceplate-to-I/O Z check](front-panel-z-stackup.md) tracks the shared mechanical datum,
seating heights and hardware clearance for all front components.

![T3K Mono and ST3K Stereo with screw-mounted PROG](../../hardware/panel/concept/current-layouts.png)

The stock screw-in PROG trial puts the extender at **y = 20.25 mm**.
The exact extender and rear clearance still need qualification. The
[PROG fit check](#lower-prog-fit-trial) records the mounting dimensions and
remaining assembly checks.

The solid **T3K** and **ST3K** wordmarks sit at the upper right of their panels.
The `PRESET` display and vertical USB-C port sit side by side. The port is labeled `PROG`
and sits near the right edge.
SEL sits below the display on Mono. Stereo puts SEL.CV and SEL in that row.
Mono SEL.CV stays in the lower jack bank. Component legends sit below their
hardware. `PROG` sits below the lower mounting screw at y=34.20 mm. The upper
selector legends use y=35.82 mm.

Use the [front-panel printing requirements](panel-print-requirements.md) to check finished
ink geometry before exporting the artwork for fabrication.

## Panel labels and control positions

Use **GAIN, THRSH, VOL / LOW, MID, HIGH** in the pedal's control order. `THRSH` and `THRSH.CV` control
the noise-gate threshold.

| Product       | Parameter arrangement             | Preset section                                     |
| ------------- | --------------------------------- | -------------------------------------------------- |
| euT3K Mono    | GAIN/THRSH/VOL above LOW/MID/HIGH | SEL beside PRESET. SEL.CV stays in the lower bank. |
| euT3Ks Stereo | GAIN/THRSH/VOL above LOW/MID/HIGH | PRESET, SEL.CV and SEL share the top row.          |

Both parameter-CV banks read `GAIN.CV`, `THRSH.CV`, `VOL.CV`, then `LOW.CV`, `MID.CV`, `HIGH.CV`.
At the same print height, the shorter `THRSH.CV` legend increases the nearest ink-to-ink
gap in its row from 0.63 to 1.26 mm on Mono and from 2.17 to 2.90 mm on Stereo.
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) covers the actual-size print check.
The current bypass study labels the Mono switch-and-gate pair `BYP` and the Stereo pairs
`BYP.L` and `BYP.R`. Octagonal outlines identify the gate jacks. Audio inputs use
outlined squares and audio outputs use filled squares. This also identifies the
jacks when rack hardware partly covers the outer audio legends, an accepted fit
trade-off for the current layout. [Rack hardware and print proof](panel-print-requirements.md#rack-screw-head-clearance)
Mono reads `IN`, `SEL.CV`, `OUT` across its bottom row.
Stereo reads `IN.L`, `IN.R`, `OUT.L`, `OUT.R`. `IN.L` feeds both processing channels
when `IN.R` is unpatched.

The compact reference centers are measured from each panel's upper-left corner.

| Element               | 6 HP mono                   | 8 HP stereo                 |
| --------------------- | --------------------------- | --------------------------- |
| PRESET display        | (10.5, 12.15) mm            | (10.5, 12.15) mm            |
| USB-C (PROG)          | (25.55, 20.25) mm, vertical | (35.50, 20.25) mm, vertical |
| SEL encoder           | (12.55, 27.40) mm           | (22.50, 27.40) mm           |
| SEL.CV                | (15.09, 115.60) mm          | (9.70, 26.90) mm            |
| Parameter row centers | y=40.76 / 55.58 / 70.40 mm  | y=43.0 / 62.6 mm            |

Mono uses a 14.82 mm parameter-pot pitch to fit the labels below the 12 mm washers.
The Mono BYP and FX legends share a y=89.45 mm baseline.

Both compact reference layouts use the following row heights.

| Row, top to bottom | Center y  | Arrangement                                                                       |
| ------------------ | --------- | --------------------------------------------------------------------------------- |
| Bypass             | 82.85 mm  | Maintained toggles and gate inputs. Mono FX sits to the right of its bypass pair. |
| GAIN/THRSH/VOL CV  | 94.10 mm  | Three matching parameter CV jacks.                                                |
| LOW/MID/HIGH CV    | 104.85 mm | Three matching EQ CV jacks.                                                       |
| Audio              | 115.60 mm | Mono IN, SEL.CV, OUT. Stereo IN.L, IN.R, OUT.L, OUT.R.                            |

Mono FX is at (24.68, 82.85) mm, with its legend below the lens. Stereo FX.L and FX.R are at
(10.15, 73.75) and (30.15, 73.75) mm. Each lens is centered over its bypass switch and gate jack
pair, with its label beneath the lens. Both panels place the bottom-row labels on a
y=122.02 mm baseline. OUT.R sits 0.15 mm inboard for the print margin. The order puts the less-used
bypass gates nearest the knobs and audio cables at the bottom, with intended finger relief to
verify in #20. The minimum jack-row pitch is 10.75 mm. These are packaging-study coordinates,
not a qualified Seed3 alignment or manufacturing release.

Panel names preserve the inherited firmware identities and ADC scan order:

| Panel label | Inherited internal name | Preserved ADC index |
| ----------- | ----------------------- | ------------------- |
| GAIN        | INPUT_GAIN              | 0                   |
| THRSH       | NOISE_GATE_THRESHOLD    | 5                   |
| VOL         | OUTPUT_VOLUME           | 1                   |
| LOW         | BASS                    | 2                   |
| MID         | MID                     | 3                   |
| HIGH        | TREBLE                  | 4                   |

The [interface map](interfaces.md#panel-names-and-parameter-order) gives the corresponding pins and
nets. Stable legacy sketch IDs such as `pot_drive` are source identifiers, not proposed face labels.

## Lower PROG fit trial

[Editable compact sketch](../../hardware/panel/concept/current-layouts.svg)

PROG sits below the upper rail so a stock extender can screw directly
to the faceplate. The display's **16 × 8.5 mm** window is centered at
**(10.50, 12.15) mm** on both panels.

The candidate **17 mm vertical screw pitch** puts the upper screw center at
y=11.75 mm, below the illustrative 6 mm rail band. The 26.4 mm flange envelope from the
combined stack screen has 1.05 mm nominal rail clearance at the lower center.
The 5.6 mm diameter circles illustrate screw heads. The preview grows the
PROG opening to 4.00 × 9.55 mm. Production cutout and fastener dimensions
depend on the selected extender.

The revised 3D screen leaves about **0.58 mm** from display solder to J1 and
**0.47 mm** from the Mono PROG mold proxy to J1 after the screening allowances.
The J1 body still needs a processor-edge tolerance check. The SparkFun screen
exceeds the 39.8 mm depth target. A lower Seed3 seating trial with USBFever
UF006446 puts the estimated Seed-side plug heel at 38.29–38.69 mm, while the
estimated faceplate bend still spans 38.4–40.4 mm. Acquire a sample and check
fastener fit, bend radius, the full 300 mm cable path, and assembly order
under #20 and #21. Measure the assembled fit and USB behavior in #107.
[Combined rear fit](figures/upper-stack-fit.png) ·
[Earlier Seed-side withdrawal study](figures/uf006446-seed-clearance.png) ·
[PROG candidate and bench checks](usb-c-adapter.md)

## Pedal artwork reference

The active panels use light lettering on a black field, following the
[original pedal presentation](https://www.tone3000.com/blog/tone3000-daisy-diy-pedal-kit).
T3K uses the pedal's solid letter faces at 16.5 mm wide. ST3K adds an S that joins
the T at its upper terminal, for an overall width of 20.45 mm. Small flats finish the
K tips, a compact angled gap separates the 3 and K, and the lower opening of the 3 stays
enclosed. The six original knob labels use **Arial Narrow regular**, as
confirmed by the embedded font objects in [face-artwork.pdf](../../hardware/enclosure/face-artwork.pdf).
Other panel legends use that same face. Both sketches show a two-digit seven-segment
readout in a 16 × 8.5 mm window with 42 as the example preset.
[Display mounting and viewing-angle study](front-panel-z-stackup.md#preset-display-on-the-io-pcb).

[Native artwork assets and provenance](../../hardware/panel/concept/artwork/README.md) include
literal-label outlines, the original wordmark, the outlined study, and both solid wordmarks.
Generated panels embed the vector paths and open without the font installed. Component colors
illustrate placement and appearance. The inventory and behavior contract define the actual controls.

## SEL encoder and inventory

[ADR 0008](decisions/0008-61-preset-push-encoder.md) requires a preset push encoder and a separate
preset CV jack, labeled SEL and SEL.CV respectively. Both encoder sketches use an
illustrative **13 × 14 mm rear body, 12 mm mounting envelope and 8.5 mm face**.
The current fit candidate is the longer-bushing Same Sky
`ACZ11BR2E-20FD1-20CZ-0546`. The [10 mm fit coupon](../../hardware/eurorack/fit-coupon/README.md)
uses that candidate at earlier control centers to check seating and travel.
The [earlier Stereo stack-up check](stereo-preset-stackup.md) used the short-bushing
variant at an older position. The knob shows a curved arrow. A solid white 0.85 mm-wide semicircle
with level, flat ends surrounds the upper half of the washer, echoing the
[pedal rotary-switch artwork](../../hardware/renders/pedal-top.jpg). #20 qualifies the parts
and assembled fit.

The stereo inventory is **26 logical assemblies**: six parameter pots, one push encoder (including
its push), thirteen signal jacks (seven CV, four audio, two bypass gate), two maintained bypass
toggles, two FX LEDs, one preset display and front USB-C. Mono has **21 assemblies**: the same six
pots/encoder/seven CV jacks, one audio input/output, one bypass toggle/gate/FX LED, display and USB.
FX is lit while processing and off during dry/bypass. `VOL` affects processed audio. Dry
bypass, fallback and temporary handoff ignore it.

PRESET supports 61 stable slots, displayed 1–61, with CV centers `(display_index - 1) / 12 V`
over 0–5 V. Unpatched turns browse; an ordinary push loads. Startup restores the last successful
manual selection. While CV owns selection, encoder turns/pushes are ignored. CV unplug keeps the
committed active preset and seeds browsing there; with none active, remain dry and wait for a
fresh push from the remembered manual candidate (or 1). Full failure, persistence and request
rules remain in ADR 0008. Persistence storage/hardware is still a [#69](https://github.com/tahoma/t3k-diy-euro/issues/69)
decision before PCB freeze; no storage part is placed here.

Encoder A/B/PUSH remain D3/D4/D5, required PRESET presence D26, PRESET CV A6/D21/index 6 and
front-end ID A7/D22/index 7. No GPIO, net or ADC assignment changes with the visual arrangement.

### Fixed-position encoder study

[Encoder footprint comparison](figures/preset-encoder-fit.png) ·
[Editable drawing](figures/preset-encoder-fit.svg)

This comparison used a 7.0 mm shaft setback from the right edge and provisional 0.30 mm
copper around the vendor's drills and slots. It records the rear projections for vertical
through-hole push encoders with threaded bushings. Recheck neighboring hardware with
the centered selector positions and the selected parts under #20.

| Candidate                                                  | Shaft / thread length                   | Detents / pulses per turn | Nominal placement result                                                                                                                                                                                                                                                                  |
| ---                                                        | ---                                     | ---                       | ---                                                                                                                                                                                                                                                                                       |
| Same Sky `ACZ11BR1E-15FD1-20C` or `ACZ11BR1E-20FD1-20C`    | 15 or 20 mm D-shaft / 5 mm, M7 × 0.75   | 20 / 20                   | Clears both. Rotate the footprint on Mono to put the 7.0 mm switch-pin row toward LOW. About 1.1 mm to the right panel edge, 0.73 mm to Mono LOW and 2.77 mm to Stereo PRESET CV. With the shorter pin row toward the top in Stereo, there is 0.10 mm to the trial J1 area in projection. |
| Same Sky `ACZ11BR1E-15FD1-12C`                             | 15 mm D-shaft / 5 mm, M7 × 0.75         | 12 / 12                   | Same footprint and clearances. Fewer detents per turn for manual preset browsing.                                                                                                                                                                                                         |
| Same Sky `ACZ09BR2E-15FD1-20C` or `ACZ09BR2E-20FD1-30C15P` | 15 or 20 mm D-shaft / 7 mm, M7 × 0.75   | 20 / 20 or 30 / 15        | Clears both. About 0.95 mm to the right panel edge, 1.33 mm to Mono LOW, 2.62 mm to Stereo PRESET CV and 0.70 mm to the trial Stereo J1 projection. Practical small-quantity supply is unverified.                                                                                        |
| Elma `E33-VT610-M01T`                                      | Type 01 flatted shaft / 6 mm, M7 × 0.75 | 32 / 16                   | Physically plausible with terminals facing inward. About 1.25 mm to the right panel edge, 1.88 mm to Mono LOW and 1.02 mm to Stereo PRESET CV. Requires the keyed panel cutout and 1–1.5 mm PCB per the drawing. General small-quantity supply is unverified.                             |

Same Sky specifies up to 350 °C for 3 seconds for hand soldering. The three ACZ11 variants
listed here have US DigiKey quantity-one listings
([15 mm/20 detents](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR1E-15FD1-20C/1923362),
[20 mm/20 detents](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR1E-20FD1-20C/1923363),
[15 mm/12 detents](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR1E-15FD1-12C/1923354),
checked 2026-11-28). Start the mock-up with the 15 mm/20-detent part and check the available
knob engagement. The [ACZ11 datasheet](https://www.sameskydevices.com/product/resource/acz11.pdf)
and [ACZ09 datasheet](https://www.sameskydevices.com/product/resource/acz09.pdf) show nominal
PCB-to-bushing-shoulder distances of 6.5 and 7.4 mm. The [ACZ09 manufacturer change
notice](https://www.sameskydevices.com/product/product-resources/pcn-0740976r-01.pdf) lists both ACZ09 versions.
The [Elma datasheet](https://s3-us-west-2.amazonaws.com/catsy.655/e33_datasheet_e.pdf) specifies
hand soldering below 300 °C for 3 seconds. Apply UX-28 before adopting a candidate with unverified
small-quantity supply.

Two hand-solderable controls near the limit are the Taiwan Alpha `RE111F-41B3-15F-20P`
and CTS `11CEH20F122B`. Their mount tabs span 14 mm nominally and reach the right panel edge.
The [Alpha outline, page 4](https://www.taydaelectronics.com/datasheets/files/A-6328.pdf#page=4)
and [CTS outline and solder conditions](https://www.ctscorp.com/Files/DataSheets/Encoders/encoders-11CE-datasheet.pdf)
show the controlling widths.

The clearances are to the projected panel or adjacent rear-body bounds. #20/#35 still need
the finished I/O outline and routed edge clearance, tolerances, panel/PCB spacing, nut and
washer, knob engagement and travel, and solder-tail space beside the actual J1. #24 must check
one firmware increment per detent with the chosen part and pull-ups.

## Packing findings and remaining validation

The `HP × 5.08 - 0.30 mm` convention gives **40.34 mm** for 8 HP Mono and
**50.50 mm** for 10 HP Stereo, each 128.5 mm high. The compact reference
below used **30.18 mm Mono** and **40.34 mm Stereo**. Verify the production
widths and actual rail clearances under #20.

The current panel generator checks front and mounting envelopes. The
compact diagnostics below describe the earlier routing reference. Check
real plug boots, adjacent modules and fit on both current layouts in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).

| Compact study | Hand/plug-envelope overlaps | Hand/plug envelopes beyond panel | USB cable-to-rear-body projection intersections |
| ------------- | --------------------------- | -------------------------------- | ----------------------------------------------- |
| 6 HP mono     | 20                          | 13                               | 2                                               |
| 8 HP stereo   | 20                          | 8                                | 3                                               |

The cable projections stay within the panel edges and intersect nearby rear envelopes.
Use the assembled 3D stack and a patched 1:1 prototype to check tolerance,
cable bends, hand access, connector alignment, board relief and the Seed/header stack.

The bottom pair of Mono pots clears the
BYP GATE rear projection by 0.775 mm. The smallest gap between the illustrative
rear bodies is 0.25 mm. The [native Mono placement](mono-processor-placement-trial.md#mono-io-fit)
shows a separate **0.25 mm overlap** between neighboring WQP518MA plated slots
at the current row pitch with equal orientations. Check other jack footprints or
spacing before release. The bottom audio rear bodies clear the illustrative lower rail
band by 2.40 mm. The projected hand/plug overlaps include the Mono VOL pot and bypass toggle.
The display rear clears the illustrative upper rail band by 1.15 mm and the left panel edge
by 0.50 mm. Check rail and washer tolerances, the display body and USB extender, and connector
depth in the physical assembly under #20.

The detailed [mono preview](../../hardware/panel/concept/mono/6hp-mono.png) and
[stereo preview](../../hardware/panel/concept/8hp-compact.png) include diagnostic sidebars.

## SD, service access and internal expansion

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1. Both active sketches omit its
socket, panel opening and card keepout; no SD pins, inter-board routes or power allowance remain.
Earlier optional-SD overlays are in Git history.

[ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) requires routine updates via
front USB while the application and Daisy bootloader respond. Forced recovery may require module
removal to reach BOOT/RESET. The obsolete REC placeholder has now been removed from source,
previews and diagnostics. PRESET push is for selection; no REC/update gesture or extra service
switch is adopted. Any later optional service control needs a separate part/access review.

[ADR 0004](decisions/0004-midi-expansion-reservation.md) routes future MIDI RX and plug detect
through dedicated contacts on the existing J1. [#55](https://github.com/tahoma/t3k-diy-euro/issues/55)
owns the carrier provision. V1 leaves the front jack and isolated receiver for a later panel.

Keep the analog-ID contact/return, J1.28/D2 and J1.30/D25 generic GPIO,
and all nine CV/bypass presence contacts/routes. PRESET detection is required. The other eight
flags are future reservations. The complete connector, returns and stack envelope remain #34/#20 work.

## Edit and regenerate

[layout.json](../../hardware/panel/concept/layout.json) owns shared envelopes, labels and stereo
placements. [mono-layout.json](../../hardware/panel/concept/mono-layout.json) inherits them and owns
mono placements/overrides. [generate.py](../../hardware/panel/concept/generate.py) produces SVGs,
diagnostics and the same-scale compact overview from that geometry. The
[wider placement source](../../hardware/panel/concept/wide-placement/layout-centers.json)
records the 8 HP and 10 HP control centers. Regenerate the corresponding
views after updating the owning source.

```sh
python3 hardware/panel/concept/generate.py
python3 hardware/panel/concept/generate.py \
  --model hardware/panel/concept/mono-layout.json \
  --output-dir hardware/panel/concept/mono
sh hardware/panel/concept/render.sh
```

The [source guide](../../hardware/panel/concept/README.md) describes layers and assumptions. The
[stereo diagnostics](../../hardware/panel/concept/diagnostics.json) and
[mono diagnostics](../../hardware/panel/concept/mono/diagnostics.json) record hashes, inventories,
front/mount/rear/access/cable intersections and illustrative rail-band intrusions separately.
Touching edges are zero overlap, not validated clearance. Print SVGs at 100% without page fitting
for a scale review; PNGs are enlarged previews.

## Envelope assumptions and source references

[Doepfer's mechanical reference](https://doepfer.de/a100_man/a100m_e.htm) specifies a 128.5 mm
front-panel height and 5.08 mm per HP, with finished widths slightly below the nominal pitch.
The sketches state their illustrative width clearance; actual manufacturing dimensions remain #20.

Small part examples inform the study, without selecting a BOM:

- [Thonk Micro T18 knob](https://www.thonk.co.uk/shop/micro-knobs/): 7.7 mm face diameter.
- [Paired Alpha pot drawing](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf):
  the complete mounting/rear envelope is larger than the knob, including the 12 mm washer and support tabs.
- [Thonkiconn jack drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg):
  9 by 10.5 mm rear projection, offset relative to the jack axis.
- [Small Kingbright display example](https://www.kingbrightusa.com/images/catalog/SPEC/ACDC02-41SYKWA-F01.pdf):
  a compact two-digit package illustrates scale for display 1–61; the actual display part and status
  presentation remain open. This reference is not a selected BOM part.

Front knobs/nuts, rear bodies, actuator sweep, cable boots, fingers, mounting rails and USB extender
hardware require separate envelope checks. A later SD variant would need a new socket/card-access
study; no such envelope is reserved in the current v1 sketches.
Any diagnostic overlap is a specific issue for #20 to resolve; a clear 2D drawing is not a 3D fit test.

The [Seed3 technical drawing, page 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
gives an **18 by 51 mm** board. With its long axis vertical behind the
panel, the bare Seed3 leaves 22.34 mm of gross width on the 8 HP Mono
panel and 32.50 mm on the 10 HP Stereo panel. Check its actual seat,
carrier margins, board separations, USB plug and bend in the complete
stack under #20.

## Evolving the sketch

When a decision changes a component, display, service access or physical control, update the source
geometry and assumptions or record the follow-up in #20. Keep all required assemblies in width
comparisons. Final CAD and the 1:1 ergonomic prototype in #20 consume this sketch; no cutout or
drill coordinate here is a fabrication release.
