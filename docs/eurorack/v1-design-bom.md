# Eurorack V1 design BOM and cost model

Budget baseline **2026-11-29**, in USD before tax, tariffs, freight, rework,
and test. The DIY budget covers parts and bare PCBs. PCB assembly labor and
assembly services are excluded. Quantities are usable assemblies of a single design: **1, 5, 25,
100, or 300**. All prices are per populated assembly or per component as marked.
Bare PCB order costs are shown separately. The one-unit budget charges the
entire minimum fabrication order to one build. Buying five boards does not
require populating five. For mixed Mono/Stereo runs, pool the Seed3,
shared processor and USB order and price each I/O PCB and art panel separately.

Update this sheet as schematic references, fitted/DNP options, connector families,
counts, footprints and Gerbers settle. Use the [four design projects](../../hardware/eurorack/README.md),
[USB adapter](usb-c-adapter.md), [component datasheet index](component-datasheets.md),
and [product draft](product-io-draft.md) to reconcile the inputs. The totals
include allowances for planned circuits. They are a planning budget for hand-built
V1 units. Capture separate fabrication, custom harness and assembly quotes before
purchasing. The board counts and price breaks are scenarios; no minimum production
run is assumed.

## Complete hardware budget per build

| Configuration                    |       1 |       5 |      25 |     100 |    300 |
| -------------------------------- | ------: | ------: | ------: | ------: | -----: |
| Dev v1 bench fixture + processor | $181.83 | $137.35 | $118.51 | $105.02 | $96.33 |
| T3K Mono hardware set            | $173.08 | $123.67 | $105.12 |  $92.82 | $84.74 |
| ST3K Stereo hardware set         | $190.86 | $135.58 | $114.51 | $100.77 | $91.84 |

Dev uses the Seed3 onboard USB-C and off-board current-limited supplies already
available at the bench. Its budget includes the stereo control inventory,
bench isolation hardware, and keyed inter-board cables. The separate PROG
subtotal below is the earlier two-board estimate, retained as a placeholder
in the product totals. The
[Dev v1 coupler and stock cable](usb-c-adapter.md#passive-female-to-female-option)
are a separate bench trial. Replace the PROG estimate when a
[preterminated kit assembly](usb-c-adapter.md#kit-assembly) passes qualification
and has a small-quantity quote. The
[ADT-Link route trial](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route)
uses a $4 listed cable, a mechanical clip and mounting hardware as its PROG
parts. The clip mounts on the I/O board. Add its fabrication cost once the
retention and routing are qualified. [Cable sample listing](https://www.adt.link/product/UTT2-MF-13P-Shop.html)
Both product sets include the shared processor, their own circuit PCB and **separate front art PCB**,
their display carrier, the rack ribbon and a PROG assembly. The bench options
below are excluded from these totals.

## Assembly subtotals including PCB fabrication

Each subtotal adds the displayed part prices × fitted quantities to its
allocated bare-board share. The bare-board share divides the appropriate
fabrication order totals by the number of builds, then rounds to cents.
The complete hardware totals add those assembly subtotals.

| Assembly                                                 |       1 |      5 |     25 |    100 |    300 |
| -------------------------------------------------------- | ------: | -----: | -----: | -----: | -----: |
| **Shared processor with Seed3 65 MB**                    |  $55.59 | $44.89 | $42.14 | $39.39 | $37.39 |
| ↳ Parts                                                  |  $43.59 | $42.49 | $40.94 | $38.74 | $36.89 |
| ↳ Bare PCB share                                         |  $12.00 |  $2.40 |  $1.20 |  $0.65 |  $0.50 |
| **Dev v1 I/O, full bench inventory**                     | $126.24 | $92.46 | $76.37 | $65.63 | $58.94 |
| ↳ Parts                                                  | $100.24 | $87.26 | $74.17 | $64.33 | $57.92 |
| ↳ Bare PCB share                                         |  $26.00 |  $5.20 |  $2.20 |  $1.30 |  $1.02 |
| **T3K Mono I/O, art and display carrier**                |  $93.28 | $65.27 | $53.46 | $45.76 | $40.80 |
| ↳ Parts                                                  |  $69.28 | $60.47 | $51.46 | $44.71 | $40.03 |
| ↳ Bare PCB share                                         |  $24.00 |  $4.80 |  $2.00 |  $1.05 |  $0.77 |
| **ST3K Stereo I/O, art and display carrier**             | $111.06 | $77.18 | $62.85 | $53.71 | $47.90 |
| ↳ Parts                                                  |  $83.06 | $71.58 | $60.53 | $52.46 | $46.95 |
| ↳ Bare PCB share                                         |  $28.00 |  $5.60 |  $2.32 |  $1.25 |  $0.95 |
| **PROG USB-C, receptacle carrier and Seed3 plug paddle** |  $24.21 | $13.51 |  $9.52 |  $7.67 |  $6.55 |
| ↳ Parts                                                  |  $12.21 | $11.11 |  $8.72 |  $7.31 |  $6.31 |
| ↳ Bare PCB share                                         |  $12.00 |  $2.40 |  $0.80 |  $0.36 |  $0.24 |

## Design BOM by assembly

The price columns below show USD **per listed item or set**. Multiply each
displayed price by the quantity in the selected design column. Use the
displayed cent values in this planning budget. Distributor listings anchor the one-unit semiconductor estimates.
Intermediate and higher-volume semiconductor cells without an exact applicable
break are blended budget estimates. The six pots and TS jack prices hold their
published retail prices through 300. The jack total includes the separately priced
nut. The two-digit display and custom harness allowances have no supplier quote.

### Shared processor

| Part or group                                    | Qty    | Basis                                              |      1 |      5 |     25 |    100 |    300 |
| ------------------------------------------------ | ------ | -------------------------------------------------- | -----: | -----: | -----: | -----: | -----: |
| Seed3 65 MB                                      | 1      | Daisy published breaks                             | $34.99 | $34.99 | $34.99 | $33.99 | $32.99 |
| Seed3 socket strips, VIN link and small passives | 1 set  | Draft; header height still open                    |  $3.60 |  $3.00 |  $2.35 |  $1.85 |  $1.50 |
| J1/J2 connector halves on processor              | 1 pair | Both processor-side halves, one each for J1 and J2 |  $5.00 |  $4.50 |  $3.60 |  $2.90 |  $2.40 |

The 65 MB Seed3 is the budgeting configuration. Daisy also publishes 1 MB
pricing at $5 less per module at these breaks. Keep the memory variant subject to
qualified firmware and DSP headroom. Core R4/R5/R6 and ordinary components are
included in the passive group. The optional ID filter, MIDI connector and
processor Berg posts are DNP in the product baseline.
[Daisy direct prices and breaks](https://daisy.audio/products/seed3)

### I/O circuit assemblies and mechanical hardware

| Part or group                                  | Basis                                       | Dev qty | Mono qty | Stereo qty |      1 |      5 |     25 |    100 |   300 |
| ---------------------------------------------- | ------------------------------------------- | ------: | -------: | ---------: | -----: | -----: | -----: | -----: | ----: |
| RECOM R-78E5.0-0.5                             | / captured                                  |       1 |        1 |          1 |  $3.76 |  $3.62 |  $3.49 |  $3.38 | $3.30 |
| OPA1652AIDR dual audio op-amp                  | / captured                                  |       2 |        1 |          2 |  $2.64 |  $2.20 |  $1.80 |  $1.53 | $1.35 |
| BAT46-TAP small-signal clamps                  | / captured                                  |      10 |        5 |         10 |  $0.57 |  $0.35 |  $0.29 |  $0.22 | $0.18 |
| LM393BIDR comparator                           | / captured                                  |       2 |        1 |          2 |  $0.24 |  $0.20 |  $0.16 |  $0.14 | $0.12 |
| 2N7000TA gate transistor                       | / captured                                  |       4 |        2 |          4 |  $0.58 |  $0.36 |  $0.26 |  $0.23 | $0.18 |
| 1N5817 / 1N5819 power protection               | / captured                                  |       3 |        4 |          4 |  $0.72 |  $0.47 |  $0.36 |  $0.28 | $0.23 |
| Audio, bypass, ID and power passives           | / grouped set, Dev                          |       1 |        — |          — |  $6.00 |  $4.90 |  $3.60 |  $2.65 | $2.25 |
| Audio, bypass, ID and power passives           | / grouped set, Mono                         |       — |        1 |          — |  $4.25 |  $3.40 |  $2.70 |  $1.85 | $1.45 |
| Audio, bypass, ID and power passives           | / grouped set, Stereo                       |       — |        — |          1 |  $6.10 |  $4.95 |  $3.70 |  $2.75 | $2.30 |
| Alpha RD901F-40-15F-B10K pots                  | / fit-coupon candidate                      |       6 |        6 |          6 |  $1.21 |  $1.21 |  $1.21 |  $1.21 | $1.21 |
| Qingpu WQP518MA and matching nut               | / fit-coupon candidate                      |      13 |       10 |         13 |  $0.43 |  $0.43 |  $0.43 |  $0.43 | $0.43 |
| Same Sky ACZ11BR2E-20FD1-20CZ-0546             | / fit-coupon candidate                      |       1 |        1 |          1 |  $4.09 |  $3.44 |  $2.90 |  $2.64 | $2.22 |
| Maintained BYP toggle with mounting hardware   | / part open                                 |       2 |        1 |          2 |  $3.00 |  $2.70 |  $2.30 |  $1.90 | $1.70 |
| D-shaft knobs for six pots and SEL             | / part open                                 |       7 |        7 |          7 |  $0.80 |  $0.75 |  $0.62 |  $0.55 | $0.50 |
| Protected pot/CV and buffered SEL.CV cells     | / allowance for 7 channels and SEL presence |       1 |        1 |          1 |  $8.50 |  $7.25 |  $5.70 |  $4.75 | $3.90 |
| Two-digit display, driver, filter and mount    | / allowance; carrier PCB priced below       |       1 |        1 |          1 |  $6.00 |  $5.25 |  $4.25 |  $3.45 | $2.95 |
| FX LED, driver and mounting                    | / allowance per channel                     |       2 |        1 |          2 |  $0.75 |  $0.70 |  $0.55 |  $0.43 | $0.35 |
| Dev power inlets, Berg posts and shunts        | / allowance per fixture                     |       1 |        — |          — |  $8.00 |  $6.75 |  $5.20 |  $4.10 | $3.40 |
| JP10 16-position ID expansion                  | / extra over three-position baseline        |       1 |        — |          — |  $5.00 |  $5.00 |  $4.20 |  $3.70 | $3.55 |
| Dev J1/J2 mating ends and both keyed harnesses | / allowance per fixture                     |       1 |        — |          — | $17.00 | $15.00 | $13.00 | $11.00 | $9.75 |
| Product J1/J2 I/O mating halves                | / allowance per pair                        |       — |        1 |          1 |  $5.00 |  $4.50 |  $3.60 |  $2.90 | $2.40 |
| Keyed rack power inlet and ribbon              | / allowance per module                      |       — |        1 |          1 |  $3.25 |  $2.85 |  $2.20 |  $1.75 | $1.50 |
| Panel and board-stack hardware                 | / allowance per module                      |       — |        1 |          1 |  $3.75 |  $3.20 |  $2.50 |  $1.90 | $1.55 |

The passive sets include the original 0.1% ID resistors and power capacitors.
The Dev JP10 expansion adds thirteen 0.1% resistors and upgrades the header
to 2 × 16. Its line is the incremental budget above the original three rows.
[Header price](https://www.digikey.com/en/products/detail/samtec-inc/TSW-116-07-G-D/1101261) ·
[Example precision resistor price](https://www.digikey.com/en/products/detail/panasonic-electronic-components/ERA-6AEB3093V/2025886)

Board-mounted potentiometers, jack normaling, the bypass toggle package, the compact display and
the stack connector dimensions remain subject to fit and electrical validation.
The protected controls allowance covers clamps, buffers, references and the
separate SEL.CV insert detector. Its final parts and count follow the validated
cells. The jack count includes the six parameter CV jacks, SEL.CV, all audio I/O
and the populated bypass gate(s).
[Alpha pots](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html) ·
[Qingpu jack and nut](https://www.taydaelectronics.com/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) ·
[Long-bushing encoder](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491)

Active parts and clamps have quantity-one distributor listings.
[Converter](https://www.digikey.com/en/products/detail/recom-power/R-78E5-0-0-5/2834904) ·
[OPA1652](https://www.digikey.com/en/products/detail/texas-instruments/OPA1652AIDR/2833365) ·
[BAT46](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/BAT46-TAP/4825752) ·
[LM393B](https://www.digikey.com/en/products/detail/texas-instruments/LM393BIDR/11502345) ·
[2N7000](https://www.digikey.com/en/products/detail/onsemi/2N7000TA/976605) ·
[1N5817](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5817-E3-54/1023529) ·
[1N5819](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5819-E3-54/1023527)

### Earlier PROG USB-C cost placeholder

| Part or group                                             | Qty   | Basis                                       |     1 |     5 |    25 |   100 |   300 |
| --------------------------------------------------------- | ----- | ------------------------------------------- | ----: | ----: | ----: | ----: | ----: |
| GCT USB4085-GF-A front USB-C receptacle                   | 1     | Published price breaks                      | $0.91 | $0.91 | $0.72 | $0.66 | $0.61 |
| Seed USB4155-03-C plug and keyed 7-way board header       | 1 set | Component allowance for plug and PCB header | $3.75 | $3.40 | $2.65 | $2.15 | $1.80 |
| Shielded cable, crimp contacts, housing and strain relief | 1     | Hand-built harness materials allowance      | $6.25 | $5.75 | $4.55 | $3.85 | $3.35 |
| Carrier fixture hardware and retainer                     | 1 set | Hardware allowance                          | $1.30 | $1.05 | $0.80 | $0.65 | $0.55 |

The placeholder prices one front receptacle carrier and one Seed3 plug paddle
joined by shielded cable. It covers bare PCBs, shielded cable, keyed housing,
contacts and strain relief. The single-board Dev trial instead uses two GCT
receptacles, currently $0.91 each at quantity one, and one $5.95 Adafruit 6372
cable, for $7.77 before bare-board fabrication and fixture hardware. That
bench trial is separate from the product totals. The
[earlier fit study](front-panel-z-stackup.md#direct-seed3-harness-and-mechanical-only-io-mount)
holds the panel opening centers. [GCT receptacle](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/9859662) ·
[Stock 75 mm cable](https://www.adafruit.com/product/6372) ·
[Seed-end plug](https://www.digikey.com/en/products/detail/gct/USB4155-03-C/14305161) ·
[DF13 header](https://www.digikey.com/en/products/detail/hirose-electric-co-ltd/DF13-7P-1-25DS-25/15997256)

## Bare PCB fabrication budgets

Table values are **total order costs per design**, for an economical pooled
fabricator, excluding freight and tax. The one-assembly column assumes a
five-piece fabrication minimum. The same lot therefore funds one or five
builds. Divide a row by the corresponding assembly quantity to recover its
allocated unit cost. The two faceplates have separate cutouts, artwork and
order budgets. The art estimates assume routed outlines, drill/cutouts and
white silkscreen over black mask on 1.6 mm FR-4. A custom aluminum panel
would require a separate quote. Several PCB outlines and all manufacturing
stackups are subject to layout and fit.

| PCB                            | Budget construction                         |      1 |      5 |     25 |     100 |     300 |
| ------------------------------ | ------------------------------------------- | -----: | -----: | -----: | ------: | ------: |
| Shared processor               | 28 × 113 mm, 4-layer                        | $12.00 | $12.00 | $30.00 |  $65.00 | $150.00 |
| Dev v1 I/O circuit board       | 100 × 130 mm, 2-layer allowance             | $20.00 | $20.00 | $45.00 | $110.00 | $265.00 |
| 6 HP Mono I/O circuit board    | 30 × 113 mm, 2-layer allowance              |  $8.00 |  $8.00 | $20.00 |  $45.00 | $100.00 |
| 6 HP Mono front art            | 30.18 × 128.5 mm, 1.6 mm black FR-4         | $10.00 | $10.00 | $20.00 |  $40.00 |  $90.00 |
| 8 HP Stereo I/O circuit board  | 40 × 113 mm, 2-layer allowance              | $10.00 | $10.00 | $23.00 |  $55.00 | $130.00 |
| 8 HP Stereo front art          | 40.34 × 128.5 mm, 1.6 mm black FR-4         | $12.00 | $12.00 | $25.00 |  $50.00 | $115.00 |
| Front USB-C receptacle carrier | 0.8 mm, 4-layer prototype allowance         |  $6.00 |  $6.00 | $10.00 |  $18.00 |  $36.00 |
| Seed-end USB-C plug paddle     | 0.8 mm nominal, 4-layer prototype allowance |  $6.00 |  $6.00 | $10.00 |  $18.00 |  $36.00 |
| Display carrier                | Compact 0.8 mm, 2-layer allowance           |  $6.00 |  $6.00 | $10.00 |  $20.00 |  $40.00 |

The product boards exceed the 100 mm dimension of some prototype promotions.
The modeled lot prices carry an allowance for this and for separate artwork,
thin USB PCBs, and the display board. These figures are engineering allowances,
not uploaded-Gerber quotes. As a cross-check, published OSH Park domestic
prototype rates calculate to **$49.04 per set of three** for the 28 × 113 mm
4-layer processor, and roughly **$30.06 / $40.17 per set of three** for the
Mono / Stereo 2-layer art blanks at their assumed dimensions. Those art
calculations are a price reference; confirm mask/ink, edge treatment, openings
and print limits with the fabricator. The two USB boards are now routed as four-layer prototypes. Their prices
remain allowances until the board house quotes the actual stack, drill
sizes, edge tolerance and impedance target.
Dedicated panelization, ENIG, controlled impedance or separate domestic
manufacture can change the result.
[JLCPCB prototype pricing scope](https://jlcpcb.com/ads/pcb-prototype) ·
[OSH Park published fabrication rates](https://docs.oshpark.com/services/) ·
[Panel print requirements](panel-print-requirements.md)

## Optional Dev v1 experiments

Each row includes one small PCB allocated from its own minimum order, the
named electronics and typical cable or bench lead materials. Testing raw Select
Bus uses both the TRS MIDI/Select Bus receiver and raw conditioner. Test either
source through the shared RX connection by changing the receiver shunt.

| Experiment                     | Board and parts included                                     | 1 build | 5 builds each |
| ------------------------------ | ------------------------------------------------------------ | ------: | ------------: |
| Analog bypass                  | Template PCB, one DG419LDJ+, passives and harness            |  $24–34 |        $15–23 |
| TRS MIDI/Select Bus receiver   | Selector PCB, TRS jack, optocoupler, buffer and keyed cables |  $15–25 |         $8–15 |
| Raw Select Bus bench interface | Protected conditioner PCB and dedicated backplane breakout   |  $12–24 |         $6–13 |

Add the fitting JST SH header and processor probe posts for bench use as needed.
[Analog bypass](dev-v1-bypass-controls.md) · [MIDI and Select Bus](dev-v1-midi-select-bus.md)

## Next costing revision

- Reconcile captured quantities against the KiCad BOM export at each schematic
  milestone. Break the power, passive and conditioning sets into actual part
  numbers once their values, footprints and sources are stable.
- Keep turn-to-browse four-slot Mono bring-up as the first build. Track purchased
  boards and reuse the same Seed3/shared processor between Dev and Mono during
  R&D. The complete hardware set costs above include one Seed3 each.
- Quote the exact zipped Gerbers at the five quantities. Verify prices at 1 and
  5 first, then record breakpoints, artwork, lot minimum, extras, freight and
  lead time beside the dated quote. Revisit the display, final toggle, connector
  pairing and custom harness once fit and service access are qualified.
