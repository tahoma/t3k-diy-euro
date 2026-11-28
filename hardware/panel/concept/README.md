# Compact panel concepts

Editable first sketches for [issue #44](https://github.com/tahoma/t3k-diy-euro/issues/44).
These are millimetre-scale packing studies, not drill templates, selected parts, or a manufactured
fit claim. [Issue #20](https://github.com/tahoma/t3k-diy-euro/issues/20) owns final parts, panel/PCB
packaging, rail/screw clearances, depth, cable routing and a 1:1 physical review.

## Edit and regenerate

Edit [layout.json](layout.json), then run from the repository root:

```sh
python3 hardware/panel/concept/generate.py
sh hardware/panel/concept/render.sh
```

The generator uses only the Python standard library. PNG rendering uses installed `rsvg-convert`:

```sh
rsvg-convert --zoom 3 hardware/panel/concept/6hp-packing.svg \
  -o hardware/panel/concept/6hp-packing.png
```

SVG coordinates are actual millimetres, including the panel inside the annotated sheet. PNGs are
enlarged previews; print the SVG at 100% with no page fitting for a scale review. The width convention
is `HP * 5.08 - 0.30 mm`, giving 20.02 / 30.18 / 40.34 mm, at 128.5 mm high. The 0.30 mm deduction,
mount slots and 6 mm rail bands are illustrative. Doepfer's example actual widths are 20.00 / 30.00 /
40.30 mm; these sketches do not adopt manufacturing widths or hole locations.

## Source model

`schema_version: 1` uses `units: "mm"`. The top-level objects are:

| Field | Meaning |
| --- | --- |
| `panel` | HP pitch, panel height, illustrative width deduction and rail-band depth. |
| `envelopes` | Per-kind `front`, `mounting`, `rear`, `access` and optional `cable` shapes. Each is a circle or rectangle with `width_mm`, `height_mm` and optional center offsets `dx_mm` / `dy_mm`. |
| `inventory` | Stable component IDs, kinds, labels, shared pair/channel association, optional status and recovery reservation. |
| `layouts` | HP, title, placements by component ID, notes and optional text annotations. Placement coordinates are centers in panel millimetres; `rotation_deg` is a quarter turn. Label coordinates/sizes affect artwork only. |
| `sources`, `assumptions` | Provenance and limits of the illustrative envelopes. |

The same inventory is placed exactly once in all three studies: seven shared pots, seven CV jacks,
four audio jacks, two bypass gate jacks, two toggles, two processing LEDs, one numeric display and
front USB-C: **26 required logical elements**, including thirteen signal jacks. The initial model
also retains optional SD and an earlier recovery-access reservation.
No component is shrunk to make 4 HP fit; only the placement centers are compressed for that study.

[ADR 0003](../../../docs/eurorack/decisions/0003-front-usb-updates-and-service-recovery.md) now
requires routine preset updates from front USB using a responsive application and Daisy bootloader,
while forced recovery may require removing the module to reach the Seed's BOOT/RESET controls.
Neither a front REC control nor a PRESET push function is required; push remains an optional
convenience for [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) to evaluate.
The SVGs, model, PNGs and diagnostics still represent the initial inventory including REC.
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) must remove or reassess that placeholder in
the next layout revision while preserving all 26 required elements.

## Current findings

| Study | Front faces + mounting hardware overlaps | Rear-body overlaps in initial model | Interpretation |
| --- | --- | --- | --- |
| [4 HP](4hp-overflow.svg) | 15 | 25 | Deliberate overflow assessment; hardware also exceeds the panel edges. |
| [6 HP](6hp-packing.svg) | 0 | 10 | Genuine dense attempt with two pot columns and a lower 3 x 5 matrix. LED/recovery projections conflict; jack rows have zero rear clearance. |
| [8 HP](8hp-compact.svg) | 0 | 0 | Central processing LEDs remove the former touching/near-touching body pairs; no modeled non-SD rear pair has <=0.5 mm clearance. |

These counts exclude optional SD, which has additional conflicts, but include the earlier REC
placeholder. The diagnostics' `required` fields retain its original classification; these are not
recomputed counts for the updated 26-element requirement. Both compact studies also have
hand/plug-envelope interference and required USB cable-projection conflicts. A zero overlap count
does not provide tolerance, assembly, wiring, fingertip or depth clearance. The 6 HP lower right
toggle also enters the illustrative rear rail band. The rear pot rectangle conservatively applies
the maximum tab span over the full body height; actual parts/orientation may change those findings.

[diagnostics.json](diagnostics.json) records the source SHA-256, inventory, every overlap, bounds,
rail intrusion, rear clearance <=0.5 mm and rear cable-to-body projection conflict. Front circles
use circle geometry; rear bodies use conservative rectangles. Zero-clearance touching is recorded
as a near contact, not a positive overlap. All calculations are 2D; no Z-stack has been validated.

The front art uses an 8.5 mm knob with an explicitly stated 8-10 mm micro-knob range, an assumed
8.7 mm jack nut and the candidate rear jack body 9 x 10.5 mm (6 mm above / 4.5 mm below its axis).
Candidate pot mounting hardware is a 12 mm washer; the rear maximum tab-span envelope is
12.5 x 11.35 mm. Display, USB extender, SD socket, recovery access, toggle and LED envelopes remain
provisional. The numeric `- - -` graphic does not select a digit count or display technology.

The 6 HP port is drawn vertically in the spare pot-grid cell; that orientation must be checked
against the selected extender and cable. Matching repeated names link the separated pot and CV
grids; their differing column counts are an ergonomic tradeoff, not different control associations.
The 8 HP sketch groups the processing LEDs below the preset row, with L on the left and R on the
right under a shared PROC label. This frees the audio/bypass rows from LED-body near contacts;
remaining depth, hand/plug and cable warnings still need the checks above.

## Read the labels

DRIVE means shared INPUT GAIN; LEVEL means shared OUTPUT and affects processed audio only.
NG THR is the linked noise-gate threshold, distinct from BYP GATE L/R. BASS/MID/TREBLE CV use
-5 to +5 V with 0 V flat; DRIVE/LEVEL/NG THR/PRESET CV use 0 to +5 V. A patched CV replaces its
pot. Green L/R lens glyphs identify the processing LEDs: lit means PROCESS, off means dry/bypassed;
the drawn color does not simulate runtime state. Dry, fallback and temporary handoff ignore LEVEL.
The dashed SD? shape is optional. REC is an earlier recovery-access placeholder, not an LED or a
required front control. It does not select a button or circuit.
Audio labels retain IN L/MONO, IN R, OUT L and OUT R.

The [accepted UX](../../../docs/eurorack/decisions/0001-stereo-ux-contract.md) and
[electrical contract](../../../docs/eurorack/decisions/0002-electrical-interface-contract.md) own
behavior; this sketch does not change them.

## SVG layers and references

Stable groups are `.front-controls`, `.front-hardware`, `.rear-envelopes`, `.access-envelopes`,
`.cable-envelopes`, `.optional-reservations` and `.conflict-markers`. Rear/access/cable groups are
hidden by default; show their groups in an SVG editor or change `display:none` to inspect them.
Optional SD envelopes are nested in the corresponding groups, so optional and envelope visibility
can be controlled independently. `data-component` and `data-kind` identify every rendered envelope.
The generator's `panel_svg(model, layout, diagnostic, x=0, y=0)` provides the same panel geometry for
an interactive preview; do not copy a second set of coordinates into a separate visualization.

- [Doepfer construction reference](https://doepfer.de/a100_man/a100m_e.htm): HP/height and actual-width examples.
- [Thonk Micro T18 knobs](https://www.thonk.co.uk/shop/micro-knobs/): an actual 7.7 mm micro knob.
- [Thonkiconn drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg): asymmetric rear jack envelope.
- [Alpha candidate pot drawing](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf): body, tabs, washer and nut dimensions.

The references bound this investigation; none of these components has been selected for the module.
