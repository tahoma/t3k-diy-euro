# T3K Eurorack board previews

## Working product stack

The centered bottom-PROG model runs the ribbon under Seed3 and uses
the same J1/J2/J3 mates (22/14/14 contacts) on Mono and Stereo. Both use an
inboard M2 standoff at X+6.35 / Y40.90 mm. BYP sits at Y105 mm, between
audio at Y91 mm and PROG at Y118 mm.

![Current 8 HP and 10 HP panels with BYP between audio and PROG](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.png)

![Current Mono and Stereo mechanical envelope isometrics](figures/current-stack-isometric.png)

**The cable and display in these views are fit models.** The assumed plug
reaches 42.13 mm against a 39.8 mm rigid depth target. The display footprint
has no verified retail source. Check the [sourcing audit](retail-sourcing-audit.md#design-and-supply-findings)
and [PROG fit limits](usb-c-adapter.md#fit-limits-for-the-exact-retail-variants)
before relying on these drawings for hardware selection.
The [dimensioned plan and seating section](figures/under-seed-stack.svg) shows
the plugged-in Seed3 seating motion with the PROG flange loose.
[Editable isometric](figures/current-stack-isometric.svg) ·
[Isometric generator](figures/render-current-stack-isometric.py) ·
[Stack and fit checks](usb-c-adapter.md#shared-mechanical-placement-and-seating)

## Native product placement

![The three native KiCad product floorplans, colored by circuit](figures/product-floorplan.png)

The projected placement groups show the front-panel controls, nearby conditioning
parts, connector bodies, Seed3 sockets and retainer in one coordinate frame. The
Mono and Stereo I/O boards place display and encoder circuitry at the top, CV
parts under their control columns and bypass circuits near the bottom. Processing
puts rack power near J5, left audio near the upper analog mate, and CV receivers
in the remaining area around the two single-row Seed3 socket strips.
[Placement checks and open items](product-placement.md) ·
[Editable floorplan](figures/product-floorplan.svg) ·
[Floorplan generator](figures/render-product-floorplan.py) ·
[Both faces of the three boards](figures/processor-cv-face-map.png) ·
[Editable footprint map](figures/processor-cv-face-map.svg) ·
[Footprint plotter](figures/render-native-footprints.py)

The [#174 routing checkpoint](https://github.com/tahoma/t3k-diy-euro/pull/174)
completed [#36](https://github.com/tahoma/t3k-diy-euro/issues/36) for the
footprints shown here. The KiCad results apply to the routed boards
with zones refilled.

| Board      | Unrouted connections | Physical errors | Schematic mismatches |
| ---------- | -------------------: | --------------: | -------------------: |
| Processing |                    0 |               0 |                    0 |
| Mono       |                    0 |               0 |                    0 |
| Stereo     |                    0 |               0 |                    0 |

The [stencil exporter](../../tools/export_product_stencils.py) checks every
plated via drill against the actual paste flashes. The
[footprint-library audit](product-placement.md#footprint-library-audit) records
the reviewed board-local differences. Panel registration, all 50 mating
contacts and standoff alignment pass. Repeat these checks when a replacement
part changes the geometry. The bottom PROG reliefs remain provisional under
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21). Processing’s
U2803A input runs just 0.515 mm from the edge at the relief.

Jump to the [copper plots](#copper-layers), [board faces](#bare-and-assembled-board-faces),
[isometrics](#assembled-isometric-boards) or [mated stacks](#multi-board-stacks).

## Display fanout and CV feedback

In1.Cu carries AGND and DGND only. NT1 on Processing is the single bond.
In2.Cu carries supply trunks, signal escapes and additional ground fill.
The longest escapes require return-path review even where KiCad reports
continuity. The lengths below sum the straight track segments on In2.Cu
for each named net in the routed layout, excluding vias and zone fill.

| Board      | Signal or branch           | In2.Cu length |
| ---------- | -------------------------- | ------------: |
| Processing | LOW U2806B input           |      64.61 mm |
| Processing | THLD U2802B input          |      60.29 mm |
| Processing | LOW U2806A output          |      56.29 mm |
| Processing | HIGH U2810B output         |      38.92 mm |
| Processing | Buffered SEL.CV            |      42.32 mm |
| Processing | MID ADC                    |      23.25 mm |
| Processing | VOL ADC                    |      26.59 mm |
| Mono       | Attenuated MID             |      36.49 mm |
| Mono       | Attenuated THLD            |      27.44 mm |
| Mono       | Buffered SEL.CV            |      31.48 mm |
| Mono       | Left rack audio output     |      10.56 mm |
| Stereo     | Display segment C          |      42.49 mm |
| Stereo     | Display segment D          |      46.02 mm |
| Stereo     | Display segment F          |      34.41 mm |

**Processing.** The 2.5 V bias source U2902 serves all six protected
receivers. The THLD relay input has 19.76 mm of In2.Cu over In1 AGND
and 37.93 mm over DGND in the routing review. About 24.41 mm of the
HIGH U2810B output on In2.Cu is more than 0.65 mm from AGND. The LOW
receiver shares the west side with the left codec output, where In1
AGND supplies the return when In2 fill is interrupted. The MID feedback
path also crosses a ground-domain boundary. Check rail supervision,
CV settling and audio noise during bypass, encoder and display activity.
Include all 61 SEL.CV positions and transitions in
[#106](https://github.com/tahoma/t3k-diy-euro/issues/106) and
[#128](https://github.com/tahoma/t3k-diy-euro/issues/128).

**Mono.** Seven parallel front traces pass the upper J1 at 0.45 mm
pitch. A digital return follows the display fanout past the pot tabs.
U1230 pin 8 has a local DGND stitch. The left audio output runs within
0.8 mm of connected AGND in the routing review. The longest MID, THLD
and SEL.CV spans more than 0.65 mm from AGND are 7.79, 13.52 and
8.75 mm respectively. Check these paths with the display scanning and
with continuous modulation. Verify the selected display’s pinout and
the new J1 clearance before reusing the fanout.

**Stereo.** Display segments C and D use the west fanout. Parts of
segment F reference AGND. The west SCL run also has In1 AGND beneath
it, and the longest changes in direct DGND projection on SCL and
SDA are 5.70 and 4.73 mm. The local right audio summing segments on
B.Cu cross above In2 DGND with In1 AGND below. Check display traffic,
audio noise on both channels and selector settling with the powered
assembly in [#39](https://github.com/tahoma/t3k-diy-euro/issues/39).

Check the [local power and ground paths](dev-v1-board-interface.md#power-service-and-reference),
[CV split](two-board-cv-feasibility.md#electrical-cut-and-routing-gates)
and [Dev v2 upward mount](dev-v2-mated-fixture.md#upward-processor-mount)
alongside the copper plots below. Powered measurements remain outstanding.

## Copper layers

Each composite shows F.Cu, In1.Cu, In2.Cu, and B.Cu on the same scale and in the same physical front-view orientation. KiCad refills the zones for the plot. The SVGs preserve native copper, drill, and outline geometry, and the images record their PCB hashes.

Ground coverage below is the union of the filled AGND and DGND polygons
divided by the laminate outline area. It excludes discrete tracks and power
pours. Copper clearance around drills, traces and rails, separation between
ground domains, M2 keepouts and removed floating islands all leave visible
gaps. Some areas also lack a zone outline. Mono and Stereo have unassigned
In1 areas above the analog field and around the lower digital controls.
Processing's In1 has a zone outline over 96.5% of the board. Dev v1 uses
In2 mostly for rail distribution with local analog return copper. Dev v2
fills most of In2 using both ground domains around the rails.

| Board      | In1 ground coverage | In2 ground coverage |
| ---------- | ------------------: | ------------------: |
| Dev v1     |               82.6% |                5.8% |
| Dev v2     |               91.6% |               85.5% |
| Processing |               75.2% |               29.1% |
| Mono       |               60.4% |               18.8% |
| Stereo     |               71.5% |               34.1% |

Stereo adds 529.6 mm² of In2 AGND beneath the left and right rear analog
routes. The added pour provides direct reference for 47.25 mm of the west
analog traces and 93.99 mm of the east analog traces evaluated there.
The plane has a 0.65 mm reserve around projected B.Cu digital centerlines.
Four In1 DGND fills add 279.5 mm² across the display, encoder
and lower bypass areas. The upper fills put 21.95 mm of front-layer
display and encoder traces directly over digital ground. KiCad connects
the new pours through existing ground pads. In1 AGND and In2 DGND
retain their filled geometry. Verify the return paths in the remaining open
areas if any of the signal escapes or supply trunks change.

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

These orthographic views show soldermask, silkscreen, lands and holes in the bare views, then the fitted package models in the assembled views. Front and back follow KiCad’s F.Cu and B.Cu faces. The front of each I/O board faces the controls. The back of Processing faces the rack and carries the Seed3. Dev v1 shows leaded passives at eligible dual-land sites and the shared SMT display and SEL.CV parts. [Dev v1 PCA9531 display circuit](dev-v1-indicators.md#display-circuit-and-assembly)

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

The product views show square jack bodies, matching pot angles, compact
vertical toggles and direct-mounted LEDs. SMT assembly is on Processing
F.Cu and I/O B.Cu. Board IDs and serial fields appear on the opposite faces.

The Mono front prints the jack, display, encoder and U1100 outlines.
Its 33 front assembly references include the through-hole positions,
M2 retainer, and two edge probe pads. The rear prints the other 15 probe
IDs and 10 of 12 IC IDs. Locate U1102 and U1105 on B.Fab.

Stereo prints all 38 front through-hole and mechanical references. Its
rear prints all 12 SMT IC IDs and 21 test-point IDs.

Processing prints the through-hole, standoff and probe IDs on the rear.
The SMT face identifies fitted ICs and passives. Use B.SilkS for the
rack-side probe references and the fabrication view for ICs whose silk
has limited room.

### Probe access

Mono exposes attenuated LOW and MID CV at opposite front-face edges
(TP708 and TP710). TP708’s label sits below and to the right of the pad,
clear of the fitted pot housing and washer. TP401 taps the existing
Panel ID route at the top edge. TP706 (attenuated VOL.CV) uses the
front-side space east of J1. TP2 (−12 V) is now just above J2, on a
1.96 mm branch from the existing rail. TP201 (left process command)
uses the space above J3. Check probe access with the faceplate, rack
hardware, and actual probe fitted.

Processing’s rack-side TP203 exposes the Seed3 left codec output at
(101.90, 57.70) mm. TP81 provides a digital ground probe at (113.85,
51.20) mm. Both are bare pads on B.Cu. Check access to the buffered preset ADC,
2.5 V CV reference and rail qualification nodes with the Seed3 and
PROG ribbon fitted.

## Assembled isometric boards

![Dev v1 component and rear isometrics, with the Seed3 and SOIC display driver fitted](figures/native-assemblies/dev-v1-isometric-pair.webp)

| Board                   | Front isometric                                          | Back isometric                                        |
| ----------------------- | -------------------------------------------------------- | ----------------------------------------------------- |
| Dev v1                  | [Front](figures/native-assemblies/dev-v1.webp)           | [Back](figures/native-assemblies/dev-v1-back.webp)    |
| Dev v2                  | [Front](figures/native-assemblies/dev-v2.webp)           | [Back](figures/native-assemblies/dev-v2-back.webp)    |
| Shared Processing v1    | [Front](figures/native-assemblies/processor-mating.webp) | [Back](figures/native-assemblies/processor-seed.webp) |
| 8 HP euT3K Mono I/O     | [Front](figures/native-assemblies/mono-io.webp)          | [Back](figures/native-assemblies/mono-io-back.webp)   |
| 10 HP euT3Ks Stereo I/O | [Front](figures/native-assemblies/stereo-io.webp)        | [Back](figures/native-assemblies/stereo-io-back.webp) |

The fine-pitch parts in the Processing back view are mounted on the
stock Seed3 daughterboard. All Processing SMT footprints are on the
front (mating) side. The optional 10 nF encoder B and push filters
(C61 and C62) use 0603 hand-solder lands on that face. The stencil
omits those lands and the standard assembly leaves them open. The
encoder A filter is available on Dev v1 for timing and detent
qualification in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
Revisit a Processing A filter land if bench results call for it.

The product renders include the four- and eight-lead PhotoMOS packages. The
plotted pin-1 marks sit beside the mounted bodies.
[Processing pin-1 close-up](figures/processor-pin1-closeup.png)

The Dev v2 renders include the four-lead Panasonic AQY212EHAX PhotoMOS
relay at U1105. Its pin-1 recess aligns with the adjacent silkscreen dot.
The current Dev v2 PCB uses fixed SMT resistor and capacitor footprints.
[Dev v2 assembly choices](dev-v2-mated-fixture.md#passive-assembly-choices)

## Multi-board stacks

The [Dev v2 fixture guide](dev-v2-mated-fixture.md#upward-processor-mount)
documents the J1/J2/J3 bench layout. Its
[assembled front](figures/native-assemblies/dev-v2.webp) shows the three
sockets and M2 support used to mate upward with Processing.

![Mono and Stereo stacks with native KiCad geometry, mated and exploded](figures/native-assemblies/native-stack-overview.webp)

| Stack                                   | Mated view                                                 | Opposite view                                                      | Exploded view                                                    |
| --------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- |
| euT3K Mono with Processing and Seed3    | [Rack side](figures/native-assemblies/mono-mated.webp)     | [Controls side](figures/native-assemblies/mono-mated-front.webp)   | [Exploded](figures/native-assemblies/mono-mated-exploded.webp)   |
| euT3Ks Stereo with Processing and Seed3 | [Rack side](figures/native-assemblies/stereo-mated.webp)   | [Controls side](figures/native-assemblies/stereo-mated-front.webp) | [Exploded](figures/native-assemblies/stereo-mated-exploded.webp) |


The native models use J1/J2/J3, the two single-row Seed3 sockets and a nominal 10 mm board
gap. The exploded views separate the boards by 20 mm for inspection. See
the [working product stack](#working-product-stack) for faceplates,
fasteners and the full under-Seed PROG cable envelope.

Render each standalone board directly in KiCad to show the native solder
mask, copper, pads and silkscreen. Blender uses the exported KiCad geometry
for mated and exploded views. Set `KICAD10_3DMODEL_DIR` if the STEP library is
installed outside its standard macOS location.

```sh
node docs/eurorack/figures/render-native-board-faces.mjs --isometric /path/to/images
node docs/eurorack/figures/export-native-board-models.mjs /path/to/models --products
blender --background --factory-startup --python docs/eurorack/figures/render-native-board-assemblies.py \
  -- /path/to/models /path/to/images
python3 docs/eurorack/figures/publish-native-assembly-previews.py \
  docs/eurorack/figures/native-assemblies /path/to/images
```

## Faceplates and KiCad projects

The [current front-panel sketches](front-panel-sketch.md) show the 8 HP euT3K,
10 HP euT3Ks, and their PROG and SEL positions. Use the KiCad projects
below for layout review in #35.
[Mechanical model sources](../../hardware/eurorack/3d-models/README.md)

- [Standalone Dev v1 KiCad board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb)
- [Processor-mated Dev v2 KiCad board](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb)
- [Shared Processing v1 KiCad board](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
- [euT3K Mono v1 KiCad board](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb)
- [euT3Ks Stereo v1 KiCad board](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb)
