# Compact panel concepts

Editable millimetre-scale studies for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
following the initial [#44](https://github.com/tahoma/t3k-diy-euro/issues/44) sketch. Current variants
are **6 HP mono** and **8 HP stereo**, each with six parameter pots and one PRESET encoder.
These are packing illustrations, not drill templates, selected parts or a manufactured fit claim.

## Current layouts

![Current mono and stereo layouts at the same physical scale](current-layouts.png)

[Same-scale overview SVG](current-layouts.svg) uses the same `panel_svg()` geometry as the individual
studies; it does not maintain another set of component coordinates. Its front artwork omits the
long diagnostic columns, while the full [mono](mono/6hp-mono.svg) and [stereo](8hp-compact.svg)
files retain the assumptions and calculated warnings.

| Variant | Parameter controls | PRESET | Panel envelope |
| --- | --- | --- | --- |
| 6 HP mono | Contiguous three-row block: LEFT INPUT, GATE, OUTPUT; RIGHT LOW, MID, HIGH. USB beside PRESET below that block. | Encoder below the block, on the right. | 30.18 x 128.5 mm, illustrative. |
| 8 HP stereo | Top row: INPUT, GATE, OUTPUT. Middle row: LOW, MID, HIGH. | Encoder below the parameter rows. | 40.34 x 128.5 mm, illustrative. |

The mono parameter rows sit at y = 23.5 / 36.9 / 50.3 mm, with PRESET at (23.18, 64.7) mm.
Both active variants place USB at **(7, 64.7) mm, unrotated**, measured from the panel's top-left
corner. This common middle-left location is a processing-board packaging study, not a verified
Seed3 connector alignment or pass-through route. #20 must validate the full Seed3, front/carrier
board stack, extender and cable route before adopting the position.

Both CV banks read INPUT CV / GATE CV / OUTPUT CV, then LOW CV / MID CV / HIGH CV. PRESET CV remains
separate. Internal IDs such as `pot_drive`, `pot_noise_gate`, `pot_level` and `pot_preset` are stable
legacy aliases; the front legends do not reassign ADC order, nets or control meaning.

The active headers place a larger T3K mark at the upper right, with MONO/STEREO below. The display
and its PRESET legend sit at the upper left; PRESET is above the screen, clear of the first knob-row
labels. Display centers are (11.5, 11.25) mm in both variants. Existing envelopes are unchanged. The stereo pot-row spacing is described below; all other
component positions are unchanged. The display rear is only 0.25 mm below the illustrative upper
rail band; selected mounting and tolerances remain unqualified. Historical headers are unchanged.

Stereo parameter rows are at y=23.5 and 43.1 mm, with PRESET pinned at y=62.7 mm: 19.6 mm center
spacing between rows and from EQ to PRESET. The INPUT/GATE/OUTPUT row aligns with mono's first
row. USB, encoder, display, jacks and LEDs retain their prior positions. Mono geometry is unchanged.
The hand-access proxy now has 13 stereo overlaps: four vertical pot-pair conflicts were removed,
while moving the upper row closer to the display adds two display/access warnings. These require
1:1 review rather than interpreting the improved spacing as validated ergonomics.

The mono inventory has **21 required elements**: six pots, one encoder, ten signal jacks, one bypass
toggle, one FX LED, one display and front USB-C. Stereo has **26**: six pots, one encoder, thirteen
signal jacks, two bypass toggles, two FX LEDs, one display and front USB-C.

## Component assumptions and fit limits

PRESET uses an explicit **13 x 14 mm centered rear encoder projection**, with an **8.5 mm face**,
**12 mm mounting circle** and **16 mm hand-access circle**. This is a provisional packaging allowance,
not a selected encoder or a datasheet-qualified footprint. Actual tabs, pads, shaft, bushing, nut,
knob attachment, required push travel/force and board support remain #20 work.

Other controls keep their inherited envelopes: 8.5 mm pot knobs, 12 mm washers and conservative
12.5 x 11.35 mm rear tab-span boxes; jack nuts are an assumed 8.7 mm and rear bodies 9 x 10.5 mm,
6 mm above / 4.5 mm below the axis. Nothing is shrunk to manufacture a passing result.

| Current study | Front overlaps / outside | Mounting overlaps / outside | Rear overlaps / outside | Hand/plug overlaps / outside | USB cable-to-body conflicts / outside |
| --- | --- | --- | --- | --- | --- |
| [6 HP mono](mono/6hp-mono.png) | 0 / 0 | 0 / 0 | 0 / 0 | 20 / 13 | 4 / 1 |
| [8 HP stereo](8hp-compact.png) | 0 / 0 | 0 / 0 | 0 / 0 | 13 / 8 | 4 / 1 |

These results concern conservative **2D projected envelopes**. They do not establish pad routing,
assembly tolerance, engraving clearance, actual cable bends, finger access, push support or Z-stack.
There are no current rear-body pairs at 0.5 mm or less, but edge clearance is limited: the mono
encoder rear projection is only 0.5 mm from the right edge, and both USB rear projections are
1 mm from the left edge. Panel edge is not a validated PCB edge or carrier clearance.

The 6 HP parameter rows use 13.4 mm pitch, leaving 1.4 mm between the modeled 12 mm washers for
inter-row labels. This is still dense; engraving, selected mounting hardware and 1:1 access require
review. The unchanged USB cable envelope is 16 x 26 mm, centered 9 mm below its jack; at the
common location it projects **1 mm beyond the left panel edge in both variants**. Its projection
intersects INPUT CV, GATE CV, LOW CV and MID CV rear bodies in mono; stereo intersects PRESET
encoder, left FX LED, INPUT CV and LOW CV. These warnings remain visible rather than shrinking
an unqualified envelope. A real depth/cable route must resolve them. Full Seed3, carrier,
connector, power-ribbon and inter-board assemblies remain to be placed and validated.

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

| Pressure study | Front faces | Faces + mounting | Rear bodies | Interpretation |
| --- | ---: | ---: | ---: | --- |
| [4 HP stereo](4hp-overflow.svg) | 10 overlaps | 13 overlaps | 23 overlaps | Deliberate overflow; hardware also crosses panel boundaries. |
| [6 HP stereo](6hp-packing.svg) | 0 | 0 | 8 overlaps | Dense attempt with LED and jack conflicts, not an accepted stereo width. |
| [4 HP mono](mono/4hp-mono.svg) | 0 | 6 overlaps | 21 overlaps | Rear control/jack and rail conflicts; USB body crosses the panel boundary. |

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

An optional layout-level `panel_mark` defines the active two-line product mark: name/variant text,
right inset, baseline positions and type sizes in millimetres. Layouts without it keep the earlier
centered `panel_legend`. Text styling is artwork and is not included in body-overlap diagnostics;
review the rendered glyphs and print at 1:1 for real label/fastener clearance.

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
