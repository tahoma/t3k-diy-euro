# Working front-panel sketches

Initial sketch: [#44](https://github.com/tahoma/t3k-diy-euro/issues/44).
Current layout and mechanical integration: [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

## Working bottom-PROG layout

Both panels put horizontal PROG at the bottom, PRESET and SEL together
at the top, and GAIN / THLD / VOL above LOW / MID / HIGH. Mono keeps
SEL.CV between IN and OUT. Stereo puts SEL.CV in the top row and pairs
its audio jacks by channel. From left to right they read
`IN.L`, `OUT.L`, `IN.R`, `OUT.R`.

The six pots share row centers at **Y33.25 and Y49.25 mm**, with a
16.00 mm pitch.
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
| GAIN/THLD/VOL CV     |         63.00 |                  69.50 |
| LOW/MID/HIGH CV      |         77.00 |                  83.25 |
| Audio / Mono SEL.CV  |         91.00 |                  97.55 |
| Bypass               |        105.00 |                 111.20 |

Use **14.00 mm row pitch** and orient every Qingpu jack at **180° in
KiCad, sleeve toward the top**. This includes gate and SEL.CV jacks.
The modeled coincident-column gaps are **1.37 mm** at the closest
housing/terminal, **1.10 mm** between copper lands and **0.05 mm**
between the existing nominal rectangular courtyards. The Mono toggle
and gate sit between jack columns at X13.96 and X26.63 mm.
The bypass row sits between audio and PROG on each face.
Each direct-mount LED sits 0.60 mm toward its toggle from the nominal indicator
center, to X19.82 mm on Mono and X12.65/X36.65 mm on Stereo. The group
legends are BYP, BYP.L and BYP.R. The LEDs light while processing.

A threaded E-Switch 200M toggle with a stock 0.80 mm shim and a raised
SunLED 2 mm through-hole indicator fit the modeled bypass row on both
faces. Keep up/down toggle travel in the sketch. The LED nose sits just
behind the face in a plain round drill.
See the [compact bypass stack check](front-panel-z-stackup.md#compact-bypass-fit-on-both-bottom-prog-stacks)
for the actual part drawings, pin reach and optical checks.

![Wide Mono and Stereo panels with horizontal PROG at the bottom](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.png)

| Center from top-left | 8 HP euT3K Mono    | 10 HP euT3Ks Stereo |
| -------------------- | ------------------ | ------------------- |
| PRESET display       | (11.35, 13.05) mm  | (11.70, 13.05) mm   |
| SEL                  | (30.00, 14.45) mm  | (40.30, 14.45) mm   |
| SEL.CV               | (20.42, 91.00) mm  | (26.85, 14.45) mm   |
| Horizontal PROG      | (20.17, 118.00) mm | (25.25, 118.00) mm  |

The panel generator checks the visible hardware and mounting envelopes,
including the PROG screws at 16 mm pitch and the available rack-slot travel.
Both PRESET displays move up 1.20 mm for the 22-contact upper mate.
The PROG center, screw pattern and rear envelope are provisional until the
stock extender and rack clearance are checked. See the
[shared placement and seating study](usb-c-adapter.md#shared-mechanical-placement-and-seating)
for the connector, standoff and Seed3 coordinates. The [native placement review](board-mockups.md#native-product-placement) links those datums to the compact bypass parts and the rest of the front hardware in KiCad.
[Editable artwork](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.svg) ·
[Study centers](../../hardware/panel/concept/wide-placement/bottom-prog.json) ·
[Native FR-4 plates and covered-copper artwork](../../hardware/eurorack/front-panels/README.md)

## Wide reference artwork and rack slots

The bottom-PROG layout inherits the wordmarks and rack slots from the
shared panel-artwork datums.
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

## PROG packaging

Keep the local edge reliefs and protect space around knobs and patched
jacks. Use the [under-Seed placement and seating study](usb-c-adapter.md#shared-mechanical-placement-and-seating)
and [bench assembly order](usb-c-adapter.md#bench-assembly-order)
for the working layout.

## Panel labels and control positions

Use **GAIN, THLD, VOL / LOW, MID, HIGH** in the pedal's control order. `THLD` and `THLD.CV` control
the noise-gate threshold.

| Product       | Parameter arrangement             | Preset section                                     |
| ------------- | --------------------------------- | -------------------------------------------------- |
| euT3K Mono    | GAIN/THLD/VOL above LOW/MID/HIGH  | SEL beside PRESET. SEL.CV stays in the lower bank. |
| euT3Ks Stereo | GAIN/THLD/VOL above LOW/MID/HIGH  | PRESET, SEL.CV and SEL share the top row.          |

Both parameter-CV banks read `GAIN.CV`, `THLD.CV`, `VOL.CV`, then `LOW.CV`, `MID.CV`, `HIGH.CV`.
The `THLD.CV` legend uses the shared parameter-row print height. The artwork
check measures spacing using the finished glyph outlines.

Panel names preserve the inherited firmware identities and ADC scan order:

| Panel label | Inherited internal name | Preserved ADC index |
| ----------- | ----------------------- | ------------------- |
| GAIN        | INPUT_GAIN              | 0                   |
| THLD        | NOISE_GATE_THRESHOLD    | 5                   |
| VOL         | OUTPUT_VOLUME           | 1                   |
| LOW         | BASS                    | 2                   |
| MID         | MID                     | 3                   |
| HIGH        | TREBLE                  | 4                   |

The [interface map](interfaces.md#panel-names-and-parameter-order) gives the corresponding pins and
nets. Stable legacy sketch IDs such as `pot_drive` are source identifiers, not proposed face labels.

## Pedal artwork reference

The active panels use light lettering on a black field, following the
[original pedal presentation](https://www.tone3000.com/blog/tone3000-daisy-diy-pedal-kit).
Both products use the pedal's solid letter faces. Small flats finish the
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
**50.50 mm** for 10 HP Stereo, each 128.5 mm high. The current panel generator
checks visible and mounting envelopes. Verify the actual widths and rail
clearances under #20. Check patched access, plug boots, solder tails, tool
access, and the installed cable with actual parts in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).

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

The [bottom-PROG datums](../../hardware/panel/concept/wide-placement/bottom-prog.json)
set the working row spacing and PROG position. The [panel artwork source](../../hardware/panel/concept/README.md)
describes the shared dimensions, front artwork, and regeneration commands.
Use the [native FR-4 projects](../../hardware/eurorack/front-panels/README.md)
for fabrication geometry and the [KiCad board gallery](board-mockups.md#native-product-placement)
for component and stack placement.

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
