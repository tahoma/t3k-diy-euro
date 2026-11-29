# Compact panel concepts

Editable millimetre-scale studies for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
following the initial [#44](https://github.com/tahoma/t3k-diy-euro/issues/44) sketch. Current variants
are **T3K (6 HP Mono)** and **ST3K (8 HP Stereo)**, each with six parameter pots and one PRESET encoder.
These are packing illustrations, not drill templates, selected parts or a manufactured fit claim.

## Current layouts

![Current mono and stereo layouts at the same physical scale](current-layouts.png)

[Same-scale overview SVG](current-layouts.svg) uses the same `panel_svg()` geometry as the individual
studies; it does not maintain another set of component coordinates. Its front artwork omits the
long diagnostic columns, while the full [mono](mono/6hp-mono.svg) and [stereo](8hp-compact.svg)
files retain the assumptions and calculated warnings.

| Variant     | Parameter controls                                                | Preset section                                                   | Panel envelope                  |
| ---         | ---                                                               | ---                                                              | ---                             |
| 6 HP mono   | Contiguous three-row block: IN/GATE/OUT left, LOW/MID/HIGH right. | Display/encoder/USB above; PRESET CV stays lower, in the center. | 30.18 x 128.5 mm, illustrative. |
| 8 HP stereo | IN/GATE/OUT row, then LOW/MID/HIGH.                               | Display/encoder/USB/centered PRESET CV above the pots.           | 40.34 x 128.5 mm, illustrative. |

Both USB centers are **(7, 25.9) mm, unrotated**, measured from the panel's top-left corner. Mono
encoder is (23.18,25.9); stereo is (33.34,25). Mono PRESET CV remains in the lower bank at
(15.09,117.1), with **AIN / PRESET.CV / AOUT** across that row. Stereo PRESET CV is (20.17,25.9).
The shared top interface is a processing-board study; Seed3 alignment, cable routing and the
complete board sandwich remain #20 work.

Mono parameter rows are y=40.56 / 55.23 / 69.90 mm (14.67 mm pitch). Stereo rows are
y=43.0 / 62.6 mm (19.6 mm pitch). The lower rows carry bypass, IN/GATE/OUT CV, LOW/MID/HIGH CV,
and audio at y=83 / 94.6 / 105.85 / 117.1 mm. Mono reads AIN, PRESET.CV, AOUT on the bottom row.
Stereo reads AIN.L, AIN.R, AOUT.L, AOUT.R. Printed squares mark audio jacks and regular
octagons mark bypass gate jacks. The inner sides touch the 7.8 mm trial nuts at their midpoints.

Mono places the BYP legend over the switch-and-gate pair and FX to its right at (24.68, 83) mm.
Stereo places BYP.L and BYP.R above their pairs, with the labeled FX LEDs centered above them
at y=73.75 mm. Check access with patch cables under #20.

The solid T3K and ST3K marks sit at the upper right of their panels. Both display centers
sit at (10.5, 12.65) mm with PRESET above the screen. The display's rear envelope clears the
illustrative upper rail band by 1.65 mm. Verify the mounting tolerance in #20. Legacy component IDs
such as `pot_drive` preserve the inherited ADC and net names.

Mono has **21 required assemblies**: six pots, one encoder, ten signal jacks, one bypass toggle,
one FX LED, one display and front USB. Stereo has **26**: six pots, one encoder, thirteen signal
jacks, two bypass toggles, two FX LEDs, one display and front USB.

## Pedal artwork

[FR-4 and aluminum printing requirements](../../../docs/eurorack/panel-print-requirements.md)
define the common target for cap height, ink width and spacing.

Active layouts set `artwork_style: "pedal"`: black panel, light regular Arial Narrow label outlines
and solid wordmarks derived from the original pedal artwork. The model sets
`wordmark_width_mm` to 16.5 mm for T3K and 20.45 mm for ST3K.
[Artwork sources and regeneration](artwork/README.md) record
the upstream PDF/AI and font evidence. Generated SVGs embed paths, with literal labels retained in
`aria-label`/`title`, avoiding runtime font substitution. Normal panel regeneration still uses only
the Python standard library; changing the outlined legend assets uses the separate artwork helper.
Historical layouts retain their earlier metal/text style. Physical hardware colors remain illustrations.

Stereo parameter pots move down 2.8 mm as a block, preserving 19.6 mm row pitch. The assumed USB
rear-to-INPUT rear gap grows from 0.625 to 3.425 mm. The current FX LED row has at least
3.975 mm of rear clearance to the EQ pots and 1.75 mm to the bypass gate jack bodies.
Selected-part and patched-hand access remain #20 work.

## Component assumptions and fit limits

PRESET uses an explicit **13 x 14 mm centered rear encoder projection**, with an **8.5 mm face**,
**12 mm mounting circle** and **16 mm hand-access circle**. This is a provisional packaging allowance,
not a selected encoder or a datasheet-qualified footprint. Actual tabs, pads, shaft, bushing, nut,
knob attachment, required push travel/force and board support remain #20 work.

Other controls keep their inherited envelopes: 8.5 mm pot knobs, 12 mm washers and conservative
12.5 x 11.35 mm rear tab-span boxes; for packing, jack nuts are an assumed 8.7 mm and rear bodies 9 x 10.5 mm,
6 mm above / 4.5 mm below the axis. Nothing is shrunk to manufacture a passing result.

| Current study                  | Front overlaps / outside | Mounting overlaps / outside | Rear overlaps / outside | Hand/plug overlaps / outside | USB cable-to-body conflicts / outside |
| ---                            | ---                      | ---                         | ---                     | ---                          | ---                                   |
| [6 HP mono](mono/6hp-mono.png) | 0 / 0                    | 0 / 0                       | 0 / 0                   | 19 / 13                      | 1 / 1                                 |
| [8 HP stereo](8hp-compact.png) | 0 / 0                    | 0 / 0                       | 0 / 0                   | 17 / 8                       | 2 / 1                                 |

These results concern conservative **2D projected envelopes**. They do not establish pad routing,
assembly tolerance, engraving clearance, actual cable bends, finger access, push support or Z-stack.
The display and USB rear envelopes are 0.25 mm apart on both active panels. The display and USB
rear envelopes clear the left panel edge by 0.50 mm and 1 mm respectively, and the Mono encoder
rear projection clears the right edge by 0.50 mm. Verify carrier and PCB clearances during #20.

The 6 HP parameter rows use 14.67 mm pitch. Each horizontal legend is centered over its
shaft. The bypass and FX legends share the y=78.30 mm baseline.
The Mono rear USB-to-first-pot gap is 0.985 mm. The first bypass-toggle to CV gap is 0.6 mm. Bottom audio rear bodies clear the illustrative lower rail band by 0.9 mm.
Print at 1:1 and check actual parts, lettering and patched access before accepting the assembly.
The rearranged, tighter jack rows trade space near the knobs for crowding lower down; access
projections remain warnings, not a claim of validated ergonomics.

The unchanged USB cable envelope is 16 x 26 mm, centered 9 mm below its jack. It projects 1 mm
beyond the left panel edge in both variants. Mono intersects the INPUT pot body; stereo intersects
INPUT and GATE. These warnings remain visible rather than shrinking the envelope. Real
cable bends, Seed3/carrier, power ribbon, connectors and the full Z-stack remain unverified.

The displayed `- - -` does not select a display part or digit count. The encoder's curved-arrow
artwork distinguishes its function from the pot pointer. PRESET push is required; the actual encoder
part and switch travel/force remain unselected.

## SD and service controls

[ADR 0006](../../../docs/eurorack/decisions/0006-defer-sd-expansion.md) defers SD beyond v1 and releases
its GPIO and inter-board reservations. All current models/previews omit its socket, opening,
card-access envelope and keepout. Earlier `SD?` overlays remain in Git history.

[ADR 0003](../../../docs/eurorack/decisions/0003-front-usb-updates-and-service-recovery.md) requires
routine preset/firmware maintenance through front USB. Forced recovery may use the Seed's buttons
after module removal. The obsolete REC placeholder is now removed from all source studies and
previews. PRESET push is required for ordinary manual confirmation under
[ADR 0008](../../../docs/eurorack/decisions/0008-61-preset-push-encoder.md). Extra service gestures
remain optional and are not assigned to that push by this sketch.

The accepted future internal MIDI connection adds no panel jack. No SD or MIDI port is hidden in
the current inventory. FX is lit while processing and off for dry/bypass; the green lens artwork
does not simulate runtime state. OUTPUT affects processing, not parameter-independent dry routing.

## Historical pressure studies

The older 4 HP and 6 HP stereo, and 4 HP mono studies retain the earlier PRESET pot and old packing
positions. Their labels are updated consistently, and REC/SD are absent, but they are not the current
encoder variants. Git history preserves the former optional-control overlays and earlier counts.

| Pressure study                  | Front faces | Faces + mounting | Rear bodies | Interpretation                                                             |
| ---                             |        ---: |             ---: |        ---: | ---                                                                        |
| [4 HP stereo](4hp-overflow.svg) | 10 overlaps |      13 overlaps | 23 overlaps | Deliberate overflow; hardware also crosses panel boundaries.               |
| [6 HP stereo](6hp-packing.svg)  |           0 |                0 |  8 overlaps | Dense attempt with LED and jack conflicts, not an accepted stereo width.   |
| [4 HP mono](mono/4hp-mono.svg)  |           0 |       6 overlaps | 21 overlaps | Rear control/jack and rail conflicts; USB body crosses the panel boundary. |

## Edit and regenerate

Edit [layout.json](layout.json) and [mono-layout.json](mono-layout.json), then regenerate both models:

```sh
python3 hardware/panel/concept/generate.py
python3 hardware/panel/concept/generate.py \
  --model hardware/panel/concept/mono-layout.json \
  --output-dir hardware/panel/concept/mono
sh hardware/panel/concept/render.sh
```

The default base-model command also writes `current-layouts.svg`, loading the current mono JSON
source directly. Run both generator commands after either model changes. `render.sh` uses installed
`rsvg-convert` at zoom 3 for all five full previews and `current-layouts.png`.

SVG coordinates and widths are actual millimetres within the annotated sheets. Print at 100%
without page fitting for a scale review. The study convention is `HP * 5.08 - 0.30 mm`, giving
20.02 / 30.18 / 40.34 mm at 128.5 mm high. The 0.30 mm deduction, mounting slots and 6 mm rail bands
remain illustrative; manufactured dimensions and tolerances are not selected.

## Source and diagnostic format

`schema_version: 1` uses `units: "mm"`. `panel` owns sheet dimensions, `envelopes` owns per-kind
front/mounting/rear/access/cable projections, `inventory` owns stable IDs and aliases, and `layouts`
owns positions, text and notes. Placement coordinates are centers. `rotation_deg` rotates the
footprint and its offsets by quarter turns; label coordinates affect artwork only.

The active layouts use a `panel_mark` with the product name, wordmark SVG filename, width,
right inset and bottom position in millimetres. Historical layouts use a centered
`panel_legend`. Review the artwork at 1:1 to check label and fastener clearance separately
from the body-overlap diagnostics.

Per-placement fields override inventory fields. The current `pot_preset` placements override its
historical `kind: "pot"` with `kind: "encoder"`; the pressure studies retain their historical pot.
Layout-specific `document_notes` describe the current variants' different inventory and assumptions.

The mono model inherits shared envelopes with `base_model`, `inventory_exclude`, `inventory_overrides`
and `additional_assumptions`; its own layouts supply mono placements. The generator records source
and inherited hashes in [diagnostics.json](diagnostics.json) and [mono diagnostics](mono/diagnostics.json).
Each layer records required overlap/outside counts, rail intrusion and rear pair clearances at or
below 0.5 mm. Cable diagnostics separately test rear cable/body projection intersections.
Zero-clearance touching is not counted as a positive overlap; it is not assembly clearance.

Stable SVG groups are `.front-controls`, `.front-hardware`, `.rear-envelopes`, `.access-envelopes`,
`.cable-envelopes`, `.optional-reservations` and `.conflict-markers`. Rear/access/cable layers are
hidden initially. `data-component` and `data-kind` identify the merged source placement. Show layers
in an SVG editor to inspect them. The same `panel_svg()` drives the current-layout overview.

- [Doepfer construction reference](https://doepfer.de/a100_man/a100m_e.htm): HP/height and example widths.
- [Thonk Micro T18 knobs](https://www.thonk.co.uk/shop/micro-knobs/): a real micro-knob reference.
- [Thonkiconn drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg): candidate asymmetric jack body.
- [Alpha pot drawing](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf): candidate pot body, tabs and mounting hardware.

The [front-panel guide](../../../docs/eurorack/front-panel-sketch.md),
[accepted UX](../../../docs/eurorack/decisions/0001-stereo-ux-contract.md) and
[electrical contract](../../../docs/eurorack/decisions/0002-electrical-interface-contract.md)
own the broader contracts. This model changes no firmware pin map or measured electrical behavior.
