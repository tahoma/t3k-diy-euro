# T3K Eurorack board previews

The Dev v1 and Dev v2 images use the PCB sources from merged PRs #162
and #163. The product boards and stacks use `633429e` from #165. The
product copper views show the routing drafts.
[Dev v1 source PR #162](https://github.com/tahoma/t3k-diy-euro/pull/162) ·
[Dev v2 source PR #163](https://github.com/tahoma/t3k-diy-euro/pull/163) ·
[Product CAD source PR #165](https://github.com/tahoma/t3k-diy-euro/pull/165)

## Copper layers

Each composite shows F.Cu, In1.Cu, In2.Cu, and B.Cu on the same scale and in the same physical front-view orientation. KiCad refills the zones for the plot. The SVGs preserve native copper, drill, and outline geometry, and the images record their PCB hashes.

| Board                   | Four-layer view                                             | Editable plot                                               |
| ----------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| Dev v1                  | [PNG](figures/native-board-layers/dev-v1-copper.png)        | [SVG](figures/native-board-layers/dev-v1-copper.svg)        |
| Dev v2                  | [PNG](figures/native-board-layers/dev-v2-copper.png)        | [SVG](figures/native-board-layers/dev-v2-copper.svg)        |
| Shared Processing v1    | [PNG](figures/native-board-layers/processing-v1-copper.png) | [SVG](figures/native-board-layers/processing-v1-copper.svg) |
| 8 HP euT3K Mono I/O     | [PNG](figures/native-board-layers/mono-v1-copper.png)       | [SVG](figures/native-board-layers/mono-v1-copper.svg)       |
| 10 HP euT3Ks Stereo I/O | [PNG](figures/native-board-layers/stereo-v1-copper.png)     | [SVG](figures/native-board-layers/stereo-v1-copper.svg)     |

```sh
python3 docs/eurorack/figures/native-board-layers/render.py
```

## Bare and assembled board faces

These orthographic views show soldermask, silkscreen, lands and holes in the bare views, then the fitted package models in the assembled views. Front and back follow KiCad’s F.Cu and B.Cu faces. The front of each I/O board faces the controls. The back of Processing faces the rack and carries the Seed3. Dev v1 uses leaded passives at eligible dual-land sites, with the front-mounted SOIC-16 display driver.

| Board                   | Bare front                                                         | Bare back                                                        | Assembled front                                                              | Assembled back                                                             |
| ----------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- | ---------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Dev v1                  | [Bare front](figures/native-board-faces/dev-v1-bare-front.webp)    | [Bare back](figures/native-board-faces/dev-v1-bare-back.webp)    | [Assembled front](figures/native-board-faces/dev-v1-assembled-front.webp)    | [Assembled back](figures/native-board-faces/dev-v1-assembled-back.webp)    |
| Dev v2                  | [Bare front](figures/native-board-faces/dev-v2-bare-front.webp)    | [Bare back](figures/native-board-faces/dev-v2-bare-back.webp)    | [Assembled front](figures/native-board-faces/dev-v2-assembled-front.webp)    | [Assembled back](figures/native-board-faces/dev-v2-assembled-back.webp)    |
| Shared Processing v1    | [Bare front](figures/native-board-faces/processor-bare-front.webp) | [Bare back](figures/native-board-faces/processor-bare-back.webp) | [Assembled front](figures/native-board-faces/processor-assembled-front.webp) | [Assembled back](figures/native-board-faces/processor-assembled-back.webp) |
| 8 HP euT3K Mono I/O     | [Bare front](figures/native-board-faces/mono-io-bare-front.webp)   | [Bare back](figures/native-board-faces/mono-io-bare-back.webp)   | [Assembled front](figures/native-board-faces/mono-io-assembled-front.webp)   | [Assembled back](figures/native-board-faces/mono-io-assembled-back.webp)   |
| 10 HP euT3Ks Stereo I/O | [Bare front](figures/native-board-faces/stereo-io-bare-front.webp) | [Bare back](figures/native-board-faces/stereo-io-bare-back.webp) | [Assembled front](figures/native-board-faces/stereo-io-assembled-front.webp) | [Assembled back](figures/native-board-faces/stereo-io-assembled-back.webp) |

```sh
node docs/eurorack/figures/render-native-board-faces.mjs docs/eurorack/figures/native-board-faces
```

The product views show the square jack bodies and matching pot angles.
All fitted SMT lands are on Processing F.Cu or on Mono and Stereo B.Cu.
The current J1/J2 parts and several I/O semiconductors still require
outer-face solder access.
[Product assembly faces and remaining joints](https://github.com/tahoma/t3k-diy-euro/blob/633429e51a0ec54c8699b8d6c7869851a3b78b64/docs/eurorack/two-board-cv-feasibility.md#product-assembly-faces)

### Mono encoder review

![Native Mono front crop showing the squared SEL encoder and parameter pots](figures/native-board-faces/mono-encoder-square.webp)

The Mono review candidate squares SEL to 90° at its existing shaft center.
The stock spacer lifts its body 1.12 mm. KiCad's projected courtyard still
intersects an adjacent Alpha pot terminal. The assembled STEP solids show
0.47 mm nominal clearance at that corner. Check that clearance with the
actual spacer, controls and faceplate before accepting the overlap in
layout. [Mono encoder draft #166](https://github.com/tahoma/t3k-diy-euro/pull/166)

## Assembled isometric boards

![Dev v1 component and rear isometrics, with the Seed3 and SOIC display driver fitted](figures/native-assemblies/dev-v1-isometric-pair.webp)

| Board                   | Front isometric                                          | Back isometric                                        |
| ----------------------- | -------------------------------------------------------- | ----------------------------------------------------- |
| Dev v1                  | [Front](figures/native-assemblies/dev-v1.webp)           | [Back](figures/native-assemblies/dev-v1-back.webp)    |
| Dev v2                  | [Front](figures/native-assemblies/dev-v2.webp)           | [Back](figures/native-assemblies/dev-v2-back.webp)    |
| Shared Processing v1    | [Front](figures/native-assemblies/processor-mating.webp) | [Back](figures/native-assemblies/processor-seed.webp) |
| 8 HP euT3K Mono I/O     | [Front](figures/native-assemblies/mono-io.webp)          | [Back](figures/native-assemblies/mono-io-back.webp)   |
| 10 HP euT3Ks Stereo I/O | [Front](figures/native-assemblies/stereo-io.webp)        | [Back](figures/native-assemblies/stereo-io-back.webp) |

The modeled assemblies show stock package bodies and the modeled sockets. Processor PhotoMOS sites, U1105 on the three I/O boards, and a handful of Dev v2 passives and test pads appear as their lands in the absence of linked package models.

## Multi-board stacks

See the [mated stacks with the PROG extender](#mated-stacks-with-the-prog-extender) for the
product cable bends and Processing cutout section.

![Dev v2, euT3K Mono and euT3Ks Stereo in mated and exploded views](figures/native-assemblies/native-stack-overview.webp)

| Stack                                   | Mated view                                                 | Opposite view                                                      | Exploded view                                                    |
| --------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- |
| Dev v2 with Processing and Seed3        | [Above bench](figures/native-assemblies/dev-v2-mated.webp) | [Underside](figures/native-assemblies/dev-v2-mated-back.webp)      | [Exploded](figures/native-assemblies/dev-v2-mated-exploded.webp) |
| euT3K Mono with Processing and Seed3    | [Rack side](figures/native-assemblies/mono-mated.webp)     | [Controls side](figures/native-assemblies/mono-mated-front.webp)   | [Exploded](figures/native-assemblies/mono-mated-exploded.webp)   |
| euT3Ks Stereo with Processing and Seed3 | [Rack side](figures/native-assemblies/stereo-mated.webp)   | [Controls side](figures/native-assemblies/stereo-mated-front.webp) | [Exploded](figures/native-assemblies/stereo-mated-exploded.webp) |

The mated models use the common J1/J2 datums and a nominal 10 mm board gap. Dev v2 turns Processing about PCB Y for upward mating on the bench. The exploded views add 20 mm of illustrative separation along the mating axis. The renders depict the PCBs, trial connectors and fitted Seed3, with faceplates, caps, fasteners and PROG extenders outside the pictured assembly. Connector heights, support hardware and seating remain hardware checks. [Stock board-to-board mounts](two-board-cv-feasibility.md#upper-j2-and-stack-support)

Regenerate the native GLBs with KiCad, render the cameras with Blender and save the web previews with ImageMagick. Set `KICAD10_3DMODEL_DIR` if the STEP library is installed outside its standard macOS location.

```sh
node docs/eurorack/figures/export-native-board-models.mjs /path/to/models
blender --background --factory-startup --python docs/eurorack/figures/render-native-board-assemblies.py \
  -- /path/to/models /path/to/images
python3 docs/eurorack/figures/publish-native-assembly-previews.py \
  docs/eurorack/figures/native-assemblies /path/to/images
```

### Mated stacks with the PROG extender

**Clearance study.** The orange jacket follows prescribed curves. The
model solves for equal cable length at each test position. Cable stiffness,
springback, friction, retention and plug loads are outside that calculation.
The perimeter layout remains an illustrative clearance case. An installed
perimeter route would need defined capture points and a free service loop
so the plug can move without pulling on the Seed3 receptacle.
[Installation and sample checks](usb-c-adapter.md#cable-retention-and-service-slack)

![Prescribed PROG cable poses on Mono and Stereo, with Mono plug interference shown in red](figures/native-assemblies/product-prog-stacks.webp)

The posed path crosses the upper edge, places two bows along the panel's
left side, then wraps below the rack-power header and returns beneath the
Seed3. The views use the 7.11 mm trial header and socket stack. The front
receptacle stays fixed. Moving the Seed plug and first bend 10 mm toward
the top in the model adds 10 mm to the straight run beneath the Seed3.
The solver removes 5 mm from each bow to show one equal-length pose.

![Prescribed PROG cable shapes at two test positions, with the Mono plug interference marked red](figures/native-assemblies/prog-cable-motion.webp)

**Mono service interference.** The estimated upper end of the male
U-turn meets the fixed front receptacle mold at about **5.7 mm** of axial
travel. The red 10 mm view shows the interference test position. The
receptacle on Stereo sits 5.08 mm farther outboard and clears the same
modeled plug sweep. Verify the stock mold, grip access and, if the Mono
conflict is confirmed, a disassembly sequence that preserves the cable.

The geometry uses **300 mm of flexible jacket**, a 4.4 mm outside diameter,
and an assumed 8.6 mm centerline bend radius. The vendor lists 30 cm and
17 mm mounting pitch without dimensioning the free jacket between the
boots. The straightened perimeter route requires about **287 mm Mono**
and **292 mm Stereo** of free jacket for the full 10 mm study. Measure that
span on the stock part. [USBFever UF006446](https://www.usbfever.com/right-angle-usb-c-male-to-panel-mount-female-cable)

For the prescribed poses, the jacket reaches **38.90 mm depth** with
first flex assumed 26.5 mm behind the back of the 1.6 mm faceplate. Native
board geometry yields 0.54 mm minimum nominal jacket clearance over the
sampled positions. The lower wrap leaves about 0.49 mm to a projected
rack-power mate. Those gaps can disappear with small cable movement.
Evaluate a shorter straight or side-exit lead with the fitted ribbon
and rack rails, then decide whether any restraint is needed.

![Section through the Seed3 plug and plan of the shared Processing relief](figures/native-assemblies/prog-clearance-section.webp)

The molded toe reaches about **20.19 mm** behind the front face at the
trial seat. The Processing PCB occupies **23.20–24.80 mm**. A 0.5 mm toe
clearance behind an uninterrupted PCB would move the estimated rear
heel to **43.8 mm** at the upper photo bound. The shallow first bend
shifts the jacket sideways and rises toward the Seed3 underside. The
jacket clears the rear surface of Processing by panel **Y ≈ 56.5 mm**,
or **Y ≈ 58.0 mm** with 0.5 mm allowance. The existing cut runs to
**Y = 58.2 mm**. That lower extension is for the jacket, and the rigid mold
ends around Y = 49.5 mm when seated. The top of the cut reserves plug
travel. The square front receptacle still needs its own edge pocket.
Check the measured jacket sweep before narrowing the lower part of the
11.18 mm channel. [Straight and side-exit candidates](usb-c-adapter.md#stock-extensions-with-straight-and-side-exit-plugs)
[Packaging #20](https://github.com/tahoma/t3k-diy-euro/issues/20) ·
[PROG #21](https://github.com/tahoma/t3k-diy-euro/issues/21) ·
[Assembled fit #107](https://github.com/tahoma/t3k-diy-euro/issues/107)

[Editable motion drawing](figures/prog-cable-motion.svg) ·
[Editable section drawing](figures/prog-clearance-section.svg) ·
[Centerline and service geometry](figures/prog_cable_route.py) ·
[3D overlay and render source](figures/render-native-prog-stackups.py)

```sh
blender --background --factory-startup --python docs/eurorack/figures/render-native-prog-stackups.py \
  -- /path/to/models hardware/panel/concept/wide-placement/layout-centers.json /path/to/prog-images
python3 docs/eurorack/figures/publish-native-assembly-previews.py \
  docs/eurorack/figures/native-assemblies /path/to/images /path/to/prog-images
```

## 8 HP Mono and 10 HP Stereo

![8 HP euT3K and 10 HP euT3Ks front panel mockups](../../hardware/panel/concept/wide-placement/wider-fronts.png)

Both panels use centered wordmarks, four rack slots, the right-edge
screw-mounted PROG position and the centered selector layout. [Panel drawing and control centers](front-panel-sketch.md#single-sided-assembly-study)

![Both PCB faces for Mono I/O, shared Processing, and Stereo I/O](figures/wide-product-pcb-faces.png)

Each I/O PCB puts SMT on the Processing-facing side. The shared
39 × 113 mm Processing PCB puts its SMT on the I/O-facing side. The
rack-facing side carries the Seed3 sockets and rack power connector.
The Processing preview groups the left-audio feedback and bypass
passives with their IC and uses the CV circuit blocks as placement guides.
The board images illustrate provisional placement.
[Circuit-local placement measurements](two-board-cv-feasibility.md#processing-circuit-locality) ·
[Editable PCB face drawing](figures/wide-product-pcb-faces.svg)

![Assembled and exploded 3D views of euT3K and euT3Ks](figures/wide-product-stacks.png)

The assembled views use the nominal 10 mm faceplate-to-I/O gap, 10 mm
I/O-to-Processing gap and 7.11 mm Seed3 seating height. The exploded
views add space between layers for inspection. Both stacks use the
same shifted J1/J2 datums and Seed3 position. Both I/O boards have
the same right-edge PROG socket notch. The shared Processing PCB has
a separate cable withdrawal cutout. The board faces and stacks use
the same cutout outlines. On euT3Ks, C50 and C212 mount on the
Processing-facing side and their plated tails are visible on the
panel side. Component bodies illustrate the placement footprints. Routing, hardware
tolerances and the installed PROG bend and withdrawal at 39.8 mm remain
open. [Editable stack drawing](figures/wide-product-stacks.svg) ·
[Placement results](two-board-cv-feasibility.md#8-hp-mono-and-10-hp-stereo-one-smt-face-per-pcb)

The PCB and stack renderers use the same [placement geometry](../../hardware/eurorack/cv-placement/two-board/wide-placement.json).
Regenerate both figures from the repository root with Node and `rsvg-convert`.

```sh
node docs/eurorack/figures/render-wide-product-pcb-faces.mjs
node docs/eurorack/figures/render-wide-product-stacks.mjs
```

## Native KiCad references

The native KiCad views retain the compact placement references and include
datasheet-derived STEP models for the bench controls and trial mating connectors. The exploded Mono and Stereo studies
use provisional I/O envelopes and exaggerated spacing.
[Mechanical models and sources](../../hardware/eurorack/3d-models/README.md)

### Standalone Dev v1

![Standalone Dev v1 quote baseline bare board and both assemblies, including axial diode alternates](figures/dev-v1-current-assembly.png)

These views show the [quote baseline](dev-v1-placement.md#assembly-and-copper-views).
The active PCB uses the [shared PCA9531 display circuit](dev-v1-indicators.md#display-circuit-and-assembly).

[Full-size bare board](figures/dev-v1-current-bare.png) ·
[Through-hole assembly](figures/dev-v1-current-through-hole.png) ·
[SMT resistor, capacitor and diode assembly](figures/dev-v1-current-smt-passives.png) ·
[Seed3 installed and bench probes](dev-v1-placement.md#seed3-seating-and-probe-access) ·
[Oblique socket detail](figures/dev-v1-dip-socket-detail.png) ·
[Four-layer routing view](figures/dev-v1-routing-layout.png)

[KiCad board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb) ·
[Placement and routing notes](dev-v1-placement.md)

### Processor-mated Dev v2

![Dev v2 with the paired parameter bank, bypass groups, stereo audio row and serial-number field](figures/native-board-faces/dev-v2-assembled-front.webp)

[KiCad board](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb) ·
[Fixture notes](dev-v2-mated-fixture.md) ·
[Mated upward fixture](figures/native-assemblies/dev-v2-mated.webp)

### Shared Processor v1

![Processor I/O-facing side with J1 and J2 trial stackers and rack-facing side with Seed3 sockets](figures/processor-with-trial-mates.png)

[KiCad board](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb) ·
[Stack placement study](dev-v1-board-interface.md#placement-and-spacing-study) ·
[Current courtyard screen](mono-processor-placement-trial.md#processor-v1-fit) ·
[Earlier render](figures/processor-v1-placement-isometric.png)

### Native T3K Mono placement

![Native KiCad Mono I/O trial with Alpha pots, jacks and J1/J2 sockets](figures/mono-v1-native-placement.png)

[Fit findings and editable drawing](mono-processor-placement-trial.md#mono-io-fit)

### T3K Mono and ST3K Stereo

![Exploded Mono and Stereo stacks showing the panel, I/O board envelope, and shared Processor](figures/t3k-mono-st3k-stereo-early-3d.png)

[Large T3K Mono view](figures/mono-v1-early-3d.png) ·
[Large ST3K Stereo view](figures/stereo-v1-early-3d.png) ·
[Panel design](front-panel-sketch.md) ·
[Mesh and rendering source](figures/render-early-panel-stacks.py)
