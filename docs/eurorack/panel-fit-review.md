# Mono and Stereo front-panel fit review

**Hold both stacks for mechanical corrections.** The four FR-4 plates match the
working layout. The I/O drill files turn 22 of 24 pot retention slots across the
tabs. Both I/O boards also need more rack entry clearance than the reference
rails provide. Resolve the rail section before committing to another routing pass.

This review uses the [8 HP euT3K and 10 HP euT3Ks layouts](front-panel-sketch.md),
[native boards](product-placement.md#mating-and-panel-registration) and
[both plate patterns](../../hardware/eurorack/front-panels/README.md) at
`5772e7a`. It supplies design evidence for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
No boards, artwork or part selections changed. Dimensions are in mm. Positive
gaps mean clearance, zero means contact and negative gaps mean overlap or shortfall.

## Pot retention slots

All twelve `RD901F-40-15F-B10K` footprints have the same −90° rotation.
The two unnumbered tabs on each pot are 4.80 either side of the shaft along X.
The [Alpha mounting pattern, page 5](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5)
puts the long dimension of each 1.80 × 1.10 slot along that line. The
[model](../../hardware/eurorack/3d-models/potentiometer_model.py) represents each
tab as a sharp 1.50 × 0.70 rectangle. These tab dimensions are approximations.

![Horizontal and vertical plated slots overlaid with the same horizontal tab](figures/pot-tab-fit.png)

[Editable overlay](figures/pot-tab-fit.svg) · [Mono I/O](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb) · [Stereo I/O](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb)

Only Mono RV701 has the expected drill direction. Compare two left tabs in the
Mono plated Excellon export. The Ø1.10 cutter moves 0.70 between end centers.

| Part  | G85 record                        | Axis | Model margin |
| ----- | --------------------------------- | ---- | -----------: |
| RV701 | `X96.73Y-55.25G85X96.03Y-55.25`   | X    |       +0.018 |
| RV704 | `X96.38Y-70.9G85X96.38Y-71.6`     | Y    |       −0.200 |

For the horizontal slot, the limiting corner gap is
`0.55 − hypot(0.75 − 0.35, 0.35)`. For the vertical slot, the tab exceeds
the width by 0.40. Measure the tab section, corner radii and pair pitch,
then check the finished plated slot limits with the board shop in
[#37](https://github.com/tahoma/t3k-diy-euro/issues/37). Even RV701 has little
allowance for variation.

**Correct the lands and drills together.** At Mono RV703 and RV706 the outer
land is only 1.45 wide. Turning the drill alone cuts 0.175 beyond each side.
Turning the whole 3.24-long land leaves only `133.67 − 131.62 − 1.62 = 0.43`
to the right edge. The outer tab of RV704 has the same problem at the left
edge. The [edge rule](product-placement.md#clearance-review-before-routing)
is 0.50. Check the smaller RV701 land as a precedent, then verify annular rings,
mask, adjacent routes, the H102 keepout and every exported slot on both boards.

## Entry between the rails

The [rack reference, §5.2.2](https://lzxindustries.net/eis/spec/part-core.html#edge-clearance)
allows a 110.00 opening at 3U, from Y9.25 to Y119.25. This is a compatibility
comparison. The intended case section still needs confirmation. Use the
finished panel top as Y0 and the outline centerlines on Edge.Cuts.

| Board          | Width | Y range     | Height | Top gap | Bottom gap |
| -------------- | ----: | ----------- | -----: | ------: | ---------: |
| Mono I/O       | 39.34 | 6.50–122.00 | 115.50 |   −2.75 |      −2.75 |
| Stereo I/O     | 49.50 | 6.50–122.00 | 115.50 |   −2.75 |      −2.75 |
| Processing     | 39.00 | 8.00–121.00 | 113.00 |   −1.25 |      −1.75 |

Straight insertion requires at least 115.50 before tolerances and working
clearance. Even the reference's 112.35 example falls short by 3.15 for I/O
and 0.65 for Processing. Check the entire insertion path and installed depths
against the actual extrusions with the power ribbon and adjacent modules fitted.

Trimming just the outlines would leave J2 and J3 reaching
`115.85 + 9.12 / 2 = 120.41`, 1.16 past the lower limit. The display window
starts at Y8.80 and PROG ends at Y120.00. Their projections enter the reference
bands by 0.45 and 0.75 respectively. Section the display, socket, flange and
screws at their actual depths. The rail bands drawn on the face alone cannot
establish those collisions.

## Connector seating and support

Use two separate gaps from the [stack drawing](front-panel-z-stackup.md#reference-planes-and-checks).
S runs from the plate back to the I/O front. G runs from the I/O rear to the
facing Processing surface. Both nominal values happen to be 10.00.

The [J1/J2/J3 models](../../hardware/eurorack/3d-models/interboard_models.py)
use 5.334 for the DWM shoulder, 8.38 to the pin tip and 4.57 for the
[SLM housing](https://suddendocs.samtec.com/prints/slm-1xx-01-x-x-mkt.pdf).
Use [Samtec's 2.03–3.05 insertion range](https://suddendocs.samtec.com/catalog_english/sms_th.pdf)
for the socket. The 3.10 pocket in the model is illustrative.

- Housing clearance requires G ≥ 9.904. Insertion is `12.95 − G`, so the
  combined nominal interval is **9.904–10.920**. At 10.00 the housings clear
  by just +0.096 and the pins enter 2.95.
- The [Würth 970100244 drawing](https://www.we-online.com/components/products/datasheet/970100244.pdf)
  cites DIN ISO 2768-1m. Applying the [general linear tolerance](https://www.rollco.no/storage/F8D401112668C9D95E62615619AC0E348D728FD77AE40FCB1571C5C4FEBFC92E/cae4c9032d854c72a0879dec405d80d3/pdf/media/e4ec85a7706e43f2ad6603b99c88914a/Standard_tolerances_milling_turning_and_cutting_P0000-1ENTI.pdf#page=1)
  gives 9.80–10.20. At 9.80 the housings overlap by 0.104 and the demanded
  insertion is 3.15, 0.10 over the limit. At 10.20 insertion is 2.75.

This varies only the standoff. Include actual terminal and housing tolerances,
seating and board flatness in [#110](https://github.com/tahoma/t3k-diy-euro/issues/110).
Measure the relaxed mated gap and spacer length together in
[#111](https://github.com/tahoma/t3k-diy-euro/issues/111) before tightening.
The screw must not pull a gap closed against the connector bodies.

## Controls at the common panel height

Use [the proposed hardware](front-panel-z-stackup.md#control-fit-at-the-10-mm-gap)
with S = 10.00 ± 0.10 and 1.60 ± 0.16 each for the I/O PCB and FR-4 plate.
These are design assumptions. The following checks distinguish the installed
pose from the board model.

- **SEL, SW31.** The 6.50 body and 2.38 rear ring require 1.12 lift. Mono's
  STEP offset is +1.12. Stereo's is zero, leaving 1.12 behind the ring and
  showing 1.90 of exposed bushing instead of 3.02. Align both models to
  the supported seat. The [model tabs](../../hardware/eurorack/3d-models/switch_encoder_models.py)
  project only 2.70 below the base, giving −0.02 at the solder face even
  though the 4.00 signal leads give +1.28. Gauge the tabs separately.
- **SEL tolerance.** With the [encoder drawing](https://www.sameskydevices.com/product/resource/acz11.pdf#page=4)
  dimensions 6.50, 4.00 and 7.00 varied independently by ±0.30 and the
  [rear ring](https://www.aluminumspacers.com/as50-16-6) by ±0.125, minimum
  body clearance is +0.595 and shortest signal projection +0.295. Minimum
  gross exposure is 2.435, **−0.065** after the trial 0.50 washer and 2.00
  nut, before thread runout. Check actual thread engagement and full push travel.
- **All 23 patch jacks.** The [jack model](../../hardware/eurorack/3d-models/jack_models.py)
  sits on the PCB with its 9.00 body 1.00 short of the panel back. The Ø6.00
  neck fits through the Ø6.40 hole with 0.20 nominal radial clearance. Seating
  the body against the panel reduces nominal tail projection from 1.90 to 0.90.
  Leave the nut against the panel when checking the lifted body.
- **Bypass.** The [toggle calculation](agent-skills.md#t3k-bypass-toggle)
  reproduces −0.42 minimum pin projection without the proposed shim and
  +0.33 with it. Check the keyed fit, nut driver and adjacent plug together.
  The [LED](https://www.sunledusa.com/products/spec/XLVG13D.pdf) at Ø2.25
  leaves 0.225 radial clearance in Ø2.70 before misalignment. Gauge its widest
  lead section against the Ø0.90 plated holes before setting the lens recess.

## Printed face and patched access

The same front ink is present on both textures at each width. These checks
use the [print targets](panel-print-requirements.md) and the plotted contours.

- **Rack screws.** The limiting feature is the SEL arc beside the upper-right
  screw on both panels. The Ø3.00 shank can move along a 2.20 segment plus
  0.10 in any direction inside the 5.40 × 3.20 slot. Subtract 3.60 from the
  segment-to-ink distance for a Ø7.00 head. This leaves +0.735 Mono and
  +0.715 Stereo, or **+0.085 and +0.065** after the 0.65 allowance.
- **Lettering.** Inset each plotted glyph by 0.10 to check for a break at
  the 0.20 stroke target. Only the M in Mono `MID.CV` splits, around
  X17.498/Y82.886. Its narrow diagonal measures about 0.199. The regular
  width M used on Stereo measures 0.211. Try the regular width on that
  legend and recheck spacing. The current group legends read BYP and
  BYP.L/R as [specified](requirements.md). There is no separate printed
  FX label. Reconcile this with the [FX labeling guidance](../../AGENTS.md)
  before freezing the ink.
- **Jack nuts.** The [concept](../../hardware/panel/concept/controls.json)
  uses Ø7.80 for the illustration and Ø8.70 for its conservative envelope.
  The closest EQ legend clears by +0.367 Mono and +0.368 Stereo at Ø7.80,
  but by −0.083 and −0.082 at Ø8.70. Measure across opposite corners and
  check the worst clocking on both proofs.
- **Hand space.** The assumed Ø16 knob and Ø12 plug access zones flag seven
  overlaps on Mono and nine on Stereo. Adjacent pot access zones overlap
  by 3.18 and 0.75 respectively, while the Ø12 washers clear by 0.82 and
  3.25. Four outer Mono hand zones extend 0.65 over the panel edges. Stereo
  SEL and SEL.CV overlap by 0.55 and the audio plug zones just touch at
  12.00 pitch. These are handling risks. Test the encoder push, visibility
  of both digits and plug removal with both neighbors fitted and every
  jack occupied.

## Display and PROG

The existing [Lite-On check](front-panel-z-stackup.md#stocked-lite-on-ltd-2601wc-fit-check)
still applies at the current DS1230 and J1 centers. The alternate display
would overlap the front pin row by 0.32 and the rear housing projection by
0.35. The active display window remains provisional.

The [present USB study](usb-c-adapter.md#fit-limits-for-the-exact-retail-variants)
places the receptacle at depth 40.23 and the assumed plug at 42.13 from the
finished face, exceeding the 39.80 target by 0.43 and 2.33. The proposed lower
seat improves depth but needs a new cable path. In the
[section check](figures/render-under-seed-stack.py), vary only
`under_seed_stack.seed.port_z_mm` in memory and compare the shortest modeled
seated ribbon through the full 7.00 approach.

| USB axis Z | Exposed ribbon | Loose end Y | Past I/O edge Y122 | First bend at Processing |
| ---------: | -------------: | ----------: | -----------------: | ------------------------ |
|     38.633 |        103.510 |     126.531 |             +4.531 | Clears local check       |
|     33.423 |         98.300 |     121.321 |             −0.679 | Fails 0.50 allowance     |

At the lower seat, the inner bend radius is 3.50 − 0.75 = 2.75. The relief
corner at Y116.64/Z24.80 is `hypot(2.14, 1.877)` from the bend center,
giving **−0.097** even before the allowance. Refit the first bend, loose-end
reach and [rear C80 clearance](usb-c-adapter.md#fit-limits-for-the-exact-retail-variants)
with the actual stock assembly. Keep the flange free while seating the Seed3.
Install the faceplate and fasten PROG last. Check full plug engagement,
strain relief, pinch points and removal with the rack power cable fitted.

## Verification record

- In the [layout frame](../../hardware/panel/concept/wide-placement/layout-centers.json)
  X increases right and Y down. Reverse exported negative Y, then subtract
  (20, 20) for the plates. The circuit boards use (114, 22) at panel top
  center. Compare to [the shared rows](../../hardware/panel/concept/wide-placement/bottom-prog.json).
- Both patterns regenerated identically. KiCad 10.0.9
  `pcb export drill --excellon-separate-th` and `pcb export gerbers --layers Edge.Cuts,F.Silkscreen,F.Mask`
  matched 24 Mono and 28 Stereo unplated holes/slots per plate, the display,
  PROG, and one or two keyed toggle profiles with the flat down. The finished
  40.34 and 50.50 widths each leave 0.30 total under the HP allocation.
  Rack slots span 25.40 and 35.56 horizontally and 122.50 vertically.
- With KiCad Python, [panel registration](../../tools/check_eurorack_panel_registration.py)
  passed all 20 Mono and 25 Stereo centers within 0.01 and checked control
  orientation. The [mating check](../../tools/check_dev_v2_mating.py) matched
  all 50 contacts and support positions on each stack. Neither tests tab fit.
- PCB DRC returned zero active errors or warnings on all seven boards.
  Schematic parity passed on the three circuit boards. Mono, Stereo and
  Processing retain [37, 40 and 4 footprint exceptions](product-placement.md#footprint-library-audit)
  respectively. ERC reported 8, 8 and 2 existing `same_local_global_label`
  warnings and zero errors.

This is a CAD and drawing review. After the corrections, repeat the exports
and use an actual-size print, an unpowered dry fit and a fully patched rack
trial for [#107](https://github.com/tahoma/t3k-diy-euro/issues/107). Record
the case profile, actual parts, seated gaps, lead projections and photos.
