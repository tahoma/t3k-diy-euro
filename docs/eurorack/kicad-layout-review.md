# Mono and Stereo KiCad layout review

[Issue #185](https://github.com/tahoma/t3k-diy-euro/issues/185) ·
[KiCad verification skill](../../.agents/skills/eurorack-kicad-verification/SKILL.md) ·
[Repeatable cases](agent-skills.md#kicad-layout-and-verification)

**Placement review, 2026-12-20. Hold fabrication.** The parts change reopened routing
on 8 HP euT3K Mono, 10 HP euT3Ks Stereo and shared Processing. All three agree with
their schematics, including the new Stereo right-input normal. The product stack also
passes all 50 contact positions per board. Three findings matter before routing settles.

1. Five surviving vias intersect paste. Move them out of the openings during rerouting
   and replot both variants. The last routed revision passed this check.
2. RV705.1 touches the nominal M2 clearance boundary on both I/O boards. Check the
   actual retainer, shim and joint before locking that area. On Stereo trial-fit Q1100
   and RV703 together. A pin-center check missed the solder access risk.
3. The J5 mating gauge exceeds the rigid depth allocation even at the shortest
   nominal connector spacing. Revisit the power plug envelope with the actual ribbon.
   Shortening the spacer alone cannot satisfy both constraints.

All results below are CAD observations and calculated screens. No board, manufacturing
output or exception was changed. No hardware was built or measured.

## Two checkpoints

- **Routed.** [510349c](https://github.com/tahoma/t3k-diy-euro/commit/510349c607df7491365d793c223e246854b83276)
  completed the three product layouts after Dev v2 (`26e914e`) and Dev v1
  (`ccf46b7`). The replay used
  [73293da](https://github.com/tahoma/t3k-diy-euro/tree/73293da2e4451498345f698e9d6f1a85eed24820).
  Its `hardware/eurorack` tree (`28ca82f67a7d503ee03d34e4bd12d6c3e832d0c2`)
  is identical to the development branch's committed tree at
  [448892d](https://github.com/tahoma/t3k-diy-euro/tree/448892d784ce1ce36081330cbd2b87b18e1a33a4).
  Of the five active PCBs, only Dev v1 changed after `510349c`, adding stackup
  data. All five returned zero active DRC violations, opens and parity differences.
  The detailed comparison below covers the three product boards.
- **Placement.** A verified copy of the uncommitted `tahoma/21-prog-stock-fit`
  worktree over `448892d`, frozen at 15:00 local time. The commit alone cannot
  reproduce these inputs. Match the hashes before reusing counts. A 14:53 copy
  had the same Stereo geometry but lacked its 40 saved exclusions. Repeating with
  the restored project changed active warnings from 40 to 31 on Stereo. The
  stencil results and open counts were unchanged. The figures below use the later copy.

The hardware manifest covers 306 files in `hardware/eurorack` and `hardware/panel`.
Sort relative paths as Python `Path` objects, skipping files ending in `.lck`,
`.kicad_prl`, `.DS_Store` or `.pyc`. Write each lowercase SHA-256, one space,
the repo-relative path and LF. The resulting manifest SHA-256 was
`0a64a5177e08b3ef19b85ed31810ce1291b80cfee1199214a95caf9b48496bb2`.

```text
SHA-256   PCB then project, by board
Mono      5d3eeae834eb622189741f1e0edfb9edc9bbae8b804c15d17bf67086b541e7aa
          8221a0864b93ef4f1a3b8131e6c366da6e8cce9f957616aebe8e7f979fb09b93
Stereo    3e4b6a572cd9d6803a98a56739edee46e5eb59218ce53919bf47f3d4bdf30611
          7fa7c12eaf7469592e73b2e2184bca3fbcb37a25d452a862db7a67bc31954213
Processing 1083c530bc27d0ba1bf7e05b5ac09a63d6ce452906d390f5d09116a948e54ec4
          b788cc1560c19d68357e2ff3e22e3d01a20c1c9ce71b5716c42351dc38293da6
```

## Electrical checks

| Placement board | Footprints | XML nets / pins | ERC warnings | Parity differences | Open items | Active / excluded DRC warnings |
| --------------- | ---------: | --------------: | -----------: | -----------------: | ---------: | -----------------------------: |
| Mono            |        168 |       128 / 457 |            8 |                  0 |        146 |                        21 / 17 |
| Stereo          |        225 |       155 / 588 |            8 |                  0 |        227 |                         31 / 9 |
| Processing      |        205 |       144 / 602 |            2 |                  0 |        458 |                          2 / 1 |

**831 unconnected items** are expected work at this stage. Saved and temporarily
refilled boards gave the same counts. No other active DRC errors or ERC errors.
Refresh the development copy of `product-placement.md` after rerouting. It still
quotes 197 footprints and 442 opens on Processing.

The comparison grouped XML nodes by connected reference and pin, then checked net names
against numbered PCB pads. Routed nets/pins were 127/456, 150/569 and 144/586 respectively.
All exported pins match. The extra blank Processing U2902.3 land persists across
both revisions. Confirm pin 3 against the fitted reference's package drawing before
release. A blank Stereo J211.TN land in the routed board now has a schematic net.

- **Both I/O boards.** DS1230.5 is now explicitly unconnected (decimal point).
  Verify orientation and digit order in the display test. The six `CONTROL_*_ATT`
  nets (INPUT_GAIN, OUTPUT, NOISE_GATE, BASS, MID, TREBLE), `SEL_CV_BUFFERED`
  and `SEL_CV_PRESENT_PANEL` retain local/global label warnings on each board.
  Check these eight groups for unintended joins on each sheet rename.
- **Stereo.** The [previous normaling gap](jack-behavior-review.md) is addressed in
  the circuit. J201.T feeds R221 and U22, U22.1 drives R224, and `RIGHT_NORMAL`
  joins R224.2 to J211.TN. DRC still reports that last pair open, as well as
  U22.5 to C221.1. Finish the signal, rail and return routes, then check left-only,
  right-only, both and neither patched through the two distinct channels.
- **Processing.** R72–R79 now bias J3.2–9 to DGND through eight 10 kΩ resistors.
  Verify routed continuity and reserved LOW during reset, rail changes and I/O
  removal. `CV_RX_RELAY_N` and `CV_RX_SHUNT_N` retain the two local/global
  warnings. Check both ends during the relay/shunt timing test. The development
  CV and bypass checks exercise assignments and calculations only.
- **Layer use.** Processing has no remaining inner tracks or vias in the copy.
  Mono still has 29 In2.Cu segments on `Net-(U1104A-OUT)`. Stereo has nine
  on `Net-(U1105-LED_A)` and two on the left `GATE_SENSE` path. Recheck escape,
  bypass-capacitor loops and ground continuity under the finished routes, especially
  at signal vias and display/analog boundaries. Document inner signal exceptions
  against [ADR 0010](decisions/0010-dual-land-passives-and-four-layer-routing.md).
  The routed revision's return-path review cannot qualify this floorplan.

The 18 ERC warnings are inherited. No excluded ERC findings surfaced. Ignored
ERC rules cover single global labels, four-way junctions, simulation models and
footprint filters. Ignored DRC rules cover missing courtyards, off-center via
endpoints, tuning profile geometry, footprint filters and footprint type. Review
those settings with the next layout. An ignored rule has no per-instance evidence.

## Footprint disposition

All DRC warnings were `lib_footprint_mismatch`. Match by footprint UUID, then
inspect the actual object. Of 81 saved exclusions, 27 still apply, 53 are active
warnings and one has no current finding. Mono U1105 adds one new warning.
The following groups cover each marker. No prior waiver is renewed by this review.

| Board      | Still excluded                                                                             | Active despite saved exclusion                                                                                                                     |
| ---------- | ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Mono       | D22, D1100–1101, H101, J701–703, Q1100–1101, RV704–705, U701–702, U1101–1102, U1106, U1230 | D20, D1103–1104, DS1230, J21, J201–202, J704–706, J1101, Q1, Q1200, RV701–703, RV706, SW31, U703, U1100                                            |
| Stereo     | D22, Q1100, RV704–706, U21, U703, U1100, U1106                                             | D1200, D1210, DS1230, J21, J27, J201–202, J211–212, J701–706, J1101, Q1, Q3, Q702, Q1101, Q1231, RV701–703, SW31, U3, U5, U1101–1102, U1104, U1230 |
| Processing | H101                                                                                       | J5, U2810                                                                                                                                          |

After normalizing face and angle in memory, the comparison covered local pad numbers,
positions, size, shape, active layers, drill and mask/paste overrides against the resolved
libraries. **25 of 81 reported instances differ in land or hole geometry.** These
differences predate the teardown. The other 56 match on those checks, including
positions within 0.000002 mm per axis. Check their markings and body clearances
before accepting local edits.

- **All 23 Qingpu jacks** (both J21, J201–202, J701–706 and J1101, plus Stereo
  J27 and J211–212) shorten the S slot from 1.80 × 0.90 to 1.60 × 0.90 mm.
  This includes the three suppressed Mono jacks. Mono J1101.T also narrows its
  2.40 mm land from 1.50 to 1.42 mm across the 0.90 mm slot, leaving 0.260 mm
  nominal side ring. Check terminal fit, finished slots and drill registration.
- **Both SW31** shorten the two tab slots from 4.40 × 2.20 to 3.10 × 2.20 mm
  and lands from 5.00 × 2.80 to 3.70 × 2.80 mm. Confirm tab sweep and plating
  on the same coupon. **RV701–706** now match library lands. The 24 horizontal
  2.30 × 1.10 mm slots give +0.169 mm modeled tab clearance and 0.210 mm end
  ring. Verify finished fit under [#37](https://github.com/tahoma/t3k-diy-euro/issues/37).
- **Courtyards and art.** Mono H101 reduces the radius from 2.45 to 2.10 mm.
  Inspect the neighboring RV704–706 body outlines and the contoured U1100
  courtyard. Stereo RV705 also has a local outline. Processing H101 adds a
  keepout. U2810 trims its courtyard half-height by 0.040 mm as well as moving
  the pin-1 mark. Check all against mounted bodies. For the remaining diode,
  transistor, IC, display and inlet artwork, compare the plotted polarity,
  reference and pin-1 marks with the fitted part. Do not renew an artwork waiver
  solely because the pads match.
- **Processing J30** retains its UUID but now uses the BCS socket footprint.
  All 40 lands agree with that library. Rotation changed from 180° to 0°,
  pin 1 moved from (121.620, 86.746) to (115.380, 81.370) and drills changed
  from Ø1.10 to Ø0.89 mm. Retire the old graphics rationale after reviewing
  the replacement's socket fit, orientation and insertion path.

## Assembly checks

Coordinates use native PCB millimetres, X right and Y down. Subtract (114, 22)
for the faceplate top-center frame. In the exported faceplate files add the
outline's top-left (20, 20) and half the panel width in X to that frame.

**Mating.** Processing F.Cu and I/O B.Cu share XY directly. J1.1 is AGND at
(96.050, 42.730), J2.1 DGND at (98.795, 132.880) and J3.1 right FX at
(129.205, 140.500), open on Mono. All 150 product contact drills match their
placed centers, Ø0.66 mm on Processing and Ø0.80 mm on the I/O boards.
The upward-facing Dev v2 fixture instead reflects X about 114 mm. All 50
fixture assignments match. Use the physical column in the
[pin map](dev-v1-board-interface.md#draft-numbered-pinout).

- Both products intentionally leave physical J3.2–9, .12 and .14 open.
  Mono also leaves J1.7, J2.13 and J3.1 open and grounds J1.3 to AGND.
  That gives 37 assigned contacts on Mono and 40 on Stereo.
- All 20 Mono and 25 Stereo control centers register. Jacks are square and
  each pot bank has a common angle. Both panel artwork options match the
  placed holes and profile features within 0.001 mm, including the bypass
  switch flats and 16.40 × 11.20 mm display window. Verify toggle direction
  and keying on actual parts.

**M2 support.** Mono H101, Stereo H102 and Processing H101 share a Ø2.20 mm
NPTH at (120.350, 62.900). The clearance rule area permits pads. RV705.1
on each I/O board is a 1.80 mm square at (116.500, 63.750).
Its right edge at X117.400 leaves exactly 2.950 mm to the hole center,
zero reserve against the Ø5.90 mm clearance circle. The nominal 4 mm
across-flats hex still clears by 0.641 mm at its corner. Check shim OD,
registration, solder fillet, lead trim and straight tool access on a coupon.
The zero reserve alone does not establish a short.

**Depth.** Use the [panel fit method](../../.agents/skills/eurorack-panel-fit/SKILL.md)
with the development [stack study](usb-c-adapter.md). Keep plate-to-I/O at
10.00 mm. The facing PCB gap `G` is a separate trial of 10.35–10.45 mm.
Reconcile the 10 mm facing-gap annotation in the interface preview and
illustrative connector model before using either for tolerances.

- The partial tolerance stack admits `G` from 10.1092 to 10.7188 mm.
  Housing and insertion margins at the trial limits are at least +0.2408 mm.
  Verify seated heights and the missing tolerances before selecting spacers.
- At fixed remaining dimensions P2 reaches `29.593 + G` and the J5 gauge
  `30.000 + G` behind the plate. The 39.8 mm rigid screen requires
  `G ≤ 10.207` and `G ≤ 9.800` respectively. Even the more permissive
  nominal connector minimum of 9.904 mm exceeds the J5 bound. At 10.45 mm
  the misses are 0.243 and 0.650 mm. The panel checker exits zero while
  printing both misses. Measure the exact plugs, strain relief and installed
  ribbons. The modeled USB jacket reaches 43.992 mm against the separate
  45 mm trial, leaving 1.008 mm before cable springback and case wiring.

### Soldering, probes and ink

The 120 Mono and 166 Stereo SMT footprints face back. All 188 Processing SMT
footprints face front. The through-hole exceptions agree with the development
assembly list. Solder J1–3 from the opposite face to SMT on all three boards,
along with Mono Q1/U1101/U1106 and Stereo Q1100/Q1101/U1100/U703.

The full plotted mask openings on the solder face expose seven courtyard
incursions and one tangency. Pad centers alone miss all eight. These are
access screens. Check the actual body, solder land, fillet and iron approach
before deciding whether placement needs to move.

| Board and solder face | Joint against neighboring part                 |       Nominal gap (mm) | Assembly trial                                                  |
| --------------------- | ---------------------------------------------- | ---------------------: | --------------------------------------------------------------- |
| Mono B                | J701.S / R1233, J702.S / R1222, J704.T / C1102 | −0.230, −0.030, −0.009 | Check access beside fitted SMT and rework of sleeve tabs.       |
| Stereo F              | Q1100.1 and .2 / RV703                         |         −0.150, −0.145 | Solder and trim Q1100 first. Check pot seating and heat access. |
| Stereo B              | RV702 and RV701 tabs / U1230                   |         −0.134, −0.020 | Trial the tab joints beside the installed driver.               |
| Stereo B              | RV702.3 / D1103                                |                  0.000 | Check fillet spread and diode rework.                           |

Q1100.1 starts at Y60.650 versus RV703 courtyard end Y60.800. The nominal
pot model ends at Y60.550, leaving only 0.100 mm to the land. No J1–3
opening intersects another courtyard. Stereo J3.13/.14 clear J27 by just
0.205 mm. Check both faces before mating. Probe before closing the stack.
Processing covers 11/11 rear Mono and 17/21 rear Stereo test-point centers
in projection. Stereo TP1, TP2, TP251 and TP402 still need a tool clearance
check. The plate covers all six front Mono points.

- **Silk and mask.** Checked 284 plotted text instances against 598 same-face
  courtyard shapes and 2,166 mask openings. No nominal intersections. The
  smallest text-to-mask distances were 0.173 mm (Mono name to J1.16),
  0.180 mm (Stereo TP211) and 0.211 mm (Processing R2913). Verify the
  board shop's clipping rules. Each name/version and S/N field is on the
  face opposite SMT.
- **Fitted visibility.** Processing J5 text reaches X102.418, clear of the
  courtyard at X102.550 but 0.018 mm inside the reserved 10.2 mm wide
  housing centered on X107.500. Verify legibility with the keyed plug and
  −12 V stripe fitted. The sole pin-1 strokes for J1–3 on each product PCB
  lie under nominal housings. Check orientation before insertion and
  continuity after mating. Illustrative model dots cannot prove keying.
  Gerber spot checks found the U2810 dot near pin 1 and the Mono D1100 bar
  beyond land 1. Check remaining polarity marks after placement freezes.
- **Reference coverage.** Silk identifies 84/168 Mono, 77/225 Stereo and
  111/205 Processing references. The rest appear on Fab, including Mono
  U1102 and U1105. On Stereo the labels for front Q3/Q702 are on the back.
  Those for rear J1–3, Q1100, Q1101, U1100 and U703 are on the front.
  Restore readable body-face cues where possible and identify exceptions
  on the assembly drawings.

## Fabrication output

Fresh Gerbers and separate plated and unplated drill files matched the
native outlines, holes, pad flash centers and extents, via centers, mask
and raw paste. All eight segments per profile match. Each board is 111 mm
high with a 17 × 8.5 mm relief from (105.50, 133.25) to (122.50, 141.75).
Drill coordinates differ by at most 0.0005 mm per axis. This comparison
does not cover every trace, zone contour, mask sliver or printed mark.

| Board      | Width mm | Plated incl. vias | Slots within plated | Vias | NPTH | Mask F / B | Raw paste F / B |
| ---------- | -------: | ----------------: | ------------------: | ---: | ---: | ---------: | --------------: |
| Mono       |    39.34 |               308 |                  44 |  155 |   11 |  170 / 478 |         0 / 303 |
| Stereo     |    49.50 |               359 |                  53 |  186 |   14 |  187 / 619 |         0 / 411 |
| Processing |    39.00 |               109 |                   0 |    0 |    1 |  596 / 116 |         482 / 0 |

**Same-net bores under B.Paste.** The following Ø0.30 mm holes intersect
openings despite no ordinary DRC rule finding for those overlaps. The table
uses Excellon coordinates restored to native XY. Negative gap means overlap.

| Board  | Pad     | Net           | Drill center mm  |      Gap mm |
| ------ | ------- | ------------- | ---------------- | ----------: |
| Mono   | C1105.1 | SEL_ANALOG_3V | 112.722, 100.833 |      −0.059 |
| Stereo | R1116.2 | AGND          | 113.400, 32.250  | bore inside |
| Stereo | D1104.1 | Net-(D1103-A) | 126.125, 32.875  | bore inside |
| Stereo | R1211.2 | DGND          | 122.460, 127.737 |      −0.105 |
| Stereo | D51.2   | DGND          | 129.425, 124.565 |      −0.099 |

Treat these as solder-wicking risks. Recheck actual apertures and positive
clearance after rerouting. The project stencil exporter independently rejected
both I/O boards. Processing yielded 478 openings after omitting C2 and R8.
The routed replay yielded 303, 394 and 462 accepted openings respectively.

The checked-in [stencil manifest](../../hardware/eurorack/stencils/manifest.json)
records KiCad 10.0.8 and different PCB hashes for all three. Mono still has
303 openings but only 183 positions agree. For example C1105's left opening
moved from (112.9725, 101.930) to (113.1725, 101.630). Regenerate from the
approved revision and compare positions, shapes and population before ordering.

## Replay

Use separate disposable copies with the matching schematics, project settings,
libraries, tools, panel data and `docs/eurorack/figures/render-prog-stack.py`.
The CV and bypass scripts and some fit inputs belong to the development copy.
Use the [skill's CLI sequence](../../.agents/skills/eurorack-kicad-verification/SKILL.md#trace-the-circuit-before-judging-placement)
on each copy. Give every board its own output folder. Run the inventory against
its matching routed report. Use the native project tables resolving `common-io`,
`dev-v1`, `dev-v1-io`, `processor` and the shared `T3K_*.pretty` libraries.

The review used KiCad CLI and pcbnew 10.0.9 on macOS with default configuration.
SHA-256 prefixes of the global symbol and footprint tables were `de613c95e311`
and `99ea5abbaa29`. The run logged local fontconfig and transient CLI lock-file
cleanup warnings. The standalone pcbnew interpreter also warned about wxApp
initialization but loaded the boards. Inspect the emitted files and status for each run. Exit 5 with
`--exit-code-violations` accompanied reported findings, including exclusions
when selected.

```sh
app=/Applications/KiCad/KiCad.app/Contents
export KICAD10_SYMBOL_DIR="$app/SharedSupport/symbols"
export KICAD10_FOOTPRINT_DIR="$app/SharedSupport/footprints"
export KICAD10_3DMODEL_DIR="$app/SharedSupport/3dmodels"
kpy="$app/Frameworks/Python.framework/Versions/Current/bin/python3"
h=hardware/eurorack
"$kpy" -B tools/check_dev_v2_mating.py \
  --mono "$h/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb" \
  --stereo "$h/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb"
"$kpy" -B tools/check_eurorack_panel_registration.py
python3 -B tools/check_eurorack_panel_fit.py
python3 -B tools/check_product_cv.py
python3 -B tools/check_product_bypass.py
```

For each `b` in `mono-v1-io`, `stereo-v1-io` and `processor` use
`pcb="$h/$b/t3k-euro-$b.kicad_pcb"` and the same stem for `sch` and `project`.
Export as saved. Also check the two faceplate options under `front-panels`.
For the separate exclusion report use
`kicad-cli pcb drc --format json --severity-exclusions --exit-code-violations -o "$out/excluded.json" "$pcb"`.
Use the all-severity report, including parity, for the inventory.

```sh
plots=$(mktemp -d)
kicad-cli pcb export gerbers --no-protel-ext --precision 6 \
  --layers F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts \
  -o "$plots/" "$pcb"
kicad-cli pcb export drill --drill-origin absolute --excellon-units mm \
  --excellon-zeros-format decimal --excellon-oval-format alternate \
  --excellon-separate-th -o "$plots/" "$pcb"
kicad-cli pcb export svg --mode-multi --exclude-drawing-sheet --drill-shape-opt 0 \
  --layers F.Silkscreen,B.Silkscreen,F.Fab,B.Fab,F.Mask,B.Mask -o "$plots/" "$pcb"
```

For the independent comparisons, negate CAM Y, pair each G85 centerline with
its cutter and compare both endpoints in either direction. Match X2 pad flashes
by reference, center (within 0.000003 mm) and rotated dimensions on each layer.
Remove each match once. Intersect plated via bores with actual rounded paste
rectangles. In unmirrored SVG use the glyph paths plus half stroke width and
mask outlines against native courtyard polygons on that face. Repeat with fitted
boxes where they extend farther. The [silk geometry routines](../../tools/check_dev_v1_silk_clearance.py)
supply the native geometry. These comparisons supplement the project tools.

To see independent failures even when the [stencil exporter](../../tools/export_product_stencils.py)
stops on the first one, run the diagnostic below from the copy's root. A printed
exception is a failed board regardless of the diagnostic's shell status.

```sh
python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from tools import export_product_stencils as s
with TemporaryDirectory() as d:
    for name, args in s.PRODUCTS.items():
        try:
            result = s.export_board(Path(d), "kicad-cli", name, *args)
            print(name, result["apertures"], result["dnp_omitted"])
        except ValueError as error:
            print(name, error)
PY
```
