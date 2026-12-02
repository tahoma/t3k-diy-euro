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

The [lower PROG fit trial](#lower-prog-fit-trial) shows a screw-mounted alternative
on both full-height panels.

The solid **T3K** and **ST3K** wordmarks sit at the upper right of their panels.
The `PRESET` display and vertical USB-C port sit side by side. The port is labeled `PROG`
and sits near the right edge.
The next row centers SEL on Mono and the SEL.CV / SEL pair on Stereo.
Mono SEL.CV stays in the lower jack bank. Component legends sit below their
hardware. The `PRESET` and `PROG` legends share a y=19.15 mm baseline, and the upper
selector legends share a y=35.32 mm baseline.

Use the [front-panel printing requirements](panel-print-requirements.md) to check finished
ink geometry before exporting the artwork for fabrication.

## Panel labels and control positions

Use **GAIN, THRSH, VOL / LOW, MID, HIGH** in the pedal's control order. `THRSH` and `THRSH.CV` control
the noise-gate threshold.

| Active variant | Parameter arrangement                                       | Preset section                                                                     |
| ---            | ---                                                         | ---                                                                                |
| 6 HP mono      | GAIN/THRSH/VOL down the left, LOW/MID/HIGH down the right.  | PRESET display and PROG above centered SEL. SEL.CV stays in the lower bank.        |
| 8 HP stereo    | GAIN/THRSH/VOL above LOW/MID/HIGH.                          | PRESET display and PROG above the centered SEL.CV / SEL pair.                      |

Both parameter-CV banks read `GAIN.CV`, `THRSH.CV`, `VOL.CV`, then `LOW.CV`, `MID.CV`, `HIGH.CV`.
At the same print height, the shorter `THRSH.CV` legend increases the nearest ink-to-ink
gap in its row from 0.63 to 1.26 mm on Mono and from 2.17 to 2.90 mm on Stereo.
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) covers the actual-size print check.
The current bypass study labels the Mono switch-and-gate pair `BYP` and the Stereo pairs
`BYP.L` and `BYP.R`. Octagonal outlines identify the gate jacks. Square outlines identify audio jacks.
Mono reads `IN`, `SEL.CV`, `OUT` across its bottom row.
Stereo reads `IN.L`, `IN.R`, `OUT.L`, `OUT.R`. `IN.L` feeds both processing channels
when `IN.R` is unpatched.

The current provisional centers, measured from each panel's upper-left corner, are:

| Element               | 6 HP mono                   | 8 HP stereo                 |
| ---                   | ---                         | ---                         |
| PRESET display        | (10.5, 12.15) mm            | (10.5, 12.15) mm            |
| USB-C (PROG)          | (25.34, 12.25) mm, vertical | (35.50, 12.25) mm, vertical |
| SEL encoder           | (15.09, 26.90) mm           | (26.89, 26.90) mm           |
| SEL.CV                | (15.09, 115.60) mm          | (12.90, 26.90) mm           |
| Parameter row centers | y=40.76 / 55.58 / 70.40 mm  | y=43.0 / 62.6 mm            |

Both baseline USB-C openings sit 4.84 mm from the right edge. The concept
diagnostics still use the older 16 mm-wide rotated USB body and 20 mm-wide
display carrier projections. On Mono those proxies overlap by 3.16 × 10.00 mm.
The earlier [compact extender trial](front-panel-z-stackup.md#compact-usb-c-extender-trial)
tested that packaging. The lower PROG trial below screens a stock faceplate mount
with the display on the I/O PCB.

Mono uses a 14.82 mm parameter-pot pitch to fit the labels below the 12 mm washers.
The Mono BYP and FX legends share a y=89.45 mm baseline.

Both lower sections use the same row heights:

| Row, top to bottom | Center y  | Arrangement                                                                       |
| ---                | ---       | ---                                                                               |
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
| ---         | ---                     | ---                 |
| GAIN        | INPUT_GAIN              | 0                   |
| THRSH       | NOISE_GATE_THRESHOLD    | 5                   |
| VOL         | OUTPUT_VOLUME           | 1                   |
| LOW         | BASS                    | 2                   |
| MID         | MID                     | 3                   |
| HIGH        | TREBLE                  | 4                   |

The [interface map](interfaces.md#panel-names-and-parameter-order) gives the corresponding pins and
nets. Stable legacy sketch IDs such as `pot_drive` are source identifiers, not proposed face labels.

## Lower PROG fit trial

![Full-height T3K Mono and ST3K Stereo panels with the lower screw-mounted PROG trial](../../hardware/panel/concept/prog-fit-layouts.png)

[Editable trial SVG](../../hardware/panel/concept/prog-fit-layouts.svg) ·
[Trial geometry](../../hardware/panel/concept/prog-fit.json)

This trial moves PROG below the upper rail so a stock extender can screw
directly to the faceplate. It also shifts the SEL controls as screened in the
combined 3D study. The **16 × 8.5 mm** display window stays centered at
**(10.50, 12.15) mm** on both panels. The six parameter pots and the lower jack
bank keep their baseline positions.

Coordinates are in mm from the upper-left corner.

| Control     | Mono baseline   | Mono trial      | Stereo baseline | Stereo trial   |
| ----------- | --------------- | --------------- | --------------- | -------------- |
| PROG center | (25.34, 12.25)  | (25.55, 20.25)  | (35.50, 12.25)  | (35.50, 20.25) |
| SEL shaft   | (15.09, 26.90)  | (12.55, 27.40)  | (26.89, 26.90)  | (22.50, 27.40) |
| SEL.CV      | (15.09, 115.60) | (15.09, 115.60) | (12.90, 26.90)  | (9.70, 26.90)  |

The candidate **17 mm vertical screw pitch** puts the upper screw center at
y=11.75 mm in the trial, below the illustrative 6 mm rail band. At the baseline
PROG center it would fall at y=3.75 mm. The 26.4 mm flange envelope from the
combined stack screen has 1.05 mm nominal rail clearance at the lower center.
The 5.6 mm diameter circles illustrate screw heads. The preview grows the
PROG opening from 4.00 × 9.00 mm to 4.00 × 9.55 mm. Production cutout and
fastener dimensions depend on the selected extender. The trial puts the
PROG label baseline at y=34.20 mm below the lower screw head.

The revised 3D screen leaves about **0.58 mm** from display solder to J1 and
**0.47 mm** from the Mono PROG mold proxy to J1 after the screening allowances.
The J1 body still needs a processor-edge tolerance check. The SparkFun screen
exceeds the 39.8 mm depth target. A lower Seed3 seating trial with USBFever
UF006446 puts the estimated Seed-side plug heel at 38.29–38.69 mm, while the
estimated faceplate bend still spans 38.4–40.4 mm. Acquire a sample and check
fastener fit, bend radius, the full 300 mm cable path, and plug access through
withdrawal under #20 and #21. Measure the assembled fit and USB behavior in #107.
[Combined rear fit](figures/upper-stack-fit.png) ·
[Seed-side withdrawal section](figures/uf006446-seed-clearance.png) ·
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

The width convention is `HP × 5.08 - 0.30 mm`, giving illustrative widths **30.18 mm mono** and
**40.34 mm stereo**, each 128.5 mm high. These are study dimensions, not accepted fabrication widths.

| Study                                                        | Front overlaps | Faces + mounting overlaps | Rear-body overlaps | Status                                                               |
| ------------------------------------------------------------ | -------------- | ------------------------- | ------------------ | -------------------------------------------------------------------- |
| [6 HP mono](../../hardware/panel/concept/mono/6hp-mono.svg)  | 0              | 0                         | 1                  | Baseline; the older USB and display proxies overlap.                 |
| [8 HP stereo](../../hardware/panel/concept/8hp-compact.svg)  | 0              | 0                         | 0                  | Active; six pots and one illustrative encoder.                       |
| [4 HP mono](../../hardware/panel/concept/mono/4hp-mono.svg)  | 0              | 6                         | 21                 | Historical pressure study retaining the PRESET pot.                  |
| [4 HP stereo](../../hardware/panel/concept/4hp-overflow.svg) | 10             | 13                        | 23                 | Historical pressure study retaining the PRESET pot; bodies overflow. |
| [6 HP stereo](../../hardware/panel/concept/6hp-packing.svg)  | 0              | 0                         | 8                  | Historical pressure study retaining the PRESET pot.                  |

The baseline 2D layouts have no front or mounting overlaps. Their older
USB body proxy extends 3.16 mm past the right edge on both variants, crosses
the Mono display proxy, and clears the Stereo display proxy by 7.00 mm.
Use the lower PROG trial for the new stock faceplate-mount screen.

| Active study | Hand/plug-envelope overlaps | Hand/plug envelopes beyond panel | USB cable-to-rear-body projection intersections |
| ---          | ---                         | ---                              | ---                                             |
| 6 HP mono    | 20                          | 13                               | 2                                               |
| 8 HP stereo  | 19                          | 8                                | 2                                               |

The cable projections stay within the panel edges and cross the display and SEL encoder on
both variants. Use the assembled 3D stack and a patched 1:1 prototype to check tolerance,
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
diagnostics and the same-scale current overview from that geometry. The separate
[PROG trial source](../../hardware/panel/concept/prog-fit.json) overlays the trial
positions for its own overview. Edit the owning source, then regenerate. The
render script writes both the baseline and lower PROG overview PNGs.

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
