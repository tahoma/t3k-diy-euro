# Eurorack front-panel concepts

Editable millimetre-scale studies for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
following the initial [#44](https://github.com/tahoma/t3k-diy-euro/issues/44) sketch. The current
wide designs are **euT3K (8 HP Mono)** and **euT3Ks (10 HP Stereo)**, each with six parameter
pots and one SEL encoder. The sketches illustrate provisional fit.

The [single-sided assembly study](../../../docs/eurorack/front-panel-sketch.md#single-sided-assembly-study)
shows the centered control positions in the 8 HP Mono and 10 HP Stereo
placement trial. Use its [center coordinates](wide-placement/layout-centers.json)
and [rear projections](wide-placement/wider-rear-projections.svg) for the
wider inter-board placement work.

![euT3K and euT3Ks front panels](wide-placement/wider-fronts.png)

Use KiCad's Python environment to refresh the rear-projection source from the
registered I/O boards, then render both wider views.

```sh
python3 tools/check_eurorack_panel_registration.py \
  --rear-geometry hardware/panel/concept/wide-placement/wide-mates.json
```

Render the artwork with the panel generator:

```sh
wide=hardware/panel/concept/wide-placement
python3 "$wide/generate.py"
for drawing in wider-fronts wider-rear-projections; do
  rsvg-convert --zoom 2.5 "$wide/$drawing.svg" -o "$wide/$drawing.png"
done
```

## Compact fit references

![Current mono and stereo sketches with screw-mounted PROG](current-layouts.png)

The [editable overview](current-layouts.svg) and the individual
[Mono](mono/6hp-mono.svg) and [Stereo](8hp-compact.svg) drawings use the same
geometry. The individual drawings include the assumptions and calculated warnings.

| Variant     | Parameter controls                                          | Preset section                                          | Panel envelope                  |
| ----------- | ----------------------------------------------------------- | ------------------------------------------------------- | ------------------------------- |
| 6 HP Mono   | Three rows with GAIN/THRSH/VOL left and LOW/MID/HIGH right. | Upper display, PROG and SEL. SEL.CV in the bottom row.  | 30.18 × 128.5 mm, illustrative. |
| 8 HP Stereo | GAIN/THRSH/VOL row followed by a LOW/MID/HIGH row.          | Upper display and PROG beside the SEL.CV / SEL pair.    | 40.34 × 128.5 mm, illustrative. |

Coordinates are in millimetres from the panel's top-left corner.

| Element          | 6 HP Mono       | 8 HP Stereo    |
| ---------------- | --------------- | -------------- |
| Vertical PROG    | (25.55, 20.25)  | (35.50, 20.25) |
| PRESET display   | (10.50, 12.15)  | (10.50, 12.15) |
| SEL encoder      | (12.55, 27.40)  | (22.50, 27.40) |
| SEL.CV jack      | (15.09, 115.60) | (9.70, 26.90)  |

The two-digit PRESET window is 16 × 8.5 mm. The vertical PROG opening is
4.00 × 9.55 mm. The two screw heads have 17 mm center pitch and an
illustrative diameter of 5.6 mm. The PROG label sits below the lower head
at y=34.20 mm. Measure the selected cable before establishing the
production cutout and fastener dimensions. The assembled 39.8 mm depth
and unplugging clearance remain open. [PROG fit and withdrawal](../../../docs/eurorack/usb-c-adapter.md) ·
[Front-panel guide](../../../docs/eurorack/front-panel-sketch.md)

Mono parameter rows are y=40.76 / 55.58 / 70.40 mm (14.82 mm pitch). Stereo rows are
y=43.0 / 62.6 mm (19.6 mm pitch). The lower rows carry bypass, GAIN.CV / THRSH.CV / VOL.CV,
LOW/MID/HIGH CV, and audio at y=82.85 / 94.10 / 104.85 / 115.60 mm. Mono reads IN, SEL.CV, OUT
on the bottom row.
Stereo reads IN.L, IN.R, OUT.L, OUT.R. Printed squares mark audio jacks and regular
octagons mark bypass gate jacks. The inner sides touch the 7.8 mm trial nuts at their midpoints.

The legends sit beneath their components. Mono centers BYP under its switch-and-gate pair
and FX under the lens at (24.68, 82.85) mm. Stereo places BYP.L and BYP.R under their pairs.
Its FX lenses are centered over the pairs at y=73.75 mm, with labels below each lens. Check
access with patch cables under #20.

The wordmarks sit at the upper right of the panels. PRESET labels the display.
The display's rear envelope clears the illustrative upper rail band by 1.15 mm.
Verify the mounting tolerance in #20. Legacy component IDs
such as `pot_drive` preserve the inherited ADC and net names.

Mono has **21 required assemblies**: six pots, one encoder, ten signal jacks, one bypass toggle,
one FX LED, one display and front USB. Stereo has **26**: six pots, one encoder, thirteen signal
jacks, two bypass toggles, two FX LEDs, one display and front USB.

## Pedal artwork

[FR-4 and aluminum printing requirements](../../../docs/eurorack/panel-print-requirements.md)
define the common target for cap height, ink width and spacing.

Active layouts set `artwork_style: "pedal"`: black panel, light regular Arial Narrow label outlines
and solid wordmarks derived from the original pedal artwork. The wide layouts
use the same joined cursive `eu` outline and center the 15.00 mm euT3K and
17.01 mm euT3Ks wordmarks between the upper rack slots. Both faces use
four 5.4 × 3.2 mm slots centered on the fixed threaded-strip grid. The wide layout source sets their positions
and the wordmarks' physical sizes.
Outlined squares mark audio inputs. Filled squares mark audio outputs and
leave the modeled jack nut area unprinted.
[Artwork sources and regeneration](artwork/README.md) record
the upstream PDF/AI and font evidence. Generated SVGs embed paths, with literal labels retained in
`aria-label`/`title`, avoiding runtime font substitution. Normal panel regeneration still uses only
the Python standard library; changing the outlined legend assets uses the separate artwork helper.
Physical hardware colors remain illustrations.

Stereo parameter pots use a 19.6 mm row pitch. The current FX LED row has at least
3.975 mm of rear clearance to the EQ pots and 1.60 mm to the bypass gate jack bodies.
Selected-part and patched-hand access remain #20 work.

## Component assumptions and fit limits

SEL uses a **13 × 14 mm centered rear projection**, **8.5 mm face**,
**12 mm mounting circle** and **16 mm hand-access circle**. The current physical
fit candidate is the longer-bushing Same Sky `ACZ11BR2E-20FD1-20CZ-0546`.
The [10 mm fit coupon](../../eurorack/fit-coupon/README.md) tests seating,
thread and lead reach at earlier control centers. Use the actual encoder
tabs, pads, shaft and fasteners to check push travel and board support in #20.

Other controls keep their inherited envelopes: 8.5 mm pot knobs, 12 mm washers and conservative
12.5 x 11.35 mm rear tab-span boxes; for packing, jack nuts are an assumed 8.7 mm and rear bodies 9 x 10.5 mm,
6 mm above / 4.5 mm below the axis. Nothing is shrunk to manufacture a passing result.

| Current study                  | Front overlaps / outside | Mounting overlaps / outside | Rear overlaps / outside | Hand/plug overlaps / outside | USB cable-to-body conflicts / outside |
| ------------------------------ | ------------------------ | --------------------------- | ----------------------- | ---------------------------- | ------------------------------------- |
| [6 HP Mono](mono/6hp-mono.png) | 0 / 0                    | 0 / 0                       | 2 / 1                   | 20 / 13                      | 2 / 0                                 |
| [8 HP Stereo](8hp-compact.png) | 0 / 0                    | 0 / 0                       | 1 / 1                   | 20 / 8                       | 3 / 0                                 |

These conservative **2D projected envelopes** flag possible fit conflicts. The
16 mm-wide rear USB proxy spills past the right edge and intersects the
encoder projection on both panels. On Mono it also intersects the
display projection. The separate cable proxy crosses the display and
encoder on both panels and reaches SEL.CV on Stereo. Verify the selected
extender, tool access and cable withdrawal against the 3D board stack
in [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21).

The Mono parameter rows use 14.82 mm pitch, with each horizontal legend centered below
its shaft. The GAIN.CV / THRSH.CV / VOL.CV row uses narrower glyphs and small centering offsets
for a 1.26 mm minimum ink gap. The bypass and Mono FX legends share the
y=89.45 mm baseline. The smallest illustrative lower-row rear gap is 0.25 mm.
The [native Mono trial](../../../docs/eurorack/mono-processor-placement-trial.md#mono-io-fit)
finds a 0.25 mm slot overlap with equal jack orientations at the current pitch.
Bottom audio rear bodies clear the illustrative lower rail band by 2.40 mm.
Print at 1:1 and check actual parts, lettering and patched access before accepting the assembly.

The display illustrates preset 42. The SEL knob illustration uses a curved arrow. The faceplate carries a white, upright 180° band outside the washer, with
0.85 mm of ink thickness. Encoder push is required for manual confirmation. The fit study will
check actual travel and force.

## SD and service controls

[ADR 0006](../../../docs/eurorack/decisions/0006-defer-sd-expansion.md) defers SD beyond v1 and releases
its GPIO and inter-board reservations. All current models/previews omit its socket, opening,
card-access envelope and keepout. Earlier `SD?` overlays remain in Git history.

[ADR 0003](../../../docs/eurorack/decisions/0003-front-usb-updates-and-service-recovery.md) requires
routine preset/firmware maintenance through front USB. Forced recovery may use the Seed's buttons
after module removal. The obsolete REC placeholder is now removed from all source studies and
previews. The SEL push confirms a manual selection under
[ADR 0008](../../../docs/eurorack/decisions/0008-61-preset-push-encoder.md). Extra service gestures
remain optional and are not assigned to that push by this sketch.

The accepted future internal MIDI connection adds no panel jack. No SD or MIDI port is hidden in
the current inventory. FX is lit while processing and off for dry/bypass; the green lens artwork
does not simulate runtime state. VOL adjusts the processed output level. Dry routing uses its own fixed gain.

## Edit and regenerate

Edit [layout.json](layout.json) and [mono-layout.json](mono-layout.json), then regenerate both models:

```sh
python3 hardware/panel/concept/generate.py
python3 hardware/panel/concept/generate.py \
  --model hardware/panel/concept/mono-layout.json \
  --output-dir hardware/panel/concept/mono
sh hardware/panel/concept/render.sh
```

The default generator writes `current-layouts.svg` from both panel JSON files.
Run both generator commands after either model changes. `render.sh` uses
`rsvg-convert` at zoom 3 for both individual layouts and the overview.

SVG coordinates and widths are actual millimetres within the annotated sheets. Print at 100%
without page fitting for a scale review. The study convention is `HP * 5.08 - 0.30 mm`, giving
30.18 / 40.34 mm at 128.5 mm high. The 0.30 mm deduction, mounting slots and 6 mm rail bands
remain illustrative; manufactured dimensions and tolerances are not selected.

## Source and diagnostic format

`schema_version: 1` uses `units: "mm"`. `panel` owns sheet dimensions, `envelopes` owns per-kind
front/mounting/rear/access/cable projections, `inventory` owns stable IDs and aliases, and `layouts`
owns positions, text, notes and the `prog_mount` screw geometry. Placement coordinates are centers.
`rotation_deg` rotates the footprint and its offsets by quarter turns. Label coordinates affect artwork only.

The active layouts use a `panel_mark` with the product name, wordmark SVG filename, width,
right inset and bottom position in millimetres. Review the artwork at 1:1 to check label and fastener clearance separately
from the body-overlap diagnostics.

Per-placement fields override inventory fields. The stable `pot_preset` ID refers to the SEL encoder.
Layout-specific `document_notes` describe each variant's inventory and assumptions.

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
