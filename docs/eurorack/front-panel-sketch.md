# Working front-panel sketches

Use these panel centers with the [native boards](product-placement.md) for
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20). **The display and PROG cutouts
are provisional.** The [sourcing audit](retail-sourcing-audit.md#design-and-supply-findings)
identifies the component and fit decisions that still prevent fabrication.
See the [Mono and Stereo fit review](panel-fit-review.md) for the pot slot
conflicts, rack entry limits and checks on the exported faceplates.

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

The fit model uses a threaded E-Switch 200M toggle with 0.80 mm of spacing and a raised
SunLED 2 mm through-hole indicator on both faces. Check the washer stack and pin reach.
Throw the toggle up to engage processing and down for bypass. The LED nose sits just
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
Check the selected display against the 22-contact upper mate on both boards.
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

Keep the cable clear of the knob and jack areas. Size the local edge
reliefs only after a stock assembly passes the depth and assembly checks
on both stacks. The assumed plug reaches 42.13 mm against the 39.8 mm
rigid depth target. Use the [under-Seed placement and seating study](usb-c-adapter.md#shared-mechanical-placement-and-seating)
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

Panel names preserve the inherited firmware identities and ADC scan order.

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
the label outlines, the original pedal lettering and both product wordmarks.
Generated panels embed the vector paths and open without the font installed. Component colors
illustrate placement and appearance. The inventory and behavior contract define the actual controls.

## SEL encoder and inventory

[ADR 0008](decisions/0008-61-preset-push-encoder.md) requires a preset push encoder and a separate
preset CV jack, labeled SEL and SEL.CV respectively. Both encoder sketches use an
illustrative **13 × 14 mm rear body, 12 mm mounting envelope and 8.5 mm face**.
The current fit candidate is the longer-bushing Same Sky
[`ACZ11BR2E-20FD1-20CZ-0546`](https://www.sameskydevices.com/product/resource/acz11.pdf)
at SW31 on both boards. Check bushing reach, washer clearance, knob engagement and
push travel with the fitted hardware. Verify one firmware increment per detent
in [#24](https://github.com/tahoma/t3k-diy-euro/issues/24).
The knob shows a curved arrow. A solid white 0.85 mm-wide semicircle
with level, flat ends surrounds the upper half of the washer, echoing the
[pedal rotary-switch artwork](../../hardware/renders/pedal-top.jpg). #20 qualifies the parts
and assembled fit.

Stereo has **26 logical assemblies**, including six parameter pots, one push encoder,
thirteen signal jacks (seven CV, four audio, two bypass gate), two maintained bypass
toggles, two FX LEDs, one preset display and front USB-C. Mono has **21 assemblies**, including the same six
pots, encoder and seven CV jacks, one audio input and output, one toggle, gate jack and FX LED,
display and USB.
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

## Packing findings and remaining validation

The `HP × 5.08 - 0.30 mm` convention gives **40.34 mm** for 8 HP Mono and
**50.50 mm** for 10 HP Stereo, each 128.5 mm high. The current panel generator
checks visible and mounting envelopes. Verify the actual widths and rail
clearances under #20. Check patched access, plug boots, solder tails, tool
access, and the installed cable with actual parts in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).

## SD, service access and internal expansion

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1. Both active sketches omit its
socket, panel opening and card keepout. There are no SD pins, inter-board routes or power allowance.

[ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) requires routine updates via
front USB while the application and Daisy bootloader respond. Forced recovery may require module
removal to reach BOOT/RESET. The SEL push confirms a preset. There is no front REC gesture or switch.

[ADR 0004](decisions/0004-midi-expansion-reservation.md) routes future MIDI RX and plug detect
through physical J3.11 and J3.13. [#55](https://github.com/tahoma/t3k-diy-euro/issues/55)
owns the carrier provision. V1 leaves the front jack and isolated receiver for a later panel.

Keep the analog-ID contact and return, J3.12/D2 and J3.14/D25 generic GPIO,
and all nine CV/bypass presence contacts/routes. PRESET detection is required. The other eight
flags are future reservations. The [pad map](dev-v1-board-interface.md#draft-numbered-pinout)
pairs the logical assignments with the three physical connectors.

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

Use the [component drawings](component-datasheets.md), the
[stack dimensions](front-panel-z-stackup.md) and the
[retail inventory](retail-sourcing-inventory.csv) together when changing parts.
Check the knobs and nuts, rear bodies, actuator sweep, cable boots, fingers,
mounting rails and fasteners with a populated stack.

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
