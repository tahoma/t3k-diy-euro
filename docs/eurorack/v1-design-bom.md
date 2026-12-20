# Eurorack V1 design BOM and cost model

Use the [five-board sourcing audit](retail-sourcing-audit.md) and its
[per-reference inventory](retail-sourcing-native-scope.csv) and
[purchasing groups](retail-sourcing-inventory.csv) for the routed designs.
The [alternates register](bom-alternates.md) separates candidate substitutions
from verified sources for the same part.

**Dev v1 remains on hold.** Before ordering any boards, verify the complete
product BOM in prototype quantities, fit the exact display and bottom PROG
assembly on both stacks and reconcile the shared parts on Dev v1.
See the [fabrication sequence](fabrication-waves.md). The current price lines
are partial estimates. A complete kit total needs the outstanding selections
and quotes for the routed outlines.

Compare cash outlay for 1–100 builds and assess supply through 1,000 builds.
Use actual order quantities including minimum packs and quantity breaks.
Record parts and bare board costs in USD, with shipping and taxes separately.
Exclude assembly services and labor. Count a minimum PCB order once even for
one built unit. Pool identical parts across variants. Obtain owner approval
before including extra tooling or custom fabrication.

## Physical assemblies

| Assembly         | Fitted sites | Quote separately                                     |
| ---------------- | -----------: | ---------------------------------------------------- |
| Dev v1           |          584 | One bench board, onboard controls and Seed3          |
| Dev v2           |          243 | Bench I/O, feet and hardware, plus Processing        |
| Processing v1    |          185 | Shared board, Seed3, sockets and rack ribbon         |
| euT3K Mono v1    |          150 | I/O board, 8 HP faceplate and PROG, plus Processing  |
| euT3Ks Stereo v1 |          196 | I/O board, 10 HP faceplate and PROG, plus Processing |

Fitted sites count native component references, excluding DNP and PCB-only
items. Connector halves are counted on their respective boards. Loose parts,
such as knobs, shunts, DIP sockets and mounting hardware, have separate lines.
Use the [Dev v1 purchasing BOM](dev-v1-purchasing-bom.md) to distinguish
first power from full population.

### Standalone Dev v1 DIP socket purchases

The standalone bench fixture uses 27 sockets. The U1701 MIDI and U1720
Select Bus sockets start empty. U20 is the only DIP socket needed for
first power. Solder U1230 directly as an SOIC-16. The DIP ICs and PCB
are priced separately.
[Exact socket parts and distributor prices](dev-v1-purchasing-bom.md#dip-ic-sockets)

| Socket cost in USD        |     1 |      5 |      25 |     100 |       300 |       500 |     1,000 |
| ------------------------- | ----: | -----: | ------: | ------: | --------: | --------: | --------: |
| Per fully prepared board  | $6.52 |  $5.60 |   $4.88 |   $4.67 |     $4.33 |     $4.33 |     $4.28 |
| Full-fixture socket order | $6.52 |    $28 |    $122 |    $467 |    $1,299 |    $2,164 |    $4,277 |

The one-board estimate uses the 2026-12-04 socket rates, carrying 23 DIP-8
sockets at the prior $0.226 rate. At higher volumes the planning table
scales those fixture socket estimates by 27/28 and rounds the
batch total to dollars. Reprice the actual 23-socket line at each order
quantity before purchasing. These amounts exclude shipping and tax.
[DIP-4](https://www.digikey.com/en/products/detail/preci-dip/110-87-304-41-001101/3757251) ·
[DIP-6](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-1?qs=fK8dlpkaUMsQ%252BTzExsKLsw%3D%3D) ·
[DIP-8](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/1-2199298-2/5022039) ·
[DIP-14](https://www.mouser.com/en/c/connectors/ic-component-sockets/?termination+style=Through+Hole&type=DIP+Socket)

### Standalone Dev v1 bare PCB

The [routed KiCad layout](dev-v1-placement.md#bare-board-quote-and-release-review)
uses a 250 × 190 mm outline and four copper layers. The quote specifies
1.6 mm FR-4, 1 oz outer copper, 0.5 oz inner copper and lead-free HASL.
Use the delivered five-board quote and confirm the shop's stack and
drill review before authorizing fabrication.

Populate power, left audio and the stock bench controls first. Include
the full minimum bare-board lot in the one-build cash estimate. Keep the
optional circuits and alternate passive packages identifiable in the final
BOM. [First-power sequence](dev-v1-bringup.md)

## Standalone Dev v1 partial fitted inventory

These counts come from the current standalone KiCad PCB. They cover the
devices affected by the package, display and control changes.
The mated fixture uses a separate I/O inventory.

| Device                        | Package       | Qty  | PCB references                                      | Purpose                                                                 |
| ----------------------------- | ------------- | ---: | --------------------------------------------------- | ----------------------------------------------------------------------- |
| AD823ANZ                      | DIP-8         | 6    | U20, U21, U2601, U900, U930, U960                   | Audio, shared pot references and six pot-wiper buffers.                 |
| LM2903P                       | DIP-8         | 2    | U3, U5                                              | Left and right bypass gate and toggle processing.                       |
| LM4040BIZ-5.0/NOPB            | TO-92         | 1    | U2600                                               | Shared nominal 5 V shunt reference for the pot supply.                  |
| MCP1700-3302E/TO              | TO-92         | 1    | U1221                                               | Switched 3.3 V rail for the display and its I²C pull-ups.               |
| PCA9531D,118                  | SOIC-16       | 1    | U1230                                               | Shared display driver. Solder directly to the front lands.              |
| Preset display, sourcing hold | 9-lead THT    | 1    | DS1230                                              | On hold pending retail availability and fit verification.               |
| 2N3906BU                      | TO-92         | 2    | Q1230, Q1231                                        | Multiplexed display digit switches.                                     |
| AO3400A                       | SOT-23        | 1    | Q1232                                               | Shared complementary digit-select MOSFET.                               |
| SN74LVC1G98DBVR               | SOT-23-6      | 1    | U1107                                               | Shared panel and Seed rail qualification before D26.                    |
| 2.54 mm male 1×3 header       | THT           | 6    | JP900, JP930, JP960, JP972, JP1002, JP1032          | ADC source selection. Provide one removable shunt per header.           |
| 2.54 mm male 1×2 header       | THT           | 7    | JP2701–JP2707                                       | Control split headers. Leave the removable shunts open for first power. |
| 2.54 mm male 1×1 header       | THT           | 17   | TP2700, TP2708–TP2709, TP2711–TP2717, TP2721–TP2727 | Fourteen split signal posts and three analog return posts.              |
| 86.6 kΩ resistor              | Axial or 1206 | 6    | R2731–R2736                                         | Series leg of the parameter split attenuator.                           |
| 20.0 kΩ resistor              | Axial or 1206 | 6    | R2741–R2746                                         | Analog return leg of the parameter split attenuator.                    |

Fit one package per resistor and supply seven removable shunts for the
[CV split headers](dev-v1-control-sections.md#io-and-processing-split-jumpers).

The TRS MIDI optocoupler (U1701, H11L1M), Select Bus receiver (U1720, LM2903P) and I²C accessory
header (J1220, B4B-PH-K-S) are DNP in the baseline. The [purchasing BOM](dev-v1-purchasing-bom.md)
includes the 16-pin J5, Q85 and both 5 V source selectors. Use the actual
bare-board quote when budgeting a complete standalone fixture.
[Dev v1 board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb) ·
[Display and accessory parts](dev-v1-indicators.md) ·
[Ordinary CV bench interface](dev-v1-control-sections.md#protected-conditioning-at-the-bench) ·
[Component datasheets](component-datasheets.md#dev-v1-through-hole-package-correction)

## Design BOM by assembly

### Current product assembly substitutions

Use the native footprint and reference inventory to check these candidates
against the actual assemblies before purchase. Keep package variants on
separate order lines. See the [current fitted quantities and example costs](retail-sourcing-audit.md#cost-sensitivity-at-1100-builds).

| Board      | References         | Package candidate                                   |
| ---------- | ------------------ | --------------------------------------------------- |
| Processing | D80–D83            | Nexperia PMEG4010ER,115, SOD-123W                   |
| Processing | D2900–D2902        | Vishay BAT54W-E3-18, SOD-123                        |
| Mono       | R20                | Yageo RC0805FR-0710KL, 10 kΩ 1%, 0805               |
| Mono       | R33                | Panasonic ERJ-P06F4701V, 4.7 kΩ 1%, 0805 anti-surge |
| Mono       | R24                | Yageo AC1206FR-0722KL, 22 kΩ 1%, 1206               |
| Mono       | D21, D22           | Vishay BAT46W-G3-08, SOD-123                        |
| Mono       | C21                | KEMET C0603C102J5GACTU, 1 nF 50 V C0G, 0603         |
| Mono       | C22                | KEMET C0603C104K5RACTU, 100 nF 50 V X7R, 0603       |
| Mono       | R25                | Yageo RC0603FR-07100KL, 100 kΩ 1%, 0603             |
| Mono       | R26                | Yageo RC0603FR-074K02L, 4.02 kΩ 1%, 0603            |
| Stereo     | D21, D22, D50, D51 | Vishay BAT46W-G3-08, SOD-123                        |
| Stereo     | R26                | Yageo RC0603FR-074K02L, 4.02 kΩ 1%, 0603            |
| Stereo     | D20, D52           | ST BAT46JFILM, SOD-323                              |
| Stereo     | C20                | KEMET C0805C105K5RACTU, 1 µF 50 V X7R, 0805         |
| Stereo     | C211               | KEMET C0805X104K5RACTU, 100 nF 50 V X7R, 0805       |
| Stereo     | C50                | TDK C1608X7R1E105KT000N, 1 µF 25 V X7R, 0603        |
| Stereo     | C212               | Murata GRM188R72A104KA35D, 100 nF 100 V X7R, 0603   |
| Mono       | C20                | TDK C1608X7R1V105K080AC, 1 µF 35 V X7R, 0603        |

Check effective capacitance at operating bias and toggle debounce on C20
and C50. Check rail-drop, surge, heating and USB backfeed for D80–D83.
Check leakage and the gate or rail-sense response where the Schottky
package changes. Follow the current solder-side and connector notes.
[Part drawings and cut-tape listings](component-datasheets.md#product-single-face-assembly-candidates) ·
[Assembly and connector geometry](dev-v1-board-interface.md#product-soldering-faces)

### Shared and front-end parts

Count one Processing board for each assembled Dev v2, Mono or Stereo set.
The following table uses the routed boards and the unit prices recorded in
the sourcing audit. The I/O columns exclude Processing. Prices do not include
tax, shipping, or any unlisted hardware.

| Part                               | Processing | Dev v2 | Mono | Stereo | USD each at one |
| ---------------------------------- | ---------: | -----: | ---: | -----: | --------------: |
| AD823ARZ-R7                        |          1 |      5 |    4 |      5 |           $9.75 |
| LM2903DR                           |          0 |      2 |    1 |      2 |           $0.24 |
| Alpha RD901F-40-15F-B10K           |          0 |      6 |    6 |      6 |           $1.21 |
| Qingpu WQP518MA body, nut separate |          0 |     13 |   10 |     13 |           $0.39 |
| Same Sky ACZ11BR2E-20FD1-20CZ-0546 |          0 |      1 |    1 |      1 |           $4.09 |

The [single-unit Samtec prices](retail-sourcing-audit.md#j1j2j3-mating-set)
total **$21.82** for one set of six connector halves. J1 uses one 22-contact
pair and J2/J3 each use one 14-contact pair. Use the
[physical pad map](product-placement.md#mating-and-panel-registration)
and verify the assembled height and contact engagement on the unpowered coupon.
Allow for the M2 standoff and two screws on each product stack. Verify the
[retention hardware](bom-alternates.md#open-small-quantity-sourcing-checks)
before pricing it. The [Dev v2 fixture](dev-v2-mated-fixture.md#upward-processor-mount)
uses separate bench hardware.

Use one factory-header Seed3 and two single-row sockets on Processing.
Dev v1 carries its own Seed3 with direct USB access. The memory configuration
remains subject to firmware and DSP qualification.
[Daisy pricing](https://daisy.audio/products/seed3) ·
[Seed sockets](component-datasheets.md#factory-seed3-header-sockets)

### Unit price breaks for shared hardware

These are planning inputs in USD from the 2026-11-29 costing sheet. Recheck
stock and prices before ordering. Each row shows the unit price at the named
build count. Use the actual fitted quantity when pricing mixed builds.

| Item                      | 1      | 5      | 25     | 100    | 300    | 500      | 1,000  |
| ------------------------- | -----: | -----: | -----: | -----: | -----: | -------: | -----: |
| Seed3 65 MB               | $34.99 | $34.99 | $34.99 | $33.99 | $32.99 |   $31.99 | $29.99 |
| ACZ11BR2E-20FD1-20CZ-0546 |  $4.09 |  $3.44 |  $2.90 |  $2.64 |  $2.22 | $2.21833 |  $1.69 |
| Alpha pot                 |  $1.21 |  $1.21 |  $1.21 |  $1.21 |  $1.21 |    $1.21 |  $1.21 |
| Qingpu jack with nut      |  $0.43 |  $0.43 |  $0.43 |  $0.43 |  $0.43 |    $0.43 |  $0.43 |

The $1.69 encoder price requires a 1,000-piece order.
[DigiKey encoder breaks](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491) ·
[Future Electronics encoder volume listing](https://www.futureelectronics.com/p/electromechanical--switches--encoder-switches--rotary-encoder-switches/acz11br2e-20fd1-20cz-0546-same-sky-cui-devices-2076874)

### Display and bottom PROG

DS1230 mounts on the I/O PCB with one PCA9531D driver. The current
Houkem footprint has no verified retail part. Reprice the display
and any stock socket after checking [window and J1 clearance](front-panel-z-stackup.md#stocked-display-placement-trial).

Each product needs one factory-terminated extender and its stock mounting
hardware. Verify single-unit stock and fit of the same part in both stacks
under [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) before costing it.
[Bottom PROG installation](usb-c-adapter.md#kit-assembly) ·
[Retail cable evidence](retail-sourcing-audit.md#prog-cable-evidence)

## Bare PCB fabrication budgets

Use separate quotes for each circuit board and faceplate. The product boards
and faceplates still have provisional bottom openings. Verify quote dimensions
against [the active CAD](../../hardware/eurorack/README.md) after the stock
hardware is selected. The following sizes are bounding rectangles in mm.

| PCB                 | Size (mm)      | Construction      | Quote basis                                                               |
| ------------------- | -------------- | ----------------- | ------------------------------------------------------------------------- |
| Dev v1              | 250 × 190      | 4 layers          | [Five-board RFQ](dev-v1-placement.md#bare-board-quote-and-release-review) |
| Dev v2              | 180 × 145      | 4 layers          | Bare I/O board                                                            |
| Processing v1       | 39 × 113       | 4 layers          | Common to all mated builds                                                |
| Mono v1 I/O         | 39.34 × 115.50 | 4 layers          | Separate from faceplate                                                   |
| Mono v1 front art   | 40.34 × 128.50 | 1.6 mm black FR-4 | White legends and covered copper                                          |
| Stereo v1 I/O       | 49.50 × 115.50 | 4 layers          | Separate from faceplate                                                   |
| Stereo v1 front art | 50.50 × 128.50 | 1.6 mm black FR-4 | White legends and covered copper                                          |

Request five-board prices first. Record the full lot cost, minimum quantity,
freight, lead time and CAM findings. Update pricing at 1, 5, 25 and 100 builds
and record useful higher quantity breaks at 300, 500 and 1,000 as available.
Keep the board price open until a quote covers the current outline, layer count
and fabrication options. [Panel print requirements](panel-print-requirements.md)
