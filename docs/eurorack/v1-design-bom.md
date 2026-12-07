# Eurorack V1 design BOM and cost model

Budget baseline **2026-11-29**, in USD before tax, tariffs, freight, rework,
and test. The DIY budget covers parts and bare PCBs. PCB assembly labor and
assembly services are excluded. Quantities are usable assemblies of a single design: **1, 5, 25,
100, 300, 500, or 1,000**. Per-part, per-build, and batch prices are marked.
The 500 and 1,000 scenarios use published parts breaks where available and
modeled fabrication and parts allowances. Bare PCB order costs are shown separately. The one-unit budget charges the
entire minimum fabrication order to one build. Buying five boards does not
require populating five. For mixed Mono/Stereo runs, pool the Seed3,
shared processor, and factory PROG cable orders. Price each I/O PCB
and art panel separately.

Update this sheet as schematic references, fitted/DNP options, connector families,
counts, footprints and Gerbers settle. Use the [design projects](../../hardware/eurorack/README.md),
[PROG assembly](usb-c-adapter.md#kit-assembly), [component datasheet index](component-datasheets.md),
and [product draft](product-io-draft.md) to reconcile the inputs. The totals
include allowances for planned circuits. They are a planning budget for hand-built
V1 units. Verify fabrication and component prices before purchasing. The board
counts and price breaks are planning scenarios with no minimum production run.
Report any proposed extra fabrication, tooling or setup separately from the
baseline. Show the cash outlay at one and five builds, including order minimums
and special tools, and get owner approval before budgeting it.

The cost tables retain their original grouping of active audio and rack power
with the I/O subtotal. In the current design, rack power and the left AD823
stage sit on the shared Processor. Dev v2 and Stereo carry the right AD823
and right bypass receiver on their I/O board. Mono omits those right-channel
parts. Reallocate the costs by physical PCB and account for the common encoder
bias and optional filter passives when the complete BOM is available.
[Current interface](dev-v1-board-interface.md)

The older through-hole cost basis covers audio and bypass across Dev v2
and its shared Processor. It models two AD823ANZ, two LM2903P and two
4.02 kΩ reference resistors per set, for **$188.41** per single build or
**$723.28** for a five-build order. The SOIC pricing below models the current
amplifier and comparator packages separately. The native Dev v2 circuit
also uses SMT-only resistors, capacitors, bypass and audio clamp diodes,
and FX driver transistors at the corresponding product sites. Update
the full price model from the native BOM after package review.
[Dev v2 draft scope](dev-v2-mated-fixture.md#staged-scope) ·
[Earlier estimate](https://github.com/tahoma/t3k-diy-euro/blob/96eaa65b183b3c80ce7d92f8ea94eb988c61e49d/docs/eurorack/v1-design-bom.md#hardware-budget-per-build-before-prog)

The standalone Dev v1 draft uses one PCB, direct Seed3 USB-C and no J1/J2
mating hardware. The [standalone purchasing BOM](dev-v1-purchasing-bom.md)
tracks the staged one-board inventory from the protected-CV design.

Budget one Ø4 mm insulating spacer, one M2 × 16 screw and one M2 nut
for each Processor-mated assembly. Include four 6 mm insulating M3 feet
and four M3 × 5 mm screws for Dev v2. Select the spacer length against the
fully seated connector gap from the coupon. [Hardware drawings](component-datasheets.md#mated-stack-and-dev-v2-bench-hardware)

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

## Mated SOIC package trial

The consolidated v1 product draft carries one AD823ARZ-R7 on Processing
and one LM2903DR per I/O bypass channel. Dev v2 and Stereo add a
right-channel AD823ARZ-R7. These 1.27 mm-pitch SOIC-8 candidates
follow the earlier leaded circuit trial. The package count is one
amplifier and one comparator per Mono set, or two of each per Dev v2
or Stereo set. Final package counts and layout remain subject to
[ADR 0011's review gates](decisions/0011-single-product-v1-layouts.md#evidence-and-release-gates).

The table isolates those two package changes. Figures are USD per built set
before freight and tax, using published U.S. DigiKey cut-tape breaks checked
2026-12-02. The model uses the next lower published break at each order count.
It carries the AD823ARZ-R7 250-piece and LM2903DR 1,000-piece cut-tape prices
above those quantities. Full reels may shift these figures. Savings use this
document's through-hole budget. The larger cost tables retain that baseline
for comparison and keep their existing bare-PCB and unpublished circuit
allowances. The Dev v1 count and cost basis remain through-hole.
Quote two-face SMT assembly separately if a later production order uses
outsourced assembly. These component and bare-board estimates cover hand
assembly.
[AD823ARZ-R7 cut tape](https://www.digikey.com/en/products/detail/analog-devices-inc/AD823ARZ-R7/620930) ·
[TI LM2903DR cut tape](https://www.digikey.com/en/products/detail/texas-instruments/LM2903DR/276656) ·
[Product package review](product-io-draft.md#package-review)

| Package comparison per built set  |      1 |      5 |     25 |    100 |    300 |    500 |  1,000 |
| --------------------------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| Mono SOIC parts                   |  $9.99 |  $9.99 |  $7.20 |  $6.58 |  $6.46 |  $6.46 |  $6.45 |
| Mono savings over DIP             |  $5.08 |  $5.08 |  $4.66 |  $3.59 |  $3.29 |  $3.04 |  $2.84 |
| Dev v2 or Stereo SOIC parts       | $19.98 | $15.51 | $14.39 | $13.17 | $12.92 | $12.91 | $12.91 |
| Dev v2 or Stereo savings over DIP | $10.16 |  $8.21 |  $6.75 |  $7.18 |  $6.09 |  $5.68 |  $5.68 |

At one and five builds, these ICs cost $9.99 and $49.95 for Mono, or $19.98
and $77.55 for Dev v2 or Stereo. The two exposed-lead footprints use a fine
iron tip, flux, tweezers and solder wick for removal or bridge cleanup.
Test hand assembly and individual IC rework on the Dev v2/Processor pair
before release. Power modules, fitted connectors and panel hardware retain
their through-hole cost basis.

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

### Historical ordinary CV fault-switch cost

The first fine-pitch protection study used six ADG5412F packages for $90.12
in switch ICs. A later study shared one device per unipolar/bipolar pair for
$45.06. A single pair cost $30.04 with separate packages or $15.02 with a
shared package. The standalone Dev v1 inventory excludes those switches.
The leaded candidates have their own qualification and costing.
[Through-hole CV study](through-hole-cv-study.md) ·
[Historical ADG5412FBRUZ-RL7 listing](https://www.digikey.com/en/products/detail/analog-devices-inc/ADG5412FBRUZ-RL7/14562103)

## Standalone Dev v1 partial fitted inventory

These counts come from the current standalone KiCad PCB. They cover the
devices affected by the package, display and control changes.
The mated fixture totals below use a separate design.

| Device                        | Package       | Qty  | PCB references                                      | Purpose                                                                 |
| ----------------------------- | ------------- | ---: | --------------------------------------------------- | ----------------------------------------------------------------------- |
| AD823ANZ                      | DIP-8         | 6    | U20, U21, U2601, U900, U930, U960                   | Audio, shared pot references and six pot-wiper buffers.                 |
| LM2903P                       | DIP-8         | 2    | U3, U5                                              | Left and right bypass gate and toggle processing.                       |
| LM4040BIZ-5.0/NOPB            | TO-92         | 1    | U2600                                               | Shared nominal 5 V shunt reference for the pot supply.                  |
| MCP1700-3302E/TO              | TO-92         | 1    | U1221                                               | Switched 3.3 V rail for the display and its I²C pull-ups.               |
| PCA9531D,118                  | SOIC-16       | 1    | U1230                                               | Shared display driver. Solder directly to the front lands.              |
| Houkem 2521, red common anode | 9-lead THT    | 1    | DS1230                                              | Two-digit display. Confirm exact order suffix and lead fit.             |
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

## Hardware budget per build before PROG

| Configuration                    |       1 |       5 |      25 |     100 |     300 |     500 |  1,000 |
| -------------------------------- | ------: | ------: | ------: | ------: | ------: | ------: | -----: |
| Mated Dev fixture + processor    | $188.41 | $144.66 | $126.00 | $113.79 | $104.95 | $101.86 | $98.88 |
| euT3K Mono hardware set          | $155.16 | $121.73 | $105.14 |  $93.48 |  $86.36 |  $84.27 | $81.23 |
| euT3Ks Stereo hardware set       | $185.23 | $139.88 | $121.88 | $109.97 | $101.26 |  $98.38 | $95.44 |

The Dev v2 estimate assumes Seed3 onboard USB-C and off-board current-limited supplies already
available at the bench. Its budget includes stereo control inventory, bench
isolation hardware, a display on the I/O board, and the common direct-mating I/O
connector pair. Price one stock PROG extender when qualifying the product
arrangement on the bench.
Both product sets include the shared processor, their own circuit PCB and
**separate front art PCB**, a display on the I/O board and a rack ribbon. The stock PROG
assembly is unpriced pending fit. These totals exclude it and the bench options
listed below.
[PROG assembly and qualification](usb-c-adapter.md#kit-assembly) ·
[Existing cable route study](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route)

## Hardware budget per batch before PROG

Batch totals multiply fitted part prices by the batch quantity, then add the
modeled bare-board order amounts. Totals round after aggregation, so multiplying
rounded per-build budgets can give a slightly different total. Each scenario buys
its own processor order.

| Configuration                    |       1 |       5 |        25 |        100 |        300 |        500 |      1,000 |
| -------------------------------- | ------: | ------: | --------: | ---------: | ---------: | ---------: | ---------: |
| Mated Dev fixture + processor    | $188.41 | $723.28 | $3,149.99 | $11,378.56 | $31,484.19 | $50,930.20 | $98,880.26 |
| ↳ Bare PCB orders included       |  $32.00 |  $32.00 |    $75.00 |    $175.00 |    $415.00 |    $655.00 |  $1,255.00 |
| euT3K Mono hardware set          | $155.16 | $608.65 | $2,628.40 |  $9,348.28 | $25,908.41 | $42,136.50 | $81,231.03 |
| ↳ Bare PCB orders included       |  $30.00 |  $30.00 |    $70.00 |    $150.00 |    $340.00 |    $530.00 |  $1,005.00 |
| euT3Ks Stereo hardware set       | $185.23 | $699.38 | $3,046.99 | $10,996.56 | $30,378.19 | $49,190.20 | $95,437.76 |
| ↳ Bare PCB orders included       |  $34.00 |  $34.00 |    $78.00 |    $170.00 |    $395.00 |    $620.00 |  $1,182.50 |

## Assembly subtotals including PCB fabrication

Each subtotal adds the displayed part prices × fitted quantities to its
allocated bare-board share. The share divides the appropriate fabrication order
totals by the number of builds. Parts, board shares and subtotals each round
independently for display. Complete hardware totals use the unrounded subtotals.

| Assembly                                |       1 |      5 |     25 |    100 |    300 |    500 |  1,000 |
| --------------------------------------- | ------: | -----: | -----: | -----: | -----: | -----: | -----: |
| **Shared processor with Seed3 65 MB**   |  $55.59 | $44.89 | $42.14 | $39.39 | $37.39 | $36.36 | $34.34 |
| ↳ Parts                                 |  $43.59 | $42.49 | $40.94 | $38.74 | $36.89 | $35.89 | $33.89 |
| ↳ Bare PCB share                        |  $12.00 |  $2.40 |  $1.20 |  $0.65 |  $0.50 |  $0.47 |  $0.45 |
| **Mated Dev I/O, full bench inventory** | $132.82 | $99.77 | $83.86 | $74.40 | $67.56 | $65.50 | $64.54 |
| ↳ Parts                                 | $112.82 | $95.77 | $82.06 | $73.30 | $66.67 | $64.66 | $63.74 |
| ↳ Bare PCB share                        |  $20.00 |  $4.00 |  $1.80 |  $1.10 |  $0.88 |  $0.84 |  $0.81 |
| **euT3K Mono I/O and art**              |  $99.57 | $76.84 | $63.00 | $54.09 | $48.97 | $47.91 | $46.89 |
| ↳ Parts                                 |  $81.57 | $73.24 | $61.40 | $53.24 | $48.34 | $47.32 | $46.34 |
| ↳ Bare PCB share                        |  $18.00 |  $3.60 |  $1.60 |  $0.85 |  $0.63 |  $0.59 |  $0.56 |
| **euT3Ks Stereo I/O and art**           | $129.64 | $94.99 | $79.74 | $70.58 | $63.87 | $62.02 | $61.10 |
| ↳ Parts                                 | $107.64 | $90.59 | $77.82 | $69.53 | $63.05 | $61.25 | $60.37 |
| ↳ Bare PCB share                        |  $22.00 |  $4.40 |  $1.92 |  $1.05 |  $0.82 |  $0.77 |  $0.74 |

## Design BOM by assembly

The price columns below show USD **per listed item or set**. Multiply each
price by the fitted quantity in the selected design column. At 500 and 1,000,
slash-separated prices follow **Dev / Mono / Stereo** order. A shared price
applies to all three. Distributor breaks use the fitted component order count,
which can exceed the number of builds. Calculations use the listed precision.
Unquoted sets and mechanical allowances carry the 300-build rates. The six pots
and TS jacks carry published retail prices at all tiers. The jack total includes
the separately priced nut. Confirm supply for 3,000–6,000 pots and 5,000–13,000
jacks before relying on those retail prices.

The through-hole baseline uses the AD823ANZ and LM2903P in DIP-8. The Dev Qty
column counts Processor and I/O devices once per mated set.
[Mated SOIC package trial](#mated-soic-package-trial)

### Current product assembly substitutions

These package candidates match the updated native footprints and take
precedence over their leaded equivalents in the costing tables below.
The price totals still use the existing part-group allowances. Check
cut-tape availability and the actual package prices before purchasing.
Keep the Dev v1 bench options in its separate purchasing BOM.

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

### Shared processor

| Part or group                                    | Qty    | Basis                                              |      1 |      5 |     25 |    100 |    300 |    500 |  1,000 |
| ------------------------------------------------ | ------ | -------------------------------------------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| Seed3 65 MB                                      | 1      | Daisy published breaks                             | $34.99 | $34.99 | $34.99 | $33.99 | $32.99 | $31.99 | $29.99 |
| Seed3 socket strips and small passives           | 1 set  | Draft; header height still open                    |  $3.60 |  $3.00 |  $2.35 |  $1.85 |  $1.50 |  $1.50 |  $1.50 |
| J1/J2 connector halves on processor              | 1 pair | Both processor-side halves, one each for J1 and J2 |  $5.00 |  $4.50 |  $3.60 |  $2.90 |  $2.40 |  $2.40 |  $2.40 |

The 65 MB Seed3 is the budgeting configuration. Daisy also publishes 1 MB
pricing at $5 less per module, including $26.99 at 500 and $24.99 at 1,000.
Keep the memory variant subject to
qualified firmware and DSP headroom. Processing R4/R5/R6 for the two dedicated MIDI
contacts on J1 are included in the passive group. The product uses bare VIN and ground
probe pads. The ID filter is DNP. The optional isolated receiver and jack are future I/O parts.
Price the standalone Dev v1 power inlet, probe posts and shunts in its own BOM
when the design is ready to source.
[Daisy direct prices and breaks](https://daisy.audio/products/seed3)

### I/O circuit assemblies and mechanical hardware

The audio and bypass semiconductor and reference resistor rows retain
the leaded pricing basis for the Dev v2, Mono and Stereo cost comparison.
Use the native assignments for purchasing.

| Part or group                                | Basis                                       | Dev qty | Mono qty | Stereo qty |        1 |         5 |        25 |      100 |      300 |                            500 |                          1,000 |
| -------------------------------------------- | ------------------------------------------- | ------: | -------: | ---------: | -------: | --------: | --------: | -------: | -------: | -----------------------------: | -----------------------------: |
| RECOM R-78E5.0-0.5                           | / captured                                  |       1 |        1 |          1 |    $3.76 |     $3.62 |     $3.49 |    $3.38 |    $3.30 |                          $2.95 |                          $2.95 |
| AD823ANZ dual audio op-amp                   | / Mono PDIP                                 |       — |        1 |          — |   $14.67 |    $14.67 | $11.58300 | $9.96220 | $9.55752 |                       $9.31366 |                       $9.11296 |
| AD823ANZ dual audio op-amp                   | / Dev v2 and Stereo PDIP                    |       2 |        — |          2 |   $14.67 | $11.58300 | $10.34540 | $9.96220 | $9.31366 |                       $9.11296 |                       $9.11296 |
| BAT46-TAP small-signal clamps                | / captured                                  |      10 |        5 |         10 |    $0.57 |     $0.35 |     $0.29 |    $0.22 |    $0.18 |       $0.111 / $0.126 / $0.111 |       $0.088 / $0.111 / $0.088 |
| LM2903P comparator                           | / Mono PDIP                                 |       — |        1 |          — |    $0.40 |     $0.40 |  $0.27800 | $0.21380 | $0.19780 |                       $0.18816 |                       $0.18020 |
| LM2903P comparator                           | / Dev v2 and Stereo PDIP                    |       2 |        — |          2 |    $0.40 |  $0.27800 |  $0.22900 | $0.21380 | $0.18816 |                       $0.18020 |                       $0.18020 |
| Yageo MFR-25FBF52-4K02 reference resistor    | / Mono 4.02 kΩ 1% axial                     |       — |        1 |          — | $0.10000 |  $0.10000 |  $0.03480 | $0.02680 | $0.02272 |                       $0.02016 |                       $0.01799 |
| Yageo MFR-25FBF52-4K02 reference resistor    | / Dev v2 and Stereo 4.02 kΩ 1% axial        |       2 |        — |          2 | $0.10000 |  $0.04200 |  $0.03040 | $0.02680 | $0.02016 |                       $0.01799 |                       $0.01799 |
| 2N7000TA gate transistor                     | / captured                                  |       4 |        2 |          4 |    $0.58 |     $0.36 |     $0.26 |    $0.23 |    $0.18 | $0.12494 / $0.17134 / $0.12494 | $0.11324 / $0.12494 / $0.11324 |
| 1N5817 / 1N5819 power protection             | / captured                                  |       3 |        4 |          4 |    $0.72 |     $0.47 |     $0.36 |    $0.28 |    $0.23 |          $0.22 / $0.20 / $0.20 |          $0.22 / $0.18 / $0.18 |
| Audio, bypass, ID and power passives         | / grouped set, Dev                          |       1 |        — |          — |    $6.00 |     $4.90 |     $3.60 |    $2.65 |    $2.25 |                          $2.25 |                          $2.25 |
| Audio, bypass, ID and power passives         | / grouped set, Mono                         |       — |        1 |          — |    $4.25 |     $3.40 |     $2.70 |    $1.85 |    $1.45 |                          $1.45 |                          $1.45 |
| Audio, bypass, ID and power passives         | / grouped set, Stereo                       |       — |        — |          1 |    $6.10 |     $4.95 |     $3.70 |    $2.75 |    $2.30 |                          $2.30 |                          $2.30 |
| Alpha RD901F-40-15F-B10K pots                | / fit-coupon candidate                      |       6 |        6 |          6 |    $1.21 |     $1.21 |     $1.21 |    $1.21 |    $1.21 |                          $1.21 |                          $1.21 |
| Qingpu WQP518MA and matching nut             | / fit-coupon candidate                      |      13 |       10 |         13 |    $0.43 |     $0.43 |     $0.43 |    $0.43 |    $0.43 |                          $0.43 |                          $0.43 |
| Same Sky ACZ11BR2E-20FD1-20CZ-0546           | / fit-coupon candidate                      |       1 |        1 |          1 |    $4.09 |     $3.44 |     $2.90 |    $2.64 |    $2.22 |                       $2.21833 |                          $1.69 |
| Maintained BYP toggle with mounting hardware | / part open                                 |       2 |        1 |          2 |    $3.00 |     $2.70 |     $2.30 |    $1.90 |    $1.70 |                          $1.70 |                          $1.70 |
| D-shaft knobs for six pots and SEL           | / part open                                 |       7 |        7 |          7 |    $0.80 |     $0.75 |     $0.62 |    $0.55 |    $0.50 |                          $0.50 |                          $0.50 |
| Protected pot/CV and buffered SEL.CV cells   | / allowance for 7 channels and SEL presence |       1 |        1 |          1 |    $8.50 |     $7.25 |     $5.70 |    $4.75 |    $3.90 |                          $3.90 |                          $3.90 |
| Two-digit display and driver                 | / allowance; mount on the I/O PCB           |       1 |        1 |          1 |    $6.00 |     $5.25 |     $4.25 |    $3.45 |    $2.95 |                          $2.95 |                          $2.95 |
| FX LED, driver and mounting                  | / allowance per channel                     |       2 |        1 |          2 |    $0.75 |     $0.70 |     $0.55 |    $0.43 |    $0.35 |                          $0.35 |                          $0.35 |
| Dev power inlets, Berg posts and shunts      | / allowance per fixture                     |       1 |        — |          — |    $8.00 |     $6.75 |     $5.20 |    $4.10 |    $3.40 |                          $3.40 |                          $3.40 |
| JP10 16-position ID expansion                | / extra over three-position baseline        |       1 |        — |          — |    $5.00 |     $5.00 |     $4.20 |    $3.70 |    $3.55 |                          $3.25 |                          $3.13 |
| J1/J2 I/O direct-mating halves               | / common provisional pair                   |       1 |        1 |          1 |    $5.00 |     $4.50 |     $3.60 |    $2.90 |    $2.40 |                          $2.40 |                          $2.40 |
| Keyed rack power inlet and ribbon            | / allowance per module                      |       — |        1 |          1 |    $3.25 |     $2.85 |     $2.20 |    $1.75 |    $1.50 |                          $1.50 |                          $1.50 |
| Panel and board-stack hardware               | / allowance per module                      |       — |        1 |          1 |    $3.75 |     $3.20 |     $2.50 |    $1.90 |    $1.55 |                          $1.55 |                          $1.55 |

The bypass reference takes one 4.02 kΩ ±1% resistor per channel. The product
layouts use SMT at these sites and the axial entries above retain the original
cost basis. See the [current package substitutions](#current-product-assembly-substitutions).
The existing 4.7 kΩ resistor stays in the passive allowance after reassignment.

The passive sets include the axial 1% E24 code resistors, the axial 0.1% ID
pull-up and power capacitors. The Dev JP10 expansion adds thirteen axial resistors,
one per additional position, and upgrades the header to 2 × 16.
Its line is an incremental allowance above the initial three rows. The two new
tiers reduce the 300-build allowance by the header price difference between the
published 100-piece break and each new break. The resistor and shunt allowance
stays flat.
[Header price](https://www.digikey.com/en/products/detail/samtec-inc/TSW-116-07-G-D/1101261) ·
[Quantity-one resistor sources](dev-v1-audio-and-id.md#panel-id-shunt)

Dev v2, Mono and Stereo budget one common through-hole J1/J2 direct-mating pair
on the I/O board. The shared processor budget counts its two mating halves
once. Exact connector prices follow the shared footprint and fit decision.
The optional flat-test accessory below has a separate cable example.
[Inter-board connector trial](dev-v1-board-interface.md#compact-product-j1-and-usb-relief-trial)

Board-mounted potentiometers, jack normaling, the bypass toggle package, the compact display and
the stack connector dimensions remain subject to fit and electrical validation.
Keep the display and its driver on the I/O PCB in the baseline estimate.
The display allowance covers the part, driver and ordinary mounting hardware.
The routing proof uses the Houkem two-digit display and a single
PCA9531D SOIC-16 with a local 3.3 V regulator. The decimal points are unused.
For the first fit trial, two `SL-105-TT-11` sockets cost
$1.96 for one set or $8.29 for five sets before freight and tax. Cost the exact
selected parts once the lead fit and J1 clearance are verified. [I/O mount study](front-panel-z-stackup.md#preset-display-on-the-io-pcb) ·
[Socket pricing](https://www.samtec.com/jp/products/sl-105-tt-11)

The encoder fit coupon trials a stock aluminum spacer listed at $0.93 for one
or $4.65 for five before freight and tax. The product hardware line remains an
allowance for standard fasteners and spacers pending fit. [Fit coupon](../../hardware/eurorack/fit-coupon/README.md#parts-per-coupon) ·
[Stock spacer](https://www.aluminumspacers.com/as50-16-6)

The protected controls allowance covers clamps, buffers, references and the
separate SEL.CV insert detector. Its final parts and count follow the validated
cells. The jack count includes the six parameter CV jacks, SEL.CV, all audio I/O
and the populated bypass gate(s).
[Alpha pots](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html) ·
[Qingpu jack and nut](https://www.taydaelectronics.com/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) ·
[Long-bushing encoder](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491)

Active parts and clamps have quantity-one distributor listings.
[AD823ANZ (product audio)](https://www.digikey.com/en/products/detail/analog-devices-inc/AD823ANZ/751153) ·
[LM2903P (product bypass)](https://www.digikey.com/en/products/detail/texas-instruments/LM2903P/372786) ·
[Converter](https://www.digikey.com/en/products/detail/recom-power/R-78E5-0-0-5/2834904) ·
[BAT46](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/BAT46-TAP/4825752) ·
[2N7000](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) ·
[1N5817](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5817-E3-54/1023529) ·
[1N5819](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5819-E3-54/1023527)

The through-hole baseline uses DigiKey USD tube prices for the AD823ANZ and LM2903P,
with quantity-one ordering for both. The price uses the last published
break at or below the fitted order count for each variant. For example,
1,000 Stereo builds require 2,000 of each IC and use the 1,000-piece
prices. Supplier stock, freight and future quotes can change the budget.
[Audio amplifier prices](https://www.digikey.com/en/products/detail/analog-devices-inc/AD823ANZ/751153) ·
[Bypass comparator prices](https://www.digikey.com/en/products/detail/texas-instruments/LM2903P/372786)

At 500 and 1,000 builds, these are the other component pricing assumptions.

- The RECOM converter uses Future Electronics' $2.95 break at 200 pieces.
  Confirm stock and factory-order minimums for the selected lot.
  [RECOM volume listing](https://www.futureelectronics.com/p/electromechanical--power-supplies--dc-dc/r-78e5-0-0-5-recom-7202057)
- BAT46 uses 1,000- or 5,000-piece cut-tape breaks up to 5,000 fitted pieces.
  A 1,000-build Dev or Stereo batch uses one full 10,000-piece ammo pack.
  Confirm availability and lead time. [BAT46 volume listing](https://www.mouser.com/en/ProductDetail/Vishay-Semiconductors/BAT46-TAP?qs=yIvl1B2wDi4iwWjpuELNvA%3D%3D)
- The 2N7000TA uses cut tape for 1,000 fitted pieces, one 2,000-piece box
  for 2,000, and two boxes at the 4,000-piece break for 4,000. The grouped
  power-diode price averages available cut-tape breaks for the captured
  mix of three 1N5817 per Dev, or one 1N5817 plus three 1N5819 per product.
  A 5,500-piece reel of either part exceeds each design's need.
  [2N7000TA breaks](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) ·
  [1N5817 breaks](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5817-E3-54/1023529) ·
  [1N5819 breaks](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5819-E3-54/1023527)
- For 500 encoders, the DigiKey 300-piece break costs less per batch than
  stepping up to 540. At 1,000, Future Electronics lists $1.69 with a
  1,000-piece minimum and a posted 15-week factory lead time. The DigiKey
  alternative of 1,020 encoders at its next break totals $1,983.92 for 1,000
  builds plus 20 spares. [DigiKey encoder breaks](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491) ·
  [Future Electronics encoder volume listing](https://www.futureelectronics.com/p/electromechanical--switches--encoder-switches--rotary-encoder-switches/acz11br2e-20fd1-20cz-0546-same-sky-cui-devices-2076874)

### Stock PROG extender and screws

One stock factory-terminated extender available in single quantities mounts
directly to the product faceplate using catalog fasteners. Price the exact assembly
after the [bottom-PROG fit study](usb-c-adapter.md#under-seed-ribbon-return)
and cable qualification. Include one Würth `970100244` standoff and two
Bossard `1726552` button-head screws when updating the common hardware subtotal. The connector allowances above
still describe the two old logical connector groups. Reprice from the three
exact mating pairs and factory-header sockets selected for the working stack.

## Bare PCB fabrication budgets

Table values are **total order costs per design**, for an economical pooled
fabricator, excluding freight and tax. The one-assembly column assumes a
five-piece fabrication minimum. The same lot therefore funds one or five
builds. Divide a row by the corresponding assembly quantity to recover its
allocated unit cost. The two faceplates have separate cutouts, artwork and
order budgets. The art estimates assume routed outlines, drill/cutouts and
white silkscreen over black mask on 1.6 mm FR-4. A custom aluminum panel
would require a separate quote. Several PCB outlines and all manufacturing
stackups are subject to layout and fit. The 500- and 1,000-build inputs extend each
board's 100-to-300 cost slope. Add the difference between the 300- and
100-piece order costs for each 200 boards beyond 300. Supplier quotes need
the production files. The compact product outline allowances below apply to the
placement study. Reprice the 8 HP Mono, 10 HP Stereo and shared 39 × 113 mm
Processing PCB from their routed files.

| PCB                           | Budget construction                 |      1 |      5 |     25 |     100 |     300 |     500 |   1,000 |
| ----------------------------- | ----------------------------------- | -----: | -----: | -----: | ------: | ------: | ------: | ------: |
| Shared processor              | 28 × 113 mm, 4-layer                | $12.00 | $12.00 | $30.00 |  $65.00 | $150.00 | $235.00 | $447.50 |
| Mated Dev I/O circuit board   | 100 × 130 mm, 2-layer allowance     | $20.00 | $20.00 | $45.00 | $110.00 | $265.00 | $420.00 | $807.50 |
| 6 HP Mono I/O circuit board   | 30 × 113 mm, 2-layer allowance      |  $8.00 |  $8.00 | $20.00 |  $45.00 | $100.00 | $155.00 | $292.50 |
| 6 HP Mono front art           | 30.18 × 128.5 mm, 1.6 mm black FR-4 | $10.00 | $10.00 | $20.00 |  $40.00 |  $90.00 | $140.00 | $265.00 |
| 8 HP Stereo I/O circuit board | 40 × 113 mm, 2-layer allowance      | $10.00 | $10.00 | $23.00 |  $55.00 | $130.00 | $205.00 | $392.50 |
| 8 HP Stereo front art         | 40.34 × 128.5 mm, 1.6 mm black FR-4 | $12.00 | $12.00 | $25.00 |  $50.00 | $115.00 | $180.00 | $342.50 |

The two-layer circuit-board rows above preserve the earlier price
comparison. The current circuit-board plan uses four copper layers.
Refresh those allowances and the affected kit totals from fabrication
quotes before release. The front art blanks have a separate construction.
[Four-layer routing decision](decisions/0010-dual-land-passives-and-four-layer-routing.md)

The product boards exceed the 100 mm dimension of some prototype promotions.
The modeled lot prices carry an allowance for this and for separate artwork.
Treat them as planning estimates until the design files
are quoted. As a cross-check, published OSH Park domestic
prototype rates calculate to **$49.04 per set of three** for the 28 × 113 mm
4-layer processor, and roughly **$30.06 / $40.17 per set of three** for the
Mono / Stereo 2-layer art blanks at their assumed dimensions. Those art
calculations are a price reference; confirm mask/ink, edge treatment, openings
and print limits with the fabricator.
Dedicated panelization, ENIG, controlled impedance or separate domestic
manufacture can change the result.
[JLCPCB prototype pricing scope](https://jlcpcb.com/ads/pcb-prototype) ·
[JLCPCB fabrication quote calculator](https://cart.jlcpcb.com/) ·
[OSH Park published fabrication rates](https://docs.oshpark.com/services/) ·
[Panel print requirements](panel-print-requirements.md)

The earlier display-carrier study assumed a separate $6 bare-board order at
either one or five builds, before freight, mount and interconnect hardware.
The baseline now uses the I/O PCB for the display. Any separate carrier would
need owner review of the full cost and assembly steps before it is budgeted.

## Optional plug-in bench fixtures

The rows below cover separate plug-in fixtures for bench experiments.
Standalone Dev v1 places optional TRS MIDI on its bench PCB. TP1701 accepts a conditioned Select Bus stimulus.

Each row includes one small PCB allocated from its own minimum order, the
named electronics and typical cable or bench lead materials. Testing raw Select
Bus uses both the TRS MIDI/Select Bus receiver and raw conditioner. Test either
source through the shared RX connection by changing the receiver shunt.
These optional fixtures are for one bench or a small group of benches, so
the budget retains the 1- and 5-build scenarios.

| Experiment                     | Board and parts included                                     | 1 build | 5 builds each |
| ------------------------------ | ------------------------------------------------------------ | ------: | ------------: |
| TRS MIDI/Select Bus receiver   | Selector PCB, TRS jack, optocoupler, buffer and keyed cables |  $15–25 |         $8–15 |
| Raw Select Bus bench interface | Protected conditioner PCB and dedicated backplane breakout   |  $12–24 |         $6–13 |

These fixtures use their own receiver and connector hardware.
[MIDI and Select Bus](dev-v1-midi-select-bus.md)

### Optional engineering flat-test accessory

For access between stacked boards during bench work, an optional cabled
fixture can separate the two boards on the bench. It must mate with the common
J1/J2 interface through suitable breakouts or interposers. The direct-mate
breakouts and any adaptation are unpriced. The 1.27 mm FFSD cable examples
below cover the cable materials only. Confirm lengths, wiring and availability
when designing the fixture.

| Representative cable                           | Qty | 1 or 5 sets each |
| ---------------------------------------------- | --: | ---------------: |
| Samtec FFSD-15-D-06.00-01-N, 30 contacts, 6 in |   1 |           $16.41 |
| Samtec FFSD-10-D-04.00-01-N, 20 contacts, 4 in |   1 |           $12.60 |
| Cable pair                                     |     |           $29.01 |

[30-contact cable](https://www.samtec.com/products/ffsd-15-d-06.00-01-n) ·
[20-contact cable](https://www.samtec.com/products/ffsd-10-d-04.00-01-n) ·
[20-contact cable price](https://www.powell.com/powell/en/USD/Products/Wire-and-Cable/Cable-Assemblies/p/FFSD-10-D-04-00-01-N/Samtec/000000001001322094)

## Next costing revision

- Reconcile captured quantities against the KiCad BOM export at each schematic
  milestone. Break the power, passive and conditioning sets into actual part
  numbers once their values, footprints and sources are stable.
- Price the [standalone first-power build](dev-v1-bringup.md) for stock four-slot
  firmware. Track purchased boards and reuse the same Seed3 and, in the later
  mated builds, the same shared Processor where practical. The hardware set
  budgets above include one Seed3 each.
- Quote the exact zipped Gerbers at the seven quantities. Verify prices at 1 and
  5 first, then record breakpoints, artwork, lot minimum, extras, freight and
  lead time beside the dated quote. Revisit the display, final toggle, connector
  pairing, and stock faceplate-mounted PROG extender once fit, connection and
  service access are qualified.
