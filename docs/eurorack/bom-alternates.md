# Eurorack BOM alternates

Record sourcing substitutes by component class, with exact manufacturer part numbers,
applicable boards or circuit positions, evidence and qualification status. A selection
for the Dev v1 order applies to the listed Dev v1 use. Evaluate suitability for each
new circuit or footprint before carrying a substitute into a product BOM.

Update this register during sourcing reviews and link the applicable datasheet or
mechanical drawing. Check ratings, tolerance, pinout and footprint as applicable. For
precision and protection circuits, check temperature drift and leakage. For mechanical
parts, check the mating dimensions and installed clearances. Supersede a candidate's
status in place when its review is complete.

## Fixed resistors

These parts are selected on the two-board Dev v1 order or its leaded bench set.
Use the order worksheet for the full reference list when a value occurs at several sites.

| Dev v1 use                                  | Original MPN                                       | Order MPN                                          | Match                                                       | Evidence                                                                                                 |
| ------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- | ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| R61, SMT                                    | Yageo `RC0603FR-071KL`                             | Panasonic `ERJ-3EKF1001V`                          | 1 kΩ, ±1%, 0.10 W, 0603                                     | [Panasonic listing](https://www.digikey.com/en/products/detail/panasonic-industry/ERJ-3EKF1001V/198071)  |
| R1112, SMT                                  | Yageo `RC1206FR-071K5L`                            | Yageo `RT1206BRD071K5L`                            | 1.5 kΩ, 1206, 0.25 W. Substitution uses ±0.1% thin film     | [Yageo specification](https://yageogroup.com/component-documentation/download/specsheet/RT1206BRD071K5L) |
| R42, SMT                                    | Yageo `RC1206FR-071K8L`                            | Panasonic `ERJ-8ENF1801V`                          | 1.8 kΩ, ±1%, 1206 thick film                                | [Cut-tape listing](https://www.digikey.com/en/products/result?keywords=P1.80KFCT-ND)                     |
| 2.2 kΩ, SMT                                 | Yageo `RC1206FR-072K2L`                            | Panasonic `ERA-8AEB222V`                           | 2.2 kΩ, 1206, 0.25 W. Substitution uses ±0.1% thin film     | [Panasonic ERA series](https://industrial.panasonic.com/cdbs/www-data/pdf/RDM0000/AOA0000C307.pdf)       |
| R1104, SMT                                  | Yageo `RT1206BRD073K6L`                            | Susumu `RG3216P-3601-B-T5`                         | 3.6 kΩ, ±0.1%, 1206 thin film                               | [Susumu listing](https://www.digikey.com/en/products/detail/susumu/RG3216P-3601-B-T5/1273848)            |
| R305, R1117, R1123, SMT                     | Yageo `RC1206FR-075K1L`                            | Stackpole `RMCF1206FT5K10`                         | 5.1 kΩ, ±1%, 1206 thick film                                | [Stackpole series](https://stackpole-europe.com/specs/SEI-RMCP.pdf)                                      |
| R2910, SMT                                  | Yageo `RT1206BRD07196KL`                           | Susumu `RG3216P-1963-B-T5`                         | 196 kΩ, ±0.1%, 1206 thin film                               | [Cut-tape listing](https://www.digikey.com/en/products/result?keywords=408-RG3216P-1963-B-T5CT-ND)       |
| R3003–R3031, 470 kΩ sites, SMT              | Yageo `RC1206FR-07470KL`                           | Panasonic `ERJ-8ENF4703V`                          | 470 kΩ, ±1%, 1206 thick film                                | [Cut-tape listing](https://www.digikey.com/en/products/result?keywords=P470KFCT-ND)                      |
| R1103, leaded                               | Stackpole `RNF14BAE1K40`                           | TE `YR1B1K4CC`                                     | 1.4 kΩ, ±0.1%, 0.25 W, axial                                | [TE specification](https://www.te.com/en/product-1-1676913-4.html)                                       |
| 300 Ω, 47 kΩ, 93.1 kΩ and 100 kΩ, leaded    | Yageo `MFR-25FBF52-300R`, `-47K`, `-93K1`, `-100K` | Yageo `MFR-25FTE52-300R`, `-47K`, `-93K1`, `-100K` | Same resistance, ±1%, 0.25 W, axial. Different order suffix | [Yageo MFR series](https://yageogroup.com/content/datasheet/asset/file/YAGEO-MFR_DATASHEET)              |
| 1.2 kΩ, 4.7 kΩ, 14.7 kΩ and 28.7 kΩ, leaded | Yageo `MFR-25FBF52-1K2`, `-4K7`, `-14K7`, `-28K7`  | Yageo `MFR-25FRF52-1K2`, `-4K7`, `-14K7`, `-28K7`  | Same resistance, ±1%, 0.25 W, axial. Different order suffix | [Yageo MFR series](https://yageogroup.com/content/datasheet/asset/file/YAGEO-MFR_DATASHEET)              |

## Connectors and shunts

| Dev v1 use             | Original MPN            | Alternate MPN            | Match and status                                                                                                                                                                           | Evidence                                                                                  |
| ---------------------- | ----------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| 1 × 3 jumpers          | Samtec `TSW-103-07-T-S` | Samtec `HTSW-103-07-T-S` | Selected. Same 2.54 mm pitch, tin-plated posts and 5.84 mm mating length. High-temperature housing                                                                                         | [Samtec HTSW](https://www.samtec.com/products/htsw-103-07-t-s)                            |
| J8, JP1223             | Samtec `TSW-103-07-T-D` | Samtec `HTSW-103-07-T-D` | Selected. Same 2 × 3 interface, pitch and mating length. High-temperature housing                                                                                                          | [Samtec HTSW](https://www.samtec.com/products/htsw-103-07-t-d)                            |
| Loose shunts           | Samtec `SNT-100-BK-G`   | Samtec `SNT-100-RD-G`    | Selected. Same two-position 2.54 mm shunt and gold contact plating. Red housing                                                                                                            | [Samtec drawing](https://suddendocs.samtec.com/prints/snt-100-xx-x-x-mkt.pdf)             |
| J3 Seed3 socket strips | Samtec `SSW-120-01-G-S` | Samtec `SSW-120-01-S-S`  | Candidate. Same straight single-row 2.54 mm interface, 8.51 mm body and 2.64 mm tail. Alternate has 30 µin selective gold on contacts and tin on tails. The Dev v1 order uses the original | [Samtec drawing](https://suddendocs.samtec.com/prints/ssw-1xx-xx-xxx-x-xx-xxx-xx-mkt.pdf) |
| J6 service inlet       | JST `B2B-XH-A(LF)(SN)`  | JST `B2B-XH-A`           | Selected catalog designation. JST uses the shorter code in the XH drawing and applies the suffix on the label                                                                              | [JST XH drawing](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)                         |

## Preset displays

DS1230 is on purchasing hold on Dev v1, Dev v2, Mono and Stereo. The CAD
footprint was based on the Houkem 2521 family. Its red common-anode version
has no verified small-quantity retail SKU. Preserve the common-anode PCA9531
driver and qualify the replacement footprint before ordering the display.
The Lite-On requires a local fit trial on both products. Moving J1 by
2.00 mm clears the screened pad-to-housing conflict. A stock raised
socket and a taller window address the viewing-angle constraint.
[Stocked display placement trial](front-panel-z-stackup.md#stocked-display-placement-trial)

| Retail candidate                 | Quantity-one listing                                                        | Footprint and fit notes                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------------------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lite-On `LTD-2601WC`             | DigiKey `160-2244-ND`, $2.34 each and 282 in stock when checked             | First through-hole candidate. Same A–G and digit-anode pin numbers. Leave pin 5 open. New 2.54 × 7.62 mm lead grid and 15.02 × 10 × 6.10 mm body. Check Dev v1 jumper clearance, J1 on both panels and the full viewing angle. [DigiKey](https://www.digikey.com/en/products/detail/liteon/LTD-2601WC/3199017) · [Lite-On drawing](https://www.mouser.com/datasheet/2/239/liteon_LTD-2601WC-1175086.pdf) |
| ARKLED `SN430281N`               | LCSC `C182258`, $0.3857 each when checked                                   | Through-hole, 15 × 10 × 6.1 mm body and 2.54 × 7.40 mm lead grid. Different pin numbering and longer leads. Check stack fit and delivered cost. [LCSC](https://www.lcsc.com/product-detail/C182258.html) · [Drawing](https://datasheet.lcsc.com/datasheet/pdf/7441eacb7b624bf3ab8b339a4d041ac5.pdf?productCode=C182258)                                                                                  |
| Kingbright `ACDA02-41SURKWA-F01` | DigiKey cut tape, $5.04 each when checked                                   | Surface mount. Tie corresponding segment cathodes in the PCB and leave the decimal points open. Direct mounting recesses the emitting face. Evaluate the viewing angle and existing-board assembly before selection. [DigiKey](https://www.digikey.com/en/products/detail/kingbright/ACDA02-41SURKWA-F01/3084667) · [Drawing](https://www.kingbrightusa.com/images/catalog/spec/ACDA02-41SURKWA-F01.pdf) |
| Midas `MDOB064032AV-WI`          | Small lots shown at RS UK and Enrgtech. U.S. delivery for one remains open. | I²C OLED with a catalog socket. Clears J1 in the current drawing screen with leads up and a 1.75 mm body shift. Requires a shared SSD1306 display backend. [Fit and retail evidence](front-panel-z-stackup.md#retail-display-options-after-the-lite-on-check)                                                                                                                                            |

## Sources for the same part

Supplier choices below preserve the specified manufacturer part number. Check live
availability and pack quantity when preparing an order.

| Dev v1 use                     | Exact MPN                   | Sources and sourcing decision                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------------------------ | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| J3, Seed3 socket strips        | Samtec `SSW-120-01-G-S`     | Newark selected. [Newark](https://www.newark.com/samtec/ssw-120-01-g-s/receptacle-2-54mm-single-20way/dp/15P2928) · [Mouser](https://www.mouser.com/en/ProductDetail/Samtec/SSW-120-01-G-S?qs=rU5fayqh%252BE3UumXrNKvvXQ%3D%3D)                                                                                                                                                                                                                      |
| SEL.CV leakage-sensitive clamp | onsemi `FDLL3595`           | Newark cut tape selected. [Newark](https://www.newark.com/onsemi/fdll3595/diode-small-signal-0-2a-sot416/dp/46AC0773) · [DigiKey](https://www.digikey.com/en/products/detail/onsemi/FDLL3595/976507)                                                                                                                                                                                                                                                 |
| U1103, U1105 PhotoMOS relays   | Panasonic `AQY212EH`        | Newark selected. [Newark](https://www.newark.com/panasonic/aqy212eh/mosfet-relay-spst-no-0-55a-60v-th/dp/12AJ6980) · [DigiKey](https://www.digikey.com/en/products/detail/panasonic-industry/AQY212EH/512405)                                                                                                                                                                                                                                        |
| U1101, SEL.CV 2.5 V reference  | TI `LM4040AIZ-2.5/NOPB`     | TME selected. Preserve grade A (±0.1%) and the TO-92 pinout. [TME](https://www.tme.com/us/en-us/details/lm4040aiz-2.5_nopb/reference-voltage-sources-circuits/texas-instruments/) · [Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/LM4040AIZ-2.5-NOPB?qs=QbsRYf82W3Ggji8pDqIALQ%3D%3D)                                                                                                                                           |
| U2903, supervisor              | Microchip `MCP120-460DI/TO` | RS on the order worksheet. Mouser confirmed quantity-one availability. Preserve the D pinout and external pull-up arrangement. [RS](https://us.rs-online.com/product/microchip-technology-inc-/mcp120-460di-to/70388569/) · [Mouser](https://www.mouser.com/en/ProductDetail/Microchip-Technology/MCP120-460DI-TO?qs=sX%2FisSQq3c5mE8%2FADjoG6w%3D%3D) · [Microchip pinout and circuit](https://ww1.microchip.com/downloads/en/DeviceDoc/11184d.pdf) |

## Dev v1 and product package cross-check

- The Processing `MCP120T-460I/TT` is a readily stocked SOT-23 option for the
  Dev v1 `MCP120-460DI/TO` function. Its PCB pin assignment and package differ.
  Mouser already supplies the Dev v1 through-hole part in singles.
  [Processing supervisor](https://www.digikey.com/en/products/detail/microchip-technology/MCP120T-460I-TT/275284)
- The Panasonic SMT `AQY212EHAX` and `AQW212EHAX` counterparts of the Dev v1
  DIP relays are sold in cut tape. Dev v1 can already use the product's
  `FDLL3595` at the relevant clamp sites. The same MiniMELF supply applies
  to both designs. [Single relay](https://www.digikey.com/en/products/detail/panasonic-industry/AQY212EHAX/512407) ·
  [Dual relay](https://www.newark.com/panasonic/aqw212ehax/mosfet-relay-dpst-no-0-5a-5kv/dp/20AM4175) ·
  [MiniMELF clamp](https://www.newark.com/onsemi/fdll3595/diode-small-signal-0-2a-sot416/dp/46AC0773)
- The mated I/O and Dev v1 boards share the same A-grade TO-92 `LM4040AIZ-2.5/NOPB`
  at SEL.CV U1101. The Processing board's unrelated SOT-23 B-grade reference
  has wider initial tolerance. TI lists A-grade SOT-23 `LM4040AIM3-2.5/NOPB`
  and `LM4040AIM3X-2.5/NOPB` as candidates for a shared U1101 change. Mapping,
  leakage and the SEL.CV error budget need review before selection.
  [TI grades and package options](https://www.ti.com/lit/ds/symlink/lm4040-n.pdf)
- R1107 illustrates why the exact SMT package matters. Dev v1 already has
  the stocked 0805 `RG2012P-225-B-T5`. The product R1107 is 1206. Susumu
  `RG3216P-2204-B-T1` is a stocked same-value, ±0.1%, 25 ppm/°C 1206
  candidate for the backordered `RGV3216P-2204-B-T1`. Qualify leakage and
  transfer accuracy in the SEL.CV circuit before selecting it.
  [Dev v1 0805](https://www.digikey.com/en/products/detail/susumu/RG2012P-225-B-T5/7035371) ·
  [1206 candidate](https://www.digikey.com/en/products/detail/susumu/RG3216P-2204-B-T1/7035377)

## Open small-quantity sourcing checks

| Application                 | Open check                                                                                                                                                                                                                                         | Evidence                                                                                                                                                                                                                                                                      |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Mono and Stereo bottom PROG | Select a stock major-distributor assembly and verify the exact geometry on both stacks. The checked DigiKey and Newark parts require changes to the current layout.                                                                                | [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) · [Retail cable evidence](retail-sourcing-audit.md#prog-cable-evidence)                                                                                                                                               |
| Processor mating J1/J2/J3   | All four exact CAD part numbers show single-unit retail stock on Samtec. Validate the complete set at the correct seated height.                                                                                                                   | [Exact stock and price](retail-sourcing-audit.md#j1j2j3-mating-set) · [DWM drawing](https://suddendocs.samtec.com/catalog_english/hdwm.pdf)                                                                                                                                   |
| Mated-stack M2 retention    | The modeled `Bossard 1726552` screw has no stock and a 100-piece minimum at TME. Use the M2 × 5 thread and Ø3.5 × 1.3 mm head envelope to evaluate stock ISO 7380-1 fasteners.                                                                     | [TME listing](https://www.tme.eu/gb/details/b2x5_bn8699/bolts/bossard/1726552/) · [Dimensional candidate](https://www.accu.co.uk/socket-button-screws/155031-SSB-M2-5-A2-BL)                                                                                                  |
| Dev v1 optional leaded set  | The leaded options for R1104, R1107, R1108 and R2910 remain on hold for lack of a confirmed stocked axial part of the required tolerance and fit. The mostly SMT build uses the specified stocked chip parts.                                      | [Dev v1 passive choices](dev-v1-purchasing-bom.md#passive-assembly-choices)                                                                                                                                                                                                   |

See the [Dev v1 purchasing BOM](dev-v1-purchasing-bom.md) and
[per-reference CSV](dev-v1-purchasing-bom.csv) for complementary through-hole and SMT
stuffing choices, including capacitors and diodes. Fit one part per reference. See the
[component datasheet index](component-datasheets.md) for design and fit studies.
