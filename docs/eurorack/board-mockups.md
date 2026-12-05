# T3K Eurorack board previews

## Working product stack

The centered bottom-PROG layout routes the ribbon under Seed3 and uses
the same J1/J2/J3 mates (22/14/14 contacts) on Mono and Stereo. Both use an
inboard M2 standoff at X+6.35 / Y40.90 mm. BYP sits at Y105 mm, between
audio at Y91 mm and PROG at Y118 mm.

![Current 8 HP and 10 HP panels with BYP between audio and PROG](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.png)

![Current Mono and Stereo mechanical envelope isometrics](figures/current-stack-isometric.png)

The isometrics use the working mechanical datums and provisional cable
envelope. The [dimensioned plan and seating section](figures/under-seed-stack.svg)
shows the plugged-in Seed3 seating motion with the PROG flange loose.
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) transfers this
layout into KiCad and generates the native assembly views.
[Editable isometric drawing](figures/current-stack-isometric.svg) ·
[Isometric generator](figures/render-current-stack-isometric.py) ·
[Working stack and fit checks](usb-c-adapter.md#shared-mechanical-placement-and-seating)

```sh
python3 docs/eurorack/figures/render-current-stack-isometric.py
rsvg-convert docs/eurorack/figures/current-stack-isometric.svg \
  -o docs/eurorack/figures/current-stack-isometric.png
```

<details>
<summary>Native KiCad previews before the bottom-PROG transfer</summary>

The Dev v1 and Dev v2 images use the PCB sources from merged PRs #162
and #163. The product images show the preceding two-connector routing
proof from #165, the squared Mono encoder from #166, and the board
name, version and writable serial field from #167.
[Dev v1 source PR #162](https://github.com/tahoma/t3k-diy-euro/pull/162) ·
[Dev v2 source PR #163](https://github.com/tahoma/t3k-diy-euro/pull/163) ·
[Product CAD source PR #165](https://github.com/tahoma/t3k-diy-euro/pull/165) ·
[Board markings PR #167](https://github.com/tahoma/t3k-diy-euro/pull/167)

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

These orthographic views show soldermask, silkscreen, lands and holes in the bare views, then the fitted package models in the assembled views. Front and back follow KiCad’s F.Cu and B.Cu faces. The front of each I/O board faces the controls. The back of Processing faces the rack and carries the Seed3. Dev v1 uses leaded passives at eligible dual-land sites, with the front-mounted SOIC-16 display driver. [Dev v1 PCA9531 display circuit](dev-v1-indicators.md#display-circuit-and-assembly)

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
The native proof's connector parts and several I/O semiconductors still require
outer-face solder access.
[Product assembly faces and remaining joints](https://github.com/tahoma/t3k-diy-euro/blob/633429e51a0ec54c8699b8d6c7869851a3b78b64/docs/eurorack/two-board-cv-feasibility.md#product-assembly-faces)

Read the board names and versions on the Processing back and the Mono and
Stereo fronts. Use a fine-tip permanent marker on the light-filled S/N
fields. Mark the I/O boards before installing the faceplates.

The Mono SEL encoder is square at its existing shaft center. The assembled
model shows 0.47 mm nominal clearance to the neighboring pot terminal
with the stock spacer. Confirm that clearance on the fitted board.
[Mono encoder fit in #166](https://github.com/tahoma/t3k-diy-euro/pull/166)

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

The [working product stack](#working-product-stack) shows the proposed
three-body layout and under-Seed path. The renderings below show the
native routing proof with two connector bodies and the earlier PCB outline.

[Native routing proof in mated and exploded views](figures/native-assemblies/native-stack-overview.webp)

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

### Upper-PROG routing proof

[Native short side-exit PROG withdrawal study](figures/native-assemblies/product-prog-stacks.webp)

The compact mockup uses a **72 mm free jacket**, a left-exit male and one
broad service bend above the Processing PCB. The fixed front end turns up
and left. When the Seed3 plug moves 10 mm toward the top, the modeled bend
shifts 5 mm sideways at constant cable length. The 4.4 mm jacket reaches
**37.39 mm** depth with an assumed 8.6 mm centerline bend radius. The
geometric cable screen gives **1.04 mm minimum on Mono** and **2.01 mm on
Stereo** across that optional withdrawal study. With the plug seated, side
clearance is **2.64 mm** on either panel. Check the actual molds, cable
springback and [bench assembly order](usb-c-adapter.md#bench-assembly-order)
with a fitted sample. No matching 72 mm stock lead with verified 17 mm
panel mounts has been found.

The stock 200 mm **MODDIY CO1083** has the 17 mm pattern and a straight
Seed3 plug. Its photo suggests **30.6–34.6 mm** from the face to first flex,
against **28.5 mm** for the assumed front turn and a 0.5 mm rear allowance.
That is a photo-based screen. The stock lead's free length needs
measurement. The 72 mm mockup specifies a parts target rather than
using CO1083's shape. [Stock section and dimensional checks](figures/native-assemblies/prog-stock-co1083.webp) ·
[MODDIY CO1083](https://www.moddiy.com/products/5836/USB-3.1-Type-C-Male-to-Female-Extension-Cable-with-Panel-Mount-20cm.html)

![Native Processing outline plan showing 414 mm² of proposed reclaimed laminate](figures/native-assemblies/prog-short-cutout.webp)

The short side-exit mold and withdrawal sweep stayed behind the Processing
PCB in this trial. Its **8.52 × 12.00 mm** upper edge pocket recovered
**414.2 mm² of 516.4 mm²**, about **80%**. The screen reserved
a 7.7 × 11.0 mm receptacle body and 0.5 mm clearance. The candidate
outline appears only in the PROG renders. Check the sample's front boot,
male mold and free span before changing the native board or routing.
[PROG fit and retention checks](usb-c-adapter.md#cable-retention-and-service-slack) ·
[Packaging #20](https://github.com/tahoma/t3k-diy-euro/issues/20) ·
[PROG #21](https://github.com/tahoma/t3k-diy-euro/issues/21) ·
[Assembled fit #107](https://github.com/tahoma/t3k-diy-euro/issues/107)

[Editable cutout drawing](figures/prog-short-cutout.svg) ·
[Editable stock-cable section](figures/prog-stock-co1083.svg) ·
[Centerline and outline source](figures/prog_cable_route.py) ·
[3D render source](figures/render-native-prog-stackups.py)

```sh
node docs/eurorack/figures/export-native-board-models.mjs /path/to/study-models --short-prog-study
blender --background --factory-startup --python docs/eurorack/figures/render-native-prog-stackups.py \
  -- /path/to/study-models hardware/panel/concept/wide-placement/layout-centers.json /path/to/prog-images
python3 docs/eurorack/figures/publish-native-assembly-previews.py \
  docs/eurorack/figures/native-assemblies /path/to/images /path/to/prog-images
```

</details>

## Faceplates and KiCad projects

The [current front-panel sketches](front-panel-sketch.md) show the 8 HP euT3K,
10 HP euT3Ks, and their PROG and SEL positions. Use the KiCad projects
below for the native transfer in #35.
[Mechanical model sources](../../hardware/eurorack/3d-models/README.md)

- [Standalone Dev v1 KiCad board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb)
- [Processor-mated Dev v2 KiCad board](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb)
- [Shared Processing v1 KiCad board](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
- [euT3K Mono v1 KiCad board](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb)
- [euT3Ks Stereo v1 KiCad board](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb)
