# Working compact front-panel sketch

Initial sketch: [#44](https://github.com/tahoma/t3k-diy-euro/issues/44).
Current layout and mechanical integration: [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

The active variants are **6 HP t3k / mono** and **8 HP t3k / stereo**, shown below at the same
physical scale. These are evolving spatial references. Actual parts, the common processing-board
envelope, board stack and patched ergonomics remain subject to #20 validation; the drawings are
not fabrication-ready layouts.

![Current 6 HP mono and 8 HP stereo front panels](../../hardware/panel/concept/current-layouts.png)

The active header uses a larger **T3K** mark at the upper right, with MONO/STEREO beneath it.
The preset display remains at the upper left, centered at (11.5, 11.25) mm, with PRESET above it.
The encoder and front USB now sit above the six parameter pots, grouped with the display. The
stereo PRESET CV joins this upper section; mono PRESET CV remains in the lower jack bank.

## Accepted labels and control positions

Use the pedal's six primary labels and order: **INPUT, GATE, OUTPUT / LOW, MID, HIGH**.
GATE means noise-gate threshold, distinct from BYP gate inputs. Keep the six pots together.

| Active variant | Parameter arrangement | Preset section |
| --- | --- | --- |
| 6 HP mono | Three aligned rows: INPUT/GATE/OUTPUT down the left, LOW/MID/HIGH down the right. | Display/encoder/USB above the pots; PRESET CV centered in the lower bank. |
| 8 HP stereo | First parameter row INPUT/GATE/OUTPUT, then LOW/MID/HIGH. | Display, encoder, USB and centered PRESET CV above the pots. |

Both parameter-CV banks follow INPUT CV / GATE CV / OUTPUT CV, then LOW CV / MID CV / HIGH CV.
The lower section starts with bypass controls and FX status, then the parameter-CV rows.
The bottom mono audio/preset row is **IN, PRESET CV, OUT**
from left to right, so PRESET CV is centered in both variants while remaining low on mono.
Stereo keeps its separate IN L/MONO, IN R, OUT L, OUT R row and L/R FX identity.

The current provisional centers, measured from each panel's upper-left corner, are:

| Element | 6 HP mono | 8 HP stereo |
| --- | --- | --- |
| USB-C | (7, 25.9) mm, unrotated | (7, 25.9) mm, unrotated |
| PRESET encoder | (23.18, 25.9) mm | (33.34, 25) mm |
| PRESET CV | (15.09, 117.1) mm | (20.17, 25.9) mm |
| Parameter row centers | y=40.2 / 53.6 / 67.0 mm | y=43.0 / 62.6 mm |

Stereo retains 19.6 mm vertical parameter-row spacing, with the block moved down 2.8 mm to
separate it from the preset region. Its USB-to-first-pot rear gap is now 3.425 mm under the
assumed envelopes. Mono retains its 13.4 mm parameter-pot pitch.

Both lower sections use the same row heights:

| Row, top to bottom | Center y | Arrangement |
| --- | --- | --- |
| Bypass | 83.0 mm | Maintained toggles and gate inputs. Mono FX sits to the right of BYP GATE. |
| INPUT/GATE/OUTPUT CV | 94.6 mm | Three matching parameter CV jacks. |
| LOW/MID/HIGH CV | 105.85 mm | Three matching EQ CV jacks. |
| Audio | 117.1 mm | Mono IN/PRESET CV/OUT; stereo IN L/MONO/IN R/OUT L/OUT R. |

Mono FX is at (24.68, 83) mm, with its legend above the lens. This uses the open position in
the bypass row and gives the mono front PCB more room between the LED and the parameter pots.
Stereo FX L and FX R are at
(5.15, 74.8) and (25.15, 74.8) mm above their respective bypass toggles, with legends beside
the lenses. The order puts the less-used
bypass gates nearest the knobs and audio cables at the bottom, with intended finger relief to
verify in #20. The minimum jack-row pitch is 11.25 mm. These are packaging-study coordinates,
not a qualified Seed3 alignment or manufacturing release.

Panel names preserve the inherited firmware identities and ADC scan order:

| Panel label | Inherited internal name | Preserved ADC index |
| --- | --- | --- |
| INPUT | INPUT_GAIN | 0 |
| GATE | NOISE_GATE_THRESHOLD | 5 |
| OUTPUT | OUTPUT_VOLUME | 1 |
| LOW | BASS | 2 |
| MID | MID | 3 |
| HIGH | TREBLE | 4 |

The [interface map](interfaces.md#panel-names-and-parameter-order) gives the corresponding pins and
nets. Stable legacy sketch IDs such as `pot_drive` are source identifiers, not proposed face labels.

## Pedal artwork reference

The active panels use light lettering on a black field, following the
[original pedal presentation](https://www.tone3000.com/blog/tone3000-daisy-diy-pedal-kit).
The T3K name is the exact compound vector outline from the upstream print artwork, with its
transparent cutouts preserved. The six original knob labels use **Arial Narrow regular**, as
confirmed by the embedded font objects in [face-artwork.pdf](../../hardware/enclosure/face-artwork.pdf).
Other panel legends use that same face; the LCD placeholder remains a separate display graphic.

[Native artwork assets and provenance](../../hardware/panel/concept/artwork/README.md) include
literal-label outlines and the normalized wordmark. Generated panels embed their paths, so readers
do not need the font installed. Upstream originals remain untouched. Both active panels adopt this
artwork; historical pressure studies retain their earlier presentation. Colors of drawn knobs,
nuts and LEDs are illustrations, not selected components or a new LED-behavior decision.

## PRESET encoder and inventory

[ADR 0008](decisions/0008-61-preset-push-encoder.md) requires a PRESET push encoder plus a separate
PRESET CV jack. Both active sketches now draw an encoder, with an explicitly illustrative **13 ×
14 mm rear body, 12 mm mounting envelope and 8.5 mm face**. No encoder part or datasheet-qualified
fit is selected. Unlike the six absolute parameter pots, the encoder has no position pointer.
#20 must qualify the real body, tabs/pads, bushing, knob, push travel/force, support and depth.

The stereo inventory is **26 logical assemblies**: six parameter pots, one push encoder (including
its push), thirteen signal jacks (seven CV, four audio, two bypass gate), two maintained bypass
toggles, two FX LEDs, one preset display and front USB-C. Mono has **21 assemblies**: the same six
pots/encoder/seven CV jacks, one audio input/output, one bypass toggle/gate/FX LED, display and USB.
The FX legend means lit = processing, off = dry/bypassed. OUTPUT affects processed audio; dry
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

The width convention is `HP × 5.08 - 0.30 mm`, giving illustrative widths **30.18 mm mono** and
**40.34 mm stereo**, each 128.5 mm high. These are study dimensions, not accepted fabrication widths.

| Study | Front overlaps | Faces + mounting overlaps | Rear-body overlaps | Status |
| --- | --- | --- | --- | --- |
| [6 HP mono](../../hardware/panel/concept/mono/6hp-mono.svg) | 0 | 0 | 0 | Active; six pots and one illustrative encoder. |
| [8 HP stereo](../../hardware/panel/concept/8hp-compact.svg) | 0 | 0 | 0 | Active; six pots and one illustrative encoder. |
| [4 HP mono](../../hardware/panel/concept/mono/4hp-mono.svg) | 0 | 6 | 21 | Historical pressure study retaining the PRESET pot. |
| [4 HP stereo](../../hardware/panel/concept/4hp-overflow.svg) | 10 | 13 | 23 | Historical pressure study retaining the PRESET pot; bodies overflow. |
| [6 HP stereo](../../hardware/panel/concept/6hp-packing.svg) | 0 | 0 | 8 | Historical pressure study retaining the PRESET pot. |

The active layouts have no modeled front/mount/rear overflow, rail-band intrusion or rear clearance
of 0.5 mm or less under these assumptions. Hand/plug and USB cable projections still flag crowding:

| Active study | Hand/plug-envelope overlaps | Hand/plug envelopes beyond panel | USB cable-to-rear-body projection intersections |
| --- | --- | --- | --- |
| 6 HP mono | 19 | 13 | 1 |
| 8 HP stereo | 17 | 8 | 2 |

Access and cable projections are warnings to investigate in 3D and with a patched 1:1 prototype,
not proof that all bodies occupy the same depth. Clear 2D bodies do not validate assembly tolerance,
cable bends, hand access or the Seed3/carrier stack. Each assumed USB cable projection still
extends 1 mm beyond the left edge. It crosses INPUT's rear body in mono, and INPUT/GATE
rear bodies in stereo. The top USB/encoder grouping is intended to simplify a shared processing
board and sandwich, but #20 still needs actual connector alignment, a board opening/notch if
required, cable routing, mating access and the full Seed/header stack.

The modeled mono USB-to-first-pot rear gap is 0.625 mm.
The upper bypass-toggle-to-CV gap is 0.6 mm; the bottom audio rear bodies clear the illustrative
lower rail band by only 0.9 mm. The rearrangement improves intended access around the knobs but
keeps a dense patch field, as the hand/plug warnings above show.
The display rear remains 0.25 mm beyond the illustrative upper rail band; actual rail/washer,
mounting and manufacturing tolerances remain unqualified. None of these margins is a selected
part or physical-fit result.

The detailed [mono preview](../../hardware/panel/concept/mono/6hp-mono.png) and
[stereo preview](../../hardware/panel/concept/8hp-compact.png) include diagnostic sidebars. Historical
4 HP and stereo 6 HP studies remain comparisons, not product targets or encoder-fit evidence.

## SD, service access and internal expansion

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1. All five studies omit its
socket, panel opening and card keepout; no SD pins, inter-board routes or power allowance remain.
Earlier optional-SD overlays are in Git history.

[ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) requires routine updates via
front USB while the application and Daisy bootloader respond. Forced recovery may require module
removal to reach BOOT/RESET. The obsolete REC placeholder has now been removed from source,
previews and diagnostics. PRESET push is for selection; no REC/update gesture or extra service
switch is adopted. Any later optional service control needs a separate part/access review.

[ADR 0004](decisions/0004-midi-expansion-reservation.md) reserves a future RX-only internal
connection with a total 10 × 8 mm connector/conditioning zone and provisional 10 mm free outward Z.
[#55](https://github.com/tahoma/t3k-diy-euro/issues/55) owns the carrier provision. It adds no front
MIDI jack; the connector is DNP by default. #20 must place and validate its mated/extraction/wire
volume with the Seed/header, power ribbon, display and USB cable. These front-interface studies
do not place it or establish its 3D fit.

Retain the four internal EXP_GPIO contacts/routes plus nearby DGND, one analog-ID contact/return
and nine presence contacts/routes under ADRs 0007/0008. PRESET detection is required; the other
eight flags are reserved. Numeric contacts and the complete processing/front-PCB connector,
returns and stack envelope remain #34/#20 work.

## Edit and regenerate

[layout.json](../../hardware/panel/concept/layout.json) owns shared envelopes, labels and stereo
placements. [mono-layout.json](../../hardware/panel/concept/mono-layout.json) inherits them and owns
mono placements/overrides. [generate.py](../../hardware/panel/concept/generate.py) produces SVGs,
diagnostics and the same-scale current overview from that geometry. Change the source and
regenerate instead of editing a preview alone:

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
gives an **18 by 51 mm** board. With its long axis vertical behind the panel, its body is narrower
than either a roughly 30 mm 6 HP or 40 mm 8 HP panel: about 12 or 22 mm gross width remains in total.
This is dimensional arithmetic, not a carrier-fit result. The present front-panel model does not
include a placed Seed3, its sockets, carrier margin, board separation or USB plug/bend envelope.
Putting the 51 mm axis across the module would exceed both widths; putting it into rack depth
would require a different board arrangement. #20 must compare orientations and the complete 3D
stack before choosing HP. Seed3 body width alone does not establish a need for 8 HP.

## Evolving the sketch

When a decision changes a component, display, service access or physical control, update the source
geometry and assumptions or record the follow-up in #20. Keep all required assemblies in width
comparisons. Final CAD and the 1:1 ergonomic prototype in #20 consume this sketch; no cutout or
drill coordinate here is a fabrication release.
