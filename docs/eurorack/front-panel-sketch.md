# Working compact front-panel sketch

Initial sketch: [#44](https://github.com/tahoma/t3k-diy-euro/issues/44).
Current layout and mechanical integration: [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

The active variants are **T3K (6 HP Mono)** and **ST3K (8 HP Stereo)**, shown below at the same
physical scale. These are evolving spatial references. Actual parts, the common processing-board
envelope, board stack and patched ergonomics remain subject to #20 validation; the drawings are
not fabrication-ready layouts.

The [faceplate-to-I/O Z check](front-panel-z-stackup.md) tracks the shared mechanical datum,
seating heights and hardware clearance for all front components.

![Current T3K Mono and ST3K Stereo front panels](../../hardware/panel/concept/current-layouts.png)

The solid **T3K** and **ST3K** wordmarks sit at the upper right of their panels.
The preset display sits at the upper left at (10.5, 12.65) mm on both variants, with PRESET above it.
The encoder and front USB now sit above the six parameter pots, grouped with the display. The
stereo PRESET CV joins this upper section; mono PRESET CV remains in the lower jack bank.

Use the [front-panel printing requirements](panel-print-requirements.md) to check finished
ink geometry before exporting the artwork for fabrication.

## Panel labels and control positions

Use **IN, GATE, OUT / LOW, MID, HIGH** in the pedal's control order. `GATE` and `GATE.CV` control
the noise-gate threshold.

| Active variant | Parameter arrangement                                   | Preset section                                                                  |
| ---            | ---                                                     | ---                                                                             |
| 6 HP mono      | IN/GATE/OUT down the left, LOW/MID/HIGH down the right. | Display, encoder, and USB above the pots. PRESET.CV centered in the lower bank. |
| 8 HP stereo    | IN/GATE/OUT above LOW/MID/HIGH.                         | Display, encoder, USB, and centered PRESET.CV above the pots.                   |

Both parameter-CV banks read `IN.CV`, `GATE.CV`, `OUT.CV`, then `LOW.CV`, `MID.CV`, `HIGH.CV`.
The current bypass study labels the Mono switch-and-gate pair `BYP` and the Stereo pairs
`BYP.L` and `BYP.R`. Octagonal outlines identify the gate jacks. Square outlines mark the audio jacks, whose
labels begin with `A` for audio. Mono reads `AIN`, `PRESET.CV`, `AOUT` across its bottom row.
Stereo reads `AIN.L`, `AIN.R`, `AOUT.L`, `AOUT.R`. `AIN.L` feeds both processing channels
when `AIN.R` is unpatched.

The current provisional centers, measured from each panel's upper-left corner, are:

| Element               | 6 HP mono                  | 8 HP stereo             |
| ---                   | ---                        | ---                     |
| USB-C                 | (7, 25.9) mm, unrotated    | (7, 25.9) mm, unrotated |
| PRESET encoder        | (23.18, 25.9) mm           | (33.34, 25) mm          |
| PRESET CV             | (15.09, 117.1) mm          | (20.17, 25.9) mm        |
| Parameter row centers | y=40.56 / 55.23 / 69.90 mm | y=43.0 / 62.6 mm        |

Stereo retains 19.6 mm vertical parameter-row spacing, with the block moved down 2.8 mm to
separate it from the preset region. Its USB-to-first-pot rear gap is now 3.425 mm under the
assumed envelopes. Mono uses 14.67 mm parameter-pot pitch to fit the labels above the
12 mm washers. The Mono BYP and FX legends share a baseline at y=78.30 mm.

Both lower sections use the same row heights:

| Row, top to bottom | Center y  | Arrangement                                                                       |
| ---                | ---       | ---                                                                               |
| Bypass             | 83.0 mm   | Maintained toggles and gate inputs. Mono FX sits to the right of its bypass pair. |
| IN / GATE / OUT CV | 94.6 mm   | Three matching parameter CV jacks.                                                |
| LOW/MID/HIGH CV    | 105.85 mm | Three matching EQ CV jacks.                                                       |
| Audio              | 117.1 mm  | Mono AIN, PRESET.CV, AOUT. Stereo AIN.L, AIN.R, AOUT.L, AOUT.R.                   |

Mono FX is at (24.68, 83) mm, with its legend above the lens. This uses the open position in
the bypass row and gives the mono front PCB more room between the LED and the parameter pots.
Stereo FX.L and FX.R are at (10.15, 73.75) and (30.15, 73.75) mm. Each lens is centered
over its bypass switch and gate jack pair, with its label centered above it. The four Stereo
audio legends share a baseline. AOUT.R sits 0.15 mm inboard for the print margin. The order puts the less-used
bypass gates nearest the knobs and audio cables at the bottom, with intended finger relief to
verify in #20. The minimum jack-row pitch is 11.25 mm. These are packaging-study coordinates,
not a qualified Seed3 alignment or manufacturing release.

Panel names preserve the inherited firmware identities and ADC scan order:

| Panel label | Inherited internal name | Preserved ADC index |
| ---         | ---                     | ---                 |
| INPUT       | INPUT_GAIN              | 0                   |
| GATE        | NOISE_GATE_THRESHOLD    | 5                   |
| OUTPUT      | OUTPUT_VOLUME           | 1                   |
| LOW         | BASS                    | 2                   |
| MID         | MID                     | 3                   |
| HIGH        | TREBLE                  | 4                   |

The [interface map](interfaces.md#panel-names-and-parameter-order) gives the corresponding pins and
nets. Stable legacy sketch IDs such as `pot_drive` are source identifiers, not proposed face labels.

## Pedal artwork reference

The active panels use light lettering on a black field, following the
[original pedal presentation](https://www.tone3000.com/blog/tone3000-daisy-diy-pedal-kit).
T3K uses the pedal's solid letter faces at 16.5 mm wide. ST3K adds an S that joins
the T at its upper terminal, for an overall width of 20.45 mm. Small flats finish the
K tips, a compact angled gap separates the 3 and K, and the lower opening of the 3 stays
enclosed. The six original knob labels use **Arial Narrow regular**, as
confirmed by the embedded font objects in [face-artwork.pdf](../../hardware/enclosure/face-artwork.pdf).
Other panel legends use that same face; the LCD placeholder remains a separate display graphic.

[Native artwork assets and provenance](../../hardware/panel/concept/artwork/README.md) include
literal-label outlines, the original wordmark, the outlined study, and both solid wordmarks.
Generated panels embed the vector paths and open without the font installed. Component colors
illustrate placement and appearance. The inventory and behavior contract define the actual controls.

## PRESET encoder and inventory

[ADR 0008](decisions/0008-61-preset-push-encoder.md) requires a PRESET push encoder plus a separate
PRESET CV jack. Both active sketches now draw an encoder, with an explicitly illustrative **13 ×
14 mm rear body, 12 mm mounting envelope and 8.5 mm face**. The Same Sky
`ACZ11BR1E-15FD1-20C` is the provisional encoder for the two variants. Keep both shaft
centers. The [Stereo stack-up check](stereo-preset-stackup.md) compares J1 and knob travel
using the vendor drawings. Unlike the six parameter pots, PRESET has no position pointer.
#20 qualifies the chosen parts and the assembled fit, and the sketch still shows its trial envelope.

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

### Fixed-position encoder study

[Encoder footprint comparison](figures/preset-encoder-fit.png) ·
[Editable drawing](figures/preset-encoder-fit.svg)

Both PRESET shaft centers sit 7.0 mm from the modeled right edge. Compare vertical/rear
through-hole push encoders with a threaded panel bushing. The dimensions below use the
vendor's terminal and mounting-slot layouts, a provisional 0.30 mm copper ring around drill
or slot edges and the current rear-body projections. No shaft coordinates were moved.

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

The width convention is `HP × 5.08 - 0.30 mm`, giving illustrative widths **30.18 mm mono** and
**40.34 mm stereo**, each 128.5 mm high. These are study dimensions, not accepted fabrication widths.

| Study                                                        | Front overlaps | Faces + mounting overlaps | Rear-body overlaps | Status                                                               |
| ---                                                          | ---            | ---                       | ---                | ---                                                                  |
| [6 HP mono](../../hardware/panel/concept/mono/6hp-mono.svg)  | 0              | 0                         | 0                  | Active; six pots and one illustrative encoder.                       |
| [8 HP stereo](../../hardware/panel/concept/8hp-compact.svg)  | 0              | 0                         | 0                  | Active; six pots and one illustrative encoder.                       |
| [4 HP mono](../../hardware/panel/concept/mono/4hp-mono.svg)  | 0              | 6                         | 21                 | Historical pressure study retaining the PRESET pot.                  |
| [4 HP stereo](../../hardware/panel/concept/4hp-overflow.svg) | 10             | 13                        | 23                 | Historical pressure study retaining the PRESET pot; bodies overflow. |
| [6 HP stereo](../../hardware/panel/concept/6hp-packing.svg)  | 0              | 0                         | 8                  | Historical pressure study retaining the PRESET pot.                  |

The active layouts have zero modeled front, mounting and rear overflows or rail-band intrusions
under these assumptions. The display and USB rear envelopes are 0.25 mm apart on both variants.
Hand/plug and USB cable projections still flag crowding.

| Active study | Hand/plug-envelope overlaps | Hand/plug envelopes beyond panel | USB cable-to-rear-body projection intersections |
| ---          | ---                         | ---                              | ---                                             |
| 6 HP mono    | 19                          | 13                               | 1                                               |
| 8 HP stereo  | 17                          | 8                                | 2                                               |

Access and cable projections are warnings to investigate in 3D and with a patched 1:1 prototype,
not proof that all bodies occupy the same depth. Clear 2D bodies do not validate assembly tolerance,
cable bends, hand access or the Seed3/carrier stack. Each assumed USB cable projection still
extends 1 mm beyond the left edge. It crosses INPUT's rear body in mono, and INPUT/GATE
rear bodies in stereo. The top USB/encoder grouping is intended to simplify a shared processing
board and sandwich, but #20 still needs actual connector alignment, a board opening/notch if
required, cable routing, mating access and the full Seed/header stack.

The modeled Mono USB-to-first-pot rear gap is 0.985 mm. The bottom pair of pots has
1.425 mm of projected rear clearance from BYP GATE.
The upper bypass-toggle-to-CV gap is 0.6 mm; the bottom audio rear bodies clear the illustrative
lower rail band by only 0.9 mm. The rearrangement improves intended access around the knobs but
keeps a dense patch field, as the hand/plug warnings above show.
The display rear clears the illustrative upper rail band by 1.65 mm and the left panel edge
by 0.50 mm. Check rail and washer tolerances, the display body and USB extender, and connector
depth in the physical assembly under #20.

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
