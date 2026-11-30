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

The figures below reflect the earlier circuit arrangement, with active audio
and rack power on the I/O boards. The current schematics place rack power and the left AD823ANZ stage on the
shared processor. The mated Dev reference and Stereo fit the right AD823ANZ and right bypass receiver
on their I/O PCB. Mono skips those parts. Account for the common encoder bias and
optional filter passives in the next estimate.
Reconcile part counts, board routing and placement with the
[current interface](dev-v1-board-interface.md) before using these figures for procurement.

The mated Dev figures remain estimates for the Dev v2 starting point. The
[current Dev v2 draft](dev-v2-mated-fixture.md) places two LM2903P PDIP-8
comparators. The cost tables retain the earlier LM393B baseline pending a
complete fixture BOM.
The standalone Dev v1 draft uses one PCB, direct Seed3 USB-C and no J1/J2
mating hardware.

### Standalone Dev v1 PCB allowance

The current placement trial is 220 × 155 mm. Until the stack and manufacturing
files settle, model the bare-board lot by scaling the earlier two-layer
100 × 130 mm mated Dev allowance by area. This isolates the cost of the
outline decision. Use an actual fabricator quote once layer count, drill
slots and tolerances are fixed.

| Trial outline | Amount basis |      1 |      5 |      25 |     100 |     300 |       500 |     1,000 |
| ------------- | ------------ | -----: | -----: | ------: | ------: | ------: | --------: | --------: |
| 200 × 140 mm  | Bare PCB lot | $43.08 | $43.08 |  $96.92 | $236.92 | $570.77 |   $904.62 | $1,739.23 |
| 210 × 150 mm  | Bare PCB lot | $48.46 | $48.46 | $109.04 | $266.54 | $642.12 | $1,017.69 | $1,956.63 |
| 220 × 155 mm  | Bare PCB lot | $52.46 | $52.46 | $118.04 | $288.54 | $695.12 | $1,101.69 | $2,118.13 |

Keep the whole minimum PCB lot in the one-build cash estimate. Populate
power, left audio and the stock bench controls first. Price optional
experiments from their recorded fitting plan, including any remaining
precision parts and connector choices.

### Ordinary CV fault-switch cost

The first protection capture uses six ADG5412F packages. At the listed cut-tape
price it adds $90.12 in these ICs for one fully populated board. The current
draft shares one package per unipolar/bipolar pair and brings that to $45.06. Starting with one
pair costs $30.04 with separate packages or $15.02 with a shared package.
These figures cover the protection switches, with other components and
fabrication priced separately. Compare package sharing for cost and hand
assembly against common-package fault behavior in #109.
[ADG5412FBRUZ-RL7 cut-tape listing](https://www.digikey.com/en/products/detail/analog-devices-inc/ADG5412FBRUZ-RL7/14562103)

## Standalone Dev v1 package update

The standalone Dev v1 draft uses two LM2903P bypass comparators, an onboard
Houkem 2521 display with an MCP23017-E/SP and P82B96P, and one optional
B4B-PH-K-S I²C accessory port. Its controls and test points are on the same
board. The previous section breakout harnesses and external display are
absent from this build. Price the actual standalone board, including the
new CV protection stages, after #15/#16 select those parts. The mated
reference and product tables below are separate cost studies.

[Dev v1 display and accessory parts](dev-v1-indicators.md) ·
[Component datasheets](component-datasheets.md#dev-v1-through-hole-package-correction)

## Hardware budget per build before PROG

| Configuration                    |       1 |       5 |      25 |     100 |     300 |    500 |  1,000 |
| -------------------------------- | ------: | ------: | ------: | ------: | ------: | -----: | -----: |
| Mated Dev fixture + processor    | $163.83 | $125.65 | $108.71 |  $96.72 |  $88.84 | $86.06 | $83.08 |
| T3K Mono hardware set            | $155.16 | $121.73 | $105.14 |  $93.48 |  $86.36 | $84.27 | $81.23 |
| ST3K Stereo hardware set         | $185.23 | $139.88 | $121.88 | $109.97 | $101.26 | $98.38 | $95.44 |

The mated reference uses the Seed3 onboard USB-C and off-board current-limited supplies already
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
| Mated Dev fixture + processor    | $163.83 | $628.25 | $2,717.75 |  $9,672.00 | $26,653.00 | $43,029.64 | $83,079.14 |
| ↳ Bare PCB orders included       |  $32.00 |  $32.00 |    $75.00 |    $175.00 |    $415.00 |    $655.00 |  $1,255.00 |
| T3K Mono hardware set            | $155.16 | $608.65 | $2,628.40 |  $9,348.28 | $25,908.41 | $42,136.50 | $81,231.03 |
| ↳ Bare PCB orders included       |  $30.00 |  $30.00 |    $70.00 |    $150.00 |    $340.00 |    $530.00 |  $1,005.00 |
| ST3K Stereo hardware set         | $185.23 | $699.38 | $3,046.99 | $10,996.56 | $30,378.19 | $49,190.20 | $95,437.76 |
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
| **Mated Dev I/O, full bench inventory** | $108.24 | $80.76 | $66.57 | $57.33 | $51.45 | $49.70 | $48.74 |
| ↳ Parts                                 |  $88.24 | $76.76 | $64.77 | $56.23 | $50.57 | $48.86 | $47.93 |
| ↳ Bare PCB share                        |  $20.00 |  $4.00 |  $1.80 |  $1.10 |  $0.88 |  $0.84 |  $0.81 |
| **T3K Mono I/O and art**                |  $99.57 | $76.84 | $63.00 | $54.09 | $48.97 | $47.91 | $46.89 |
| ↳ Parts                                 |  $81.57 | $73.24 | $61.40 | $53.24 | $48.34 | $47.32 | $46.34 |
| ↳ Bare PCB share                        |  $18.00 |  $3.60 |  $1.60 |  $0.85 |  $0.63 |  $0.59 |  $0.56 |
| **ST3K Stereo I/O and art**             | $129.64 | $94.99 | $79.74 | $70.58 | $63.87 | $62.02 | $61.10 |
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

The prior mated Dev configuration budgets the OPA1652 and LM393B SOIC parts. The Mono and Stereo budgets
carry the Analog Devices AD823ANZ audio amplifier and TI LM2903P bypass
comparator in PDIP-8. Bench qualification of the product circuits remains open.
[Product package review](product-io-draft.md#through-hole-package-review)

### Shared processor

| Part or group                                    | Qty    | Basis                                              |      1 |      5 |     25 |    100 |    300 |    500 |  1,000 |
| ------------------------------------------------ | ------ | -------------------------------------------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| Seed3 65 MB                                      | 1      | Daisy published breaks                             | $34.99 | $34.99 | $34.99 | $33.99 | $32.99 | $31.99 | $29.99 |
| Seed3 socket strips and small passives           | 1 set  | Draft; header height still open                    |  $3.60 |  $3.00 |  $2.35 |  $1.85 |  $1.50 |  $1.50 |  $1.50 |
| J1/J2 connector halves on processor              | 1 pair | Both processor-side halves, one each for J1 and J2 |  $5.00 |  $4.50 |  $3.60 |  $2.90 |  $2.40 |  $2.40 |  $2.40 |

The 65 MB Seed3 is the budgeting configuration. Daisy also publishes 1 MB
pricing at $5 less per module, including $26.99 at 500 and $24.99 at 1,000.
Keep the memory variant subject to
qualified firmware and DSP headroom. Core R4/R5/R6 and ordinary components are
included in the passive group. The product uses bare VIN and ground probe pads.
The optional ID filter and MIDI connector are DNP in the product baseline.
Price the standalone Dev v1 power inlet, probe posts and shunts in its own BOM
when the design is ready to source.
[Daisy direct prices and breaks](https://daisy.audio/products/seed3)

### I/O circuit assemblies and mechanical hardware

| Part or group                                | Basis                                       | Dev qty | Mono qty | Stereo qty |        1 |         5 |        25 |      100 |      300 |                            500 |                          1,000 |
| -------------------------------------------- | ------------------------------------------- | ------: | -------: | ---------: | -------: | --------: | --------: | -------: | -------: | -----------------------------: | -----------------------------: |
| RECOM R-78E5.0-0.5                           | / captured                                  |       1 |        1 |          1 |    $3.76 |     $3.62 |     $3.49 |    $3.38 |    $3.30 |                          $2.95 |                          $2.95 |
| OPA1652AIDR dual audio op-amp                | / Mated Dev SOIC                            |       2 |        — |          — |    $2.64 |     $2.20 |     $1.80 |    $1.53 |    $1.35 |                          $1.31 |                          $1.31 |
| AD823ANZ dual audio op-amp                   | / Mono PDIP                                 |       — |        1 |          — |   $14.67 |    $14.67 | $11.58300 | $9.96220 | $9.55752 |                       $9.31366 |                       $9.11296 |
| AD823ANZ dual audio op-amp                   | / Stereo PDIP                               |       — |        — |          2 |   $14.67 | $11.58300 | $10.34540 | $9.96220 | $9.31366 |                       $9.11296 |                       $9.11296 |
| BAT46-TAP small-signal clamps                | / captured                                  |      10 |        5 |         10 |    $0.57 |     $0.35 |     $0.29 |    $0.22 |    $0.18 |       $0.111 / $0.126 / $0.111 |       $0.088 / $0.111 / $0.088 |
| LM393BIDR comparator                         | / Mated Dev SOIC                            |       2 |        — |          — |    $0.24 |     $0.20 |     $0.16 |    $0.14 |    $0.12 |                       $0.10059 |                       $0.10059 |
| LM2903P comparator                           | / Mono PDIP                                 |       — |        1 |          — |    $0.40 |     $0.40 |  $0.27800 | $0.21380 | $0.19780 |                       $0.18816 |                       $0.18020 |
| LM2903P comparator                           | / Stereo PDIP                               |       — |        — |          2 |    $0.40 |  $0.27800 |  $0.22900 | $0.21380 | $0.18816 |                       $0.18020 |                       $0.18020 |
| Yageo MFR-25FBF52-4K02 reference resistor    | / Mono 4.02 kΩ 1% axial                     |       — |        1 |          — | $0.10000 |  $0.10000 |  $0.03480 | $0.02680 | $0.02272 |                       $0.02016 |                       $0.01799 |
| Yageo MFR-25FBF52-4K02 reference resistor    | / Stereo 4.02 kΩ 1% axial                   |       — |        — |          2 | $0.10000 |  $0.04200 |  $0.03040 | $0.02680 | $0.02016 |                       $0.01799 |                       $0.01799 |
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

The product bypass reference adds one 4.02 kΩ ±1% axial resistor per channel.
The existing 4.7 kΩ resistor stays in the passive allowance after reassignment.
[4.02 kΩ volume listing](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-4K02/13143)

The passive sets include the axial 1% E24 code resistors, the axial 0.1% ID
pull-up and power capacitors. The Dev JP10 expansion adds thirteen axial resistors,
one per additional position, and upgrades the header to 2 × 16.
Its line is an incremental allowance above the initial three rows. The two new
tiers reduce the 300-build allowance by the header price difference between the
published 100-piece break and each new break. The resistor and shunt allowance
stays flat.
[Header price](https://www.digikey.com/en/products/detail/samtec-inc/TSW-116-07-G-D/1101261) ·
[Quantity-one resistor sources](dev-v1-audio-and-id.md#panel-id-shunt)

The mated Dev reference, Mono and Stereo budget one common through-hole J1/J2 direct-mating pair
on the I/O board. The shared processor budget counts its two mating halves
once. Exact connector prices follow the shared footprint and fit decision.
The optional flat-test accessory below has a separate cable example.
[Inter-board connector trial](dev-v1-board-interface.md#compact-product-j1-and-usb-relief-trial)

Board-mounted potentiometers, jack normaling, the bypass toggle package, the compact display and
the stack connector dimensions remain subject to fit and electrical validation.
Keep the display and its driver on the I/O PCB in the baseline estimate.
The display allowance covers the part, driver and ordinary mounting hardware.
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
[OPA1652](https://www.digikey.com/en/products/detail/texas-instruments/OPA1652AIDR/2833365) ·
[BAT46](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/BAT46-TAP/4825752) ·
[LM393B](https://www.digikey.com/en/products/detail/texas-instruments/LM393BIDR/11502345) ·
[2N7000](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) ·
[1N5817](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5817-E3-54/1023529) ·
[1N5819](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5819-E3-54/1023527)

Mono and Stereo use DigiKey USD tube prices for the AD823ANZ and LM2903P,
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
- The mated Dev OPA1652 and LM393B use cut tape at the fitted count's applicable break.
  A full 2,500-piece reel costs more per batch at these fitted counts.
  [OPA1652 volume listing](https://www.mouser.com/en/ProductDetail/Texas-Instruments/OPA1652AIDR?qs=3jfYfyvUSwCn1BQIxNPzZA%3D%3D) ·
  [LM393B volume listing](https://www.digikey.com/en/products/detail/texas-instruments/LM393BIDR/11502345?s=N4Ig7CBcoIYE5QIwA5EGYA0IYBcmZAAcBLKATgBYA2AJirGQF9Gg)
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

One factory-terminated extender mounts directly to the product faceplate using
stock fasteners. Price the exact assembly after the [direct faceplate fit study](usb-c-adapter.md#direct-faceplate-fit-study)
and cable qualification. The earlier retainer, ribbon cable and mount allowances
have been removed. No additional PCB or fabricated retainer is included.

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
the production files.

| PCB                           | Budget construction                 |      1 |      5 |     25 |     100 |     300 |     500 |   1,000 |
| ----------------------------- | ----------------------------------- | -----: | -----: | -----: | ------: | ------: | ------: | ------: |
| Shared processor              | 28 × 113 mm, 4-layer                | $12.00 | $12.00 | $30.00 |  $65.00 | $150.00 | $235.00 | $447.50 |
| Mated Dev I/O circuit board   | 100 × 130 mm, 2-layer allowance     | $20.00 | $20.00 | $45.00 | $110.00 | $265.00 | $420.00 | $807.50 |
| 6 HP Mono I/O circuit board   | 30 × 113 mm, 2-layer allowance      |  $8.00 |  $8.00 | $20.00 |  $45.00 | $100.00 | $155.00 | $292.50 |
| 6 HP Mono front art           | 30.18 × 128.5 mm, 1.6 mm black FR-4 | $10.00 | $10.00 | $20.00 |  $40.00 |  $90.00 | $140.00 | $265.00 |
| 8 HP Stereo I/O circuit board | 40 × 113 mm, 2-layer allowance      | $10.00 | $10.00 | $23.00 |  $55.00 | $130.00 | $205.00 | $392.50 |
| 8 HP Stereo front art         | 40.34 × 128.5 mm, 1.6 mm black FR-4 | $12.00 | $12.00 | $25.00 |  $50.00 | $115.00 | $180.00 | $342.50 |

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

## Earlier mated fixture experiments

The rows below are historical accessory options for the mated reference.
Standalone Dev v1 integrates the optional circuits and uses its one bench PCB.

Each row includes one small PCB allocated from its own minimum order, the
named electronics and typical cable or bench lead materials. Testing raw Select
Bus uses both the TRS MIDI/Select Bus receiver and raw conditioner. Test either
source through the shared RX connection by changing the receiver shunt.
These optional fixtures are for one bench or a small group of benches, so
the budget retains the 1- and 5-build scenarios.

| Experiment                     | Board and parts included                                     | 1 build | 5 builds each |
| ------------------------------ | ------------------------------------------------------------ | ------: | ------------: |
| Analog bypass                  | Template PCB, one DG419LDJ+, passives and harness            |  $24–34 |        $15–23 |
| TRS MIDI/Select Bus receiver   | Selector PCB, TRS jack, optocoupler, buffer and keyed cables |  $15–25 |         $8–15 |
| Raw Select Bus bench interface | Protected conditioner PCB and dedicated backplane breakout   |  $12–24 |         $6–13 |

Fit the corresponding JST SH header and Dev v1 probe posts for bench use as needed.
[Analog bypass](dev-v1-bypass-controls.md) · [MIDI and Select Bus](dev-v1-midi-select-bus.md)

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
- Keep turn-to-browse four-slot Mono bring-up as the first build. Track purchased
  boards and reuse the same Seed3/shared processor between Dev and Mono during
  R&D. The complete hardware set costs above include one Seed3 each.
- Quote the exact zipped Gerbers at the seven quantities. Verify prices at 1 and
  5 first, then record breakpoints, artwork, lot minimum, extras, freight and
  lead time beside the dated quote. Revisit the display, final toggle, connector
  pairing, and stock faceplate-mounted PROG extender once fit, connection and
  service access are qualified.
