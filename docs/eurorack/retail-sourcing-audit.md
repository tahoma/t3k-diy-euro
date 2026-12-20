# Retail sourcing audit for the five circuit boards

Audited December 19–20, 2026. The [native inventory](retail-sourcing-native-scope.csv)
records every footprint in the Dev v1 quote board at `3aaff1c` and the Dev v2,
Processing v1, Mono v1 and Stereo v1 boards at `d5839c6`. The [purchasing inventory](retail-sourcing-inventory.csv)
maps the fitted positions to order codes, candidates or open selections and adds the
known loose hardware. It records the source, published stock, pack minimum and unit
price where available. The Dev v1 rows use the mostly-SMT stuffing worksheet for the
quoted board, including its current through-hole ICs. The revised SMT allowance is
recorded in [#108](https://github.com/tahoma/t3k-diy-euro/issues/108).

| Physical PCB  | Fitted purchase sites | Optional DNP | PCB-only footprints |
| ------------- | --------------------: | -----------: | ------------------: |
| Dev v1        |                   584 |           42 |                   5 |
| Dev v2        |                   243 |            0 |                  32 |
| Processing v1 |                   185 |            4 |                   8 |
| Mono v1       |                   150 |            0 |                  18 |
| Stereo v1     |                   196 |            0 |                  22 |

Each quantity scenario is one standalone Dev v1 build or one of the three
I/O board variants plus its own Processing v1. Counts include the known parts
needed off the board, such as the two socket strips counted at one Seed3 footprint.
Test pads, net ties, mounting holes and the intentionally unstuffed positions are
kept out of the default order. Exact alternates and special hardware are discussed
in the [BOM alternates register](bom-alternates.md). See the board dimensions and quote inputs
in the [fabrication and BOM model](v1-design-bom.md).

Stock is published inventory or a distributor page snapshot. Amounts and regional
availability can change before checkout. Stock in two distributor listings can be
the same warehouse. The 1,000-build column compares single-source evidence with
the largest single build variant, including its Processor. It also adds known demand
from other positions that use the same SKU in that variant. Candidate demand is a
screen of shared supply. Final acceptance requires an exact part with approved
ratings and dimensional fit.

## Product buildability before Dev v1 fabrication

The product inventory has 146 purchasing groups. Of these, 57 still lack
an exact MPN, 44 record an unapproved catalog candidate and five record
a CAD candidate. Bind the open fixed passives to parts by circuit-required
tolerance, drift, voltage, bias and footprint. Confirm the rated active
parts and record quantity-one and five-build availability for each line
through established distributors. Compare cost through 100 builds and
verify a supply path through 1,000. Select the product display, PROG
assembly and mating hardware using the actual drawings and assembled
geometry. Record each part reference and exact order code for Processing,
Mono and Stereo, then check the Dev v1 and Dev v2 equivalents against
those circuits. Generate the revised Dev v1 purchasing and fabrication
files after that review. [Wave prerequisites](fabrication-waves.md#before-the-first-fabrication-wave) ·
[Design #108](https://github.com/tahoma/t3k-diy-euro/issues/108)

## Design and supply findings

| Finding                         | Small-lot result                                                                                                                                                                                               | At 1,000 builds                                                                                                                                                                                                                     | Impact                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| DS1230 display                  | The stocked Lite-On needs a shifted J1, a raised seat and a taller window on both panels.                                                                                                                      | Confirm supply for the exact display and socket through distributor channels.                                                                                                                                                       | Dev v1, Dev v2, Mono and Stereo. Retain PCA9531. [Stocked display placement trial](front-panel-z-stackup.md#stocked-display-placement-trial)                                                                                                                                                                                                                                                                                             |
| Bottom PROG                     | Stock assemblies are available at DigiKey, Mouser and Newark. The checked parts require different stack geometry.                                                                                              | Select and fit an exact major-distributor part before committing the boards.                                                                                                                                                        | Mono and Stereo and the Processing edge relief. [Retail fit screen](#prog-cable-evidence) · [#21](https://github.com/tahoma/t3k-diy-euro/issues/21)                                                                                                                                                                                                                                                                                      |
| J1/J2/J3                        | Samtec publishes stock and quantity-one pricing for all four exact part numbers. One complete six-piece set is $21.82 before freight and tax.                                                                  | Immediate stock supports up to 77 complete sets given two 14-pin male headers per module. Confirm replenishment before scaling.                                                                                                     | Dev v2, Mono, Stereo and Processing. Use the existing through-hole stack and verify mating on the coupon. [Exact stock and price](#j1j2j3-mating-set)                                                                                                                                                                                                                                                                                    |
| Seed3 and sockets               | Daisy 65 MB official store was between lots, with ordinary quantity-one retail pricing. The exact Samtec socket is orderable in singles.                                                                       | One module and two strips per system. A socket snapshot showed 2,666, sufficient for one 1,000-build run. Daisy listed replenishment but no confirmed allocation.                                                                   | Dev v1 and all Processing-equipped systems. [Daisy](https://daisy.audio/products/seed3) · [Exact socket](https://www.mouser.com/en/ProductDetail/Samtec/SSW-120-01-G-S?qs=rU5fayqh%252BE3UumXrNKvvXQ%3D%3D)                                                                                                                                                                                                                              |
| Pots, jack bodies and nuts      | Exact Alpha and Qingpu parts available in singles. The Dev v1 top-entry Same Sky detection jack is also stocked. Qingpu body and nut are separate lines.                                                       | 6,000 Alpha pots vs 4,017 shown. Up to 13,000 Qingpu bodies vs 9,613 shown. Only 25 matching nuts shown and 10,000 forecast. Dev v1 alone needs 8,000 detection jacks, with 424 and a 13-week standard lead in the checked listing. | All I/O panels and Dev v1. Supports a few builds today, subject to actual nut stock. [Alpha](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html) · [Qingpu](https://www.taydaelectronics.com/hardware-tools/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) · [Same Sky](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SJ3-35053D/24627973)                        |
| Knobs, toggles, retainer screws | Final production knob set needs an exact choice. Both compact and bench toggles have quantity-one retail sources. Bossard M2 screw listed 0 stock and MOQ 100. Stock standard screw fit and shipment are open. | Exact bench and product toggles each need up to 2,000. The product toggle listing showed 122 and a 12-week factory estimate.                                                                                                        | Panel fit, push travel and rear clearance are selection requirements. [Product toggle](https://www.mouser.com/en/ProductDetail/E-Switch/200MSP1T1B1M2RE?qs=f57gQzlyLipwCHIvgSYEUQ%3D%3D) · [Bossard](https://www.tme.eu/gb/details/b2x5_bn8699/bolts/bossard/1726552/)                                                                                                                                                                   |
| AD823ARZ-R7                     | Catalog cut tape is $9.75 at one. The tube `AD823ARZ` is the same device and package option.                                                                                                                   | 5,000 for Mono, 6,000 for Stereo or Dev v2. One DigiKey snapshot showed 6,207, but other snapshots were lower. Newark published a replenishment path.                                                                               | The full BOM includes four pot buffers beyond the older audio-channel subtotal. Verify stock and pack code before a run. [DigiKey](https://www.digikey.com/en/products/detail/analog-devices-inc/AD823ARZ-R7/620930) · [ADI packing](https://www.analog.com/en/products/AD823/sample-buy.html)                                                                                                                                           |
| AQW212EHAX and MCP6022-I/SN     | Both have retail unit or cut-tape options.                                                                                                                                                                     | Processing uses 6,000 dual relays versus 2,847 shown. A mated system uses 7,000 SOIC op-amps versus 3,425 in the checked catalog listing.                                                                                           | Shared Processing supply. Use the exact same-packaged product parts on Dev v1 where the circuit matches to qualify the later unit. [PhotoMOS](https://www.newark.com/panasonic/aqw212ehax/mosfet-relay-dpst-no-0-5a-5kv/dp/20AM4175) · [Op-amp](https://www.digikey.com/en/products/detail/MCP6022-I%2FSN/MCP6022-I%2FSN-ND/417829)                                                                                                      |
| FDLL3595 and bypass clamps      | `FDLL3595` still has quantity-one cut tape at Newark. Exact `BAT46JFILM` sources include a five-piece LCSC pack. Neither diode is a casual substitution.                                                       | 4,000 low-leakage `FDLL3595` vs 1,345 in one Newark snapshot, with 705 incoming and a 25-week standard lead. Vishay G3-08 SOD-123 stock is below demand, with larger G3-18 alternate listings.                                      | SEL.CV leakage and bypass switching must qualify any device change on every affected board. [MiniMELF](https://www.newark.com/onsemi/fdll3595/diode-small-signal-0-2a-sot416/dp/46AC0773) · [SOD-323](https://www.lcsc.com/fr/product-detail/schottky-diodes_stmicroelectronics-bat46jfilm_C111205.html) · [Vishay G3-18](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/BAT46W-G3-18/16670063) |
| Generic PCB values              | The audit records a retail candidate when its package and nominal value match the CAD. Align the capacitor bias/voltage requirements and resistor grade with the specific circuits before acceptance.          | Many stock counts are still open. Commodity parts can also have zero stock at a chosen supplier or a full-reel listing with no cut tape.                                                                                            | The fitted inventory reconciles to all five native designs. Release-quality exact part and volume evidence remains open on the flagged rows. [Purchasing inventory](retail-sourcing-inventory.csv)                                                                                                                                                                                                                                       |

### J1/J2/J3 mating set

Samtec's storefront showed the exact parts as available to ship the next day,
with quantity-one prices and enabled cart controls. Quantities below apply to
one Processing board and one of its matching I/O boards. U.S. shipping and
taxes are additional. The 14-pin Processor header limits this snapshot to
77 full sets. Confirm stock and any delivery terms at the time of purchase.

| Site             | Exact Samtec part                                                      | Per set | Pieces in stock | USD each at one |
| ---------------- | ---------------------------------------------------------------------- | ------: | --------------: | --------------: |
| Processing J1    | [DWM-11-01-G-D-210](https://www.samtec.com/products/dwm-11-01-g-d-210) |       1 |             123 |          $3.797 |
| Processing J2/J3 | [DWM-07-01-G-D-210](https://www.samtec.com/products/dwm-07-01-g-d-210) |       2 |             155 |          $3.147 |
| I/O J1           | [SLM-111-01-G-D](https://www.samtec.com/products/slm-111-01-g-d)       |       1 |             246 |          $4.424 |
| I/O J2/J3        | [SLM-107-01-G-D](https://www.samtec.com/products/slm-107-01-g-d)       |       2 |             253 |          $3.651 |

### 100 mil connector cost and fit

![Current 50 mil mates and the 100 mil socket bodies at the same centers](figures/interboard-pitch-comparison.png)

[Editable drawing](figures/interboard-pitch-comparison.svg). The native
Processing courtyards measure 14.70 × 5.48 mm at J1 and 9.62 × 5.48 mm
at J2/J3 before rotation. The 100 mil Sullins socket bodies are 28.44 mm
and 18.28 mm long. Even before adding courtyard margin, J1 extends 6.32 mm
past the Processing left edge and 6.15 mm past the Mono I/O edge. Each
lower body extends 3.99 mm past Processing and 2.99 mm past either I/O
board. The extra length goes along the rows. The new pad locations would
require synchronized placement and routing changes. [Sullins socket drawing](https://media.digikey.com/pdf/Data%20Sheets/Sullins%20PDFs/P%28N%29PxCxxxLFBN-RC%2010492-E.pdf#page=1)

- **Commodity strips, $0.50 in parts for one set.** Cut one Tayda `A-198`
  2 × 40 male strip and one `A-1696` female strip into the three respective
  lengths. This price excludes cut labor, freight, any checkout minimum and
  verified seating dimensions. [Male](https://www.taydaelectronics.com/2x40-pin-2-54-mm-double-row-pin-header-strip.html) ·
  [Female](https://www.taydaelectronics.com/2x40-pin-2-54mm-double-row-female-pin-header.html)
- **Exact-length stocked Sullins pair family, $7.92 for one set or $36.40
  for five.** The datasheets give an approximately 11.05 mm nominal gap.
  Stock prices use one 22-pin and two 14-pin parts on each board.
  [22-pin header](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PBC11DAAN/861069) ·
  [14-pin header](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PBC07DAAN/861065) ·
  [22-pin socket](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PPPC112LFBN-RC/810250) ·
  [14-pin socket](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PPPC072LFBN-RC/810247)
- **Gold-contact Samtec at 10.03 mm nominal, $20.03 for one set or $100.13
  for five.** The available `-02` sockets also have longer solder tails.
  [22-pin header](https://www.samtec.com/products/mtlw-111-05-g-d-170) ·
  [14-pin header](https://www.samtec.com/products/mtlw-107-05-g-d-170) ·
  [22-pin socket](https://www.samtec.com/products/ssw-111-02-g-d) ·
  [14-pin socket](https://www.samtec.com/products/ssw-107-02-g-d)

### PROG cable evidence

ChenYang remains a dimensional reference from the under-Seed study.
Phones Xposure is excluded as a purchasing source. No screened assembly
from a major distributor fits the current panel and cable route.

- **SparkFun `15455`, $17.04 at DigiKey.** The female flange is
  26.4 × 8 mm with M3 holes on 18 mm centers. The first flex begins
  about 32 mm behind the flange. The straight plug is 12.4 × 7.4 mm
  in cross-section and the jacket is Ø4.3 mm. The drawing implies about
  86 mm of exposed jacket, short of the 98.3 mm path in the lowered
  Seed study. With the flange behind the faceplate and a provisional
  8.6 mm bend radius, the jacket already reaches about 44.4 mm behind
  the face as it first turns parallel to the boards. A Seed3 move alone
  cannot change that front-end geometry.
  [DigiKey](https://www.digikey.com/en/products/detail/sparkfun-electronics/15455/10819694) ·
  [Drawing](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)
- **Adafruit `6069`, $4.50 at DigiKey.** The M12 thread requires a
  bore that intrudes at least 2 mm into the modeled lower rail band at
  the existing center. The Ø18 mm shoulder and 300 mm round cable
  require a different placement and slack route.
  [DigiKey](https://www.digikey.com/en/products/detail/adafruit-industries-llc/6069/25897275) ·
  [Mechanical drawing](https://cdn-shop.adafruit.com/product-files/6069/P6069_____________20240514182020______________(1).jpg)
- **Neutrik `NAUSBC-5G-FL10`, $27.94 at Newark.** The 100 mm cable is
  available, but the D-size flange and 24 mm bore exceed the space
  at the bottom of both panels.
  [Newark](https://www.newark.com/neutrik/nausbc-5g-fl10/cbl-assy-usb-3-2-typ-c-plug-rcpt/dp/59AM4756) ·
  [Drawing](https://www.farnell.com/cad/4627884.pdf)
- **GlobTek `USBC2SILP0M1USBCBK`, $18.81 at DigiKey.** The specified
  150 ± 20 mm assembly has a Ø5.5 mm round jacket. It cannot pass through
  the modeled 3.33 mm under-Seed gap and would need a different route.
  [DigiKey](https://www.digikey.com/en/products/detail/globtek-inc/USBC2SILP0M1USBCBK/20526297) ·
  [Drawing](https://spec.globtek.info/spec/cord_spec?id=01t3a000005gvxyAAA&sfdcIFrameOrigin=null#page=1)

For the product release, check the selected stock assembly on both
stacks including its screw hardware, rigid plug, full cable path, rack
and power clearances, and the sequence for seating the factory-header
Seed3. Size the local relief from that geometry. [PROG fit #21](https://github.com/tahoma/t3k-diy-euro/issues/21)

## Cost sensitivity at 1–100 builds

The native AD823 count makes this a material cost line. Applying the published
cut-tape breaks at the actual quantities gives the following merchandise totals
for that line alone. The pots and jack examples extend the published single prices
where the retail page gives no useful break. Freight, taxes, tariffs and any
separate order minimums still apply. A complete assembly total would be premature
while the display and other exact selections are open.

| Line                                    | 1 build | 10 builds | 100 builds |
| --------------------------------------- | ------: | --------: | ---------: |
| AD823ARZ-R7, Mono with Processing ×5    |  $48.75 |   $352.56 |  $3,174.76 |
| AD823ARZ-R7, Stereo with Processing ×6  |  $58.50 |   $423.07 |  $3,809.71 |
| Alpha parameter pots ×6                 |   $7.26 |    $72.60 |    $726.00 |
| Qingpu bodies ×13, Dev v2 or Stereo     |   $5.07 |    $50.70 |    $507.00 |

[AD823 price breaks](https://www.digikey.com/en/products/detail/analog-devices-inc/AD823ARZ-R7/620930) ·
[Pots](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html) ·
[Jacks](https://www.taydaelectronics.com/hardware-tools/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html)

## Dev v1 package adoption

Use the later board's exact stock part where it helps the bench prove the product
circuit. The first candidates are the `MCP120T-460I/TT` supervisor and the
`AQY212EHAX`/`AQW212EHAX` PhotoMOS families. Reusing the product's `FDLL3595`
already works on the existing Dev v1 dual lands and carries the same supply
constraint. For `AD823ARZ-R7`, use the real native count and compare the exact
SOIC packing choices before relying on SKU consolidation. Match pin mapping and
the actual circuit at each converted site. A grade B or different-voltage reference
cannot stand in for the ±0.1% SEL.CV reference. Leave any semiconductor change that
depends on display or board-mating work out of the existing Gerber and shopping
packages until the placement and electrical checks pass. [Package cross-check](bom-alternates.md#dev-v1-and-product-package-cross-check)
