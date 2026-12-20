# Standalone Dev v1 purchasing BOM

This purchasing BOM describes the quoted layout. Dev v1 may use the later boards'
hand-solderable SMT parts where the circuit matches. Revise the native footprint,
pin map and routing before moving a purchase line to the SMT package.

Dev v1 fabrication waits for the product buildability review and shared-part
mapping in the [fabrication sequence](fabrication-waves.md). The first-power
population list below is a bench procedure for the reviewed design.

Use the [one-board purchasing CSV](dev-v1-purchasing-bom.csv) for [#108](https://github.com/tahoma/t3k-diy-euro/issues/108).
It lists all 626 component references that can receive a purchased part
and both assembly choices for every resistor, capacitor and axial diode. NT1
is the copper ground bond and needs no purchased part.
[Routed Dev v1 and assembly footprints](../../hardware/eurorack/dev-v1/)

## First power and stock left audio

Filter **First-power quantity** to nonzero and use **First-power references** to see the
specific sites. The 75 on-board items include two socket strips for J3, four probe
posts and the separate DIP-8 socket for U20. Add one verified Seed3, the data
cable, stock bench hardware and the reviewed ADC stimulus. Add the right channel, controls and display
as the bench reaches their respective tests. [Dev v1 first-power plan](dev-v1-bringup.md)

| Stage                 | Gather or populate                                                                                                                                                                    |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inspect power first   | J5, U80, D80–D83, C80–C83, JP83, TP80/TP81 and TP481/TP482. Use the current-limited keyed harness with JP83 on 1–2 for local regulation.                                              |
| Bring up the Seed3    | Both J3 sockets, the carrier items, JP1/JP80 and TP1–TP4. Confirm orientation, reach and socket seating with the received Seed3 before fitting it.                                    |
| Qualify the left path | Fit U20 in its DIP-8 socket. Left audio and bypass receiver parts, J106/J7, JP3/JP4/JP201 and the codec/rack posts. Close JP201 for the codec-output test after the isolation checks. |
| Set stock ADC levels  | Fit the six three-pin selectors and R901/R931/R961/R973/R1003/R1033. Park unused ADCs on 2–3. Use open selectors and pin 2 for the qualified fixed-level source.                      |
| Check the bench ID    | JP10, R40 for the 0x0 code and TP301/TP302. Populate the other 15 coding legs for the full fixture.                                                                                   |

TP1–TP4 are marked DNP in the sourced KiCad revision. The CSV counts them under a
**first-power probe override** because the bench worksheet uses them for VIN, return
and analog reference checks. Reconcile those four flags in the release BOM. The
remaining 38 DNP references have zero default purchase quantity. The U1720
socket is a separate fitted purchase.

The onboard ADC links require an external six-channel stimulus for this first run.
Use a tested existing source that tracks Seed analog power, or review a passive
divider harness before making one. With the shunt removed, the external
source on pin 2 sees the ADC and probe load. The 47 kΩ pull-down is on pin 3.
Attach the source with the board unpowered and leave pin 2 driven during powered
tests. The stock pedal's optional selector and footswitch tests use separately
qualified hardware. [Stock ADC and switch checks](dev-v1-bringup.md#set-known-adc-inputs-before-enabling-audio)

Budget a known data-capable USB cable and one keyed 2 × 8 ribbon for the bench
supply interface. The CSV lists a stock 16-way ribbon and Würth box header.
Verify shroud keying and −12 V stripe continuity end to end. For bench power,
use the existing source with an insulated, current-limited breakout or termination.
[Würth header drawing](https://www.we-online.com/components/products/datasheet/6120xx21621.pdf) ·
[Synthrotek keyed ribbon](https://store.synthrotek.com/keyed_16_pin_eurorack_modular_power_cable)

Four insulating 10 mm M3 standoffs are a stock candidate for the bare bench
board. Use fasteners sized for the actual support and confirm clearance below the
solder tails. An existing verified Seed3 and USB cable can be reused. The board
uses the Seed3 USB-C directly. The jack nuts are optional for standalone bench use
for the Qingpu bodies. The four audio jacks and SEL.CV use Qingpu. The six
parameter CV and two bypass jacks use top-entry Same Sky `SJ3-35053D`.
At the quantity-one listings, the eight replacement jack bodies cost $8.64
at $1.08 each, a $5.52 increase over eight $0.39 bare Qingpu jacks. This
comparison covers jack bodies and excludes the detector parts, shipping and tax.
[Seed3 store](https://daisy.audio/products/seed3) ·
[Qingpu jacks](https://www.taydaelectronics.com/hardware-tools/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) ·
[Same Sky jacks](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SJ3-35053D/24627973)

## Optional population

J6 is the full-rail bench input when selected by JP82/JP83. D84 is optional
for the separate Seed-only service path. TRS MIDI uses U1701 and the right-angle
J1701 with a separate isolated plug-detect switch. Its optional detector adds
R1706/R1707, C1702 and JP1702. Leave that shunt off for stock and SPI3 tests.
The protected Select Bus option uses U1720, its input divider and
clamp, Q1720 and the two normally open links. The Qwiic branch takes the optional J1220 cable and any
pull-ups selected after rail and bus measurements. Leave C2 and the encoder
filter capacitors C60–C62 empty for the first stock run. The ring-normal
detectors are fitted for the full fixture. Fit the JP3000–JP3008 headers
and store their removable power and output shunts off-board for the stock run.
[Detector connection and qualification](dev-v1-bringup.md#plug-insertion-checks) ·
[MIDI plug presence](dev-v1-midi-select-bus.md#trs-midi-plug-presence)

### DIP IC sockets

The default fixture uses 27 soldered sockets and 25 installed DIP ICs.
Leave the U1701 MIDI optocoupler and U1720 bus receiver sockets empty until
their optional tests. Start with the U20 socket and AD823ANZ for first power
and stock left audio. The CSV counts socket bodies as separate purchases.
Their sites are listed under **Notes** and the 626 KiCad references count
the IC positions once.
Align the socket notch or pin-1 mark, then match the IC orientation when
installing it. All sockets share 2.54 mm pin pitch and 7.62 mm row spacing.
Compare their tails against the corresponding plated holes before fabrication.
Check seating and access on the first board in
[#109](https://github.com/tahoma/t3k-diy-euro/issues/109).

| Size                    | Order code             | Full board | First power | USD each for one board | Supplier                                                                                                 |
| ----------------------- | ---------------------- | ---------: | ----------: | ---------------------: | -------------------------------------------------------------------------------------------------------- |
| DIP-4                   | `110-87-304-41-001101` |          2 |           0 |                  $0.39 | [DigiKey](https://www.digikey.com/en/products/detail/preci-dip/110-87-304-41-001101/3757251)             |
| DIP-6                   | `1-2199298-1`          |          1 |           0 |                  $0.26 | [Mouser](https://www.mouser.com/ProductDetail/TE-Connectivity/1-2199298-1)                               |
| DIP-8                   | `1-2199298-2`          |         23 |           1 |                 $0.226 | [DigiKey](https://www.digikey.com/en/products/detail/te-connectivity-amp-connectors/1-2199298-2/5022039) |
| DIP-14                  | `1-2199298-3`          |          1 |           0 |                  $0.28 | [Mouser](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-3)                            |

Using the 2026-12-04 price basis, budget **about $6.52** for the 27 sockets
and **$0.27** for the first-power socket, before shipping, tax, and tariffs.
The estimate carries forward the $0.226 DIP-8 unit rate for 23 sockets.
Solder the PCA9531D SOIC-16 directly at U1230. Check socket
seating and extractor access on the first board.
[PRECI-DIP drawing](https://www.mouser.com/catalog/specsheets/preci-dip_pdsa-s-a0007382474-1.pdf#page=131) ·
[TE shared drawing](https://www.te.com/commerce/DocumentDelivery/DDEController?Action=srchrtrv&DocFormat=pdf&DocLang=English&DocNm=2199298&DocType=Customer+Drawing&PartCntxt=1-2199298-2)

### Seed3 bench breakouts

The full fixture includes the J8 SPI header, J9 presence header and JP2
SPI supply jumper. During first power leave JP2 open and both breakouts
unplugged. Store the spare JP2 shunt off-board. J8.5 receives the Seed's
digital 3.3 V supply only when JP2 is fitted. Use the shared load check
and pin orientation in the [bring-up plan](dev-v1-bringup.md#seed3-bench-breakouts).

| Reference       | Samtec order code | Qty-one list price |
| --------------- | ----------------- | -----------------: |
| J8 SPI header   | TSW-103-07-T-D    |             $0.250 |
| J9 presence     | TSW-105-07-T-D    |             $0.422 |
| JP2 header      | TSW-102-07-T-S    |             $0.078 |
| JP2 loose shunt | SNT-100-BK-G      |             $0.347 |

Samtec's posted quantity-one prices total $0.75 for the three headers
or $1.10 with a new loose shunt before shipping and tax. Refresh at
checkout. The two-row headers use 2.54 mm pitch and row spacing.
[2 × 3](https://www.samtec.com/products/tsw-103-07-t-d) ·
[2 × 5](https://www.samtec.com/products/tsw-105-07-t-d) ·
[1 × 2](https://www.samtec.com/products/tsw-102-07-t-s) ·
[Removable shunt](https://www.samtec.com/products/snt-100-bk-g)

## Review before buying the full fixture

The CSV supplies exact through-hole catalog candidates, quantity-one links where
checked, and alternate part codes at all 344 resistor and capacitor sites
and 51 axial diode sites. A
**Verify exact listing** entry calls for confirmation of the exact suffix, package,
stock and minimum at order. Family codes for commodity passives and SMT alternatives
are starting points. Stock and price can change. **Hold selection** calls for review
before ordering that item. **Hold** excludes a line from purchasing until a retail
part and its fit have been verified. **CAD clearance passed, bench checks pending**
identifies a candidate with verified layout clearance and outstanding checks on
the assembled hardware.

- Fit Susumu RG2012P-225-B-T5 at R1107 and RGV3216P-1104-B-T1 at R1108
  for SEL.CV parity. These individually orderable thin-film parts use Dev v1's
  0805 and 1206 lands and match the product's 2.20 MΩ and 1.10 MΩ values at ±0.1%.
  Qualify tracking and leakage on the built board. Keep the axial lands available
  for bench comparisons once suitable parts are sourced.
  [2.20 MΩ cut tape](https://www.digikey.com/en/products/detail/susumu/RG2012P-225-B-T5/7035371) ·
  [1.10 MΩ cut tape](https://www.digikey.com/en/products/detail/susumu/RGV3216P-1104-B-T1/13180841)
- DS1230 is on purchasing hold. The fitted Houkem 2521 family has no verified
  small-quantity retail SKU. Lite-On `LTD-2601WC` matches the segment and digit
  anode pins with pin 5 open. It needs a new footprint, a J1 move and a taller
  product window. Verify the replacement on Dev v1 and both product stacks
  before changing the purchase list.
  [Display alternatives](bom-alternates.md#preset-displays)
- The 2.2 µF leaded TDK FG14X7R1H225KRT00 cleared the CAD screen at C2601,
  C2900 and C2901. The test enlarged the front courtyards in a temporary KiCad
  copy to cover the 4.5 × 3.0 mm maximum board-plane body plus 0.25 mm per
  side. KiCad 10.0.8 found no courtyard, board-edge or connectivity issues.
  It reported three library-mismatch findings from the temporary outlines.
  Check actual seating and effective capacitance under bias on the bench.
  The SMT choices use 1206 at C2601 and 0805 at C2900 and C2901.
  [TDK specifications](https://product.tdk.com/en/search/capacitor/ceramic/lead-mlcc/info?part_no=FG14X7R1H225KRT00) · [Quantity-one listing](https://www.digikey.com/en/products/detail/tdk/FG14X7R1H225KRT00/7326532)
- Use the exact TO-92 supervisors and inspect the package drawing before orienting
  them. Order the open-drain MCP120-460DI/TO directly from Microchip if a distributor
  requires a full factory pack. The two voltage thresholds serve different rails.
  [Microchip MCP120](https://www.microchip.com/en-us/product/MCP120) · [Microchip MCP102](https://www.microchip.com/en-us/product/MCP102)
- Standard 2.54 mm square posts are available as individual sections or as breakaway
  stock. Select one supply method. Both dimensions matter for the 2 × 3 and 2 × 16
  headers. Use one shunt per selector and store spares off-board. Set every link
  by the first-power plan. [Samtec TSW drawings](https://suddendocs.samtec.com/catalog_english/tsw_th.pdf) ·
  [SparkFun breakaway strip](https://www.sparkfun.com/straight-header-male-pth-0-1in-40-pin.html)

## Diode assembly choices

Fit one diode at each populated site. Use the product SMT parts at D1100–D1104
and D1130 for SEL.CV qualification. Other sites default to the axial parts.
All 51 axial footprints also have separately masked SMT lands on the front.
Pad 1 is the cathode and pad 2 is the anode for either package.
For the Vishay SOD-123 choices, the manufacturer's cathode terminal is
numbered 2. Align its cathode bar with the PCB's cathode mark.
D84, D1701 and D1720 stay DNP until their respective optional tests. The LEDs and
display have their own footprints.

| Sites                                | SMT candidate and package      | Check before substituting                                                                               |
| ------------------------------------ | ------------------------------ | ------------------------------------------------------------------------------------------------------- |
| D80–D84, D1100                       | `PMEG4010ER,115` (SOD-123W)    | Check rail drop and heating at load, start-up/reverse current, USB backfeed and SEL.CV supply headroom. |
| D6–D8, D50–D52, D201/D202, D211/D212 | `BAT46W-E3-18` (SOD-123)       | Check audio noise/distortion, bypass threshold and protected input behavior both powered and unpowered. |
| D2900–D2902                          | `BAT54W-E3-18` (SOD-123)       | Check rail-sense trip and Baker-clamp release timing. The SMD surge limit is 0.6 A at 10 ms.            |
| D1130                                | `BAT54W-E3-18` (SOD-123)       | Use the product diode to inhibit the receiver when the Seed digital rail is unavailable.                |
| D1101–D1104                          | `FDLL3595` (MiniMELF / SOD-80) | Check hot leakage and SEL.CV transfer, including patched 0 V. Follow the wide white cathode band.       |
| D1701                                | `1N4148W-E3-08` (SOD-123)      | Keep DNP for the base fixture. Check the reverse clamp when qualifying optional MIDI.                   |
| D1720                                | `FDLL3595` (MiniMELF / SOD-80) | Check leakage and negative clamp behavior on the optional Select Bus input.                             |
| D3000 and detector output diodes     | `BAT46W-E3-18` (SOD-123)       | Check powered and unpowered detector rail behavior and LOW margin at each output.                       |
| Detector bias feed and B–E clamp     | `1N4148W-E3-08` (SOD-123)      | Check input injection, leakage and release timing. Exact sites are in the purchasing CSV.               |

The Nexperia SOD-123W land and the Vishay SOD-123 land follow different
package drawings. Use the package and part number listed for the site.
Qualify the alternatives during [Dev v1 bench bring-up](https://github.com/tahoma/t3k-diy-euro/issues/109).
[Manufacturer drawings and limits](component-datasheets.md#standalone-dev-v1-diode-alternatives)

## Passive assembly choices

Fit one part per reference. Every Dev v1 resistor and capacitor has two leaded
pads and two same-net SMT pads. The 281 resistor sites and 63 capacitor sites
include 24 DNP references. DNP and first-power quantities follow the population
plan. Mount leaded and SMT bodies on the front face. The SMT lands omit paste
apertures for hand assembly.

On the updated PCB, C201 uses a front-face 0603 alternate. C2800–C2811 share the
same front-face 0603 SMT candidate across the six parameter receiver cells. The
16 Panel ID coding sites use front-face 1206 SMT alternatives.

The CSV identifies the exact new SMT order codes in **Alternate one-per-site**.
**Electrical match, quantity one listed** indicates that the part meets the
listed electrical grade and is offered individually. **Quantity one listed,
bench checks pending** identifies substitutions such as polarized rail bulk or
regulated-rail capacitors that still need measurements. **Catalog match,
sourcing pending** identifies a part whose specification was checked and whose
small-order source still needs confirmation.

| SMT candidate                       | Sites                | Check before substituting                                                                                  |
| ----------------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------- |
| Panasonic EEE-FK1H100UR, Ø5 mm can  | C80, C81, C82, C1220 | Pin 1 is positive, including AGND on C81. Check ripple against the 85 mA rating at 100 kHz.                |
| KEMET C0805C105K3RACTU, 1 µF X7R    | C1100, C1101         | Check effective C at 5 V and 3 V respectively, including the MCP1700 output's 1 µF stability target.       |
| TDK C2012X7R1H225K125AC, 2.2 µF X7R | C2900, C2901         | Check effective C at 5 V and 2.8 V respectively.                                                           |

The four Ø5 mm cans keep their polarized land shape with the SMT pad axis
at 90° to the leaded holes. The can stands 5.8 mm above the front face of the
PCB. Check can and tool clearance on the assembled board. Rubycon 50YXJ10M5X11 remains
the leaded bulk choice. Its 100 mA rated ripple and 1.50 Ω impedance differ from
the Panasonic's 85 mA and 1.52 Ω, measured at 100 kHz under each manufacturer's
rating conditions. Check startup and switching transients before using the
compact SMT can for initial power.
[Panasonic EEE-FK1H100UR](https://industrial.panasonic.com/ww/products/pt/aluminum-cap-smd/models/EEEFK1H100UR)
[Rubycon 50YXJ10M5X11](https://www.digikey.com/en/products/detail/rubycon/50YXJ10M5X11/3562914)

MCP1700 stability depends on actual installed capacitance. The exact 1 µF
nominal candidate at C1101 needs bias, temperature and effective-capacitance
checks. C1104 stays 100 pF C0G. Inspect cleanliness and leakage around the high
impedance SEL.CV network after hand assembly.
[Microchip MCP1700 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/MCP1700-Data-Sheet-20001826F.pdf)
[TDK 2.2 µF 0805 DC-bias chart](https://product.tdk.com/system/files/dam/doc/product/capacitor/ceramic/mlcc/charasheet/c2012x7r1h225k125ac.pdf)

The bare-board line awaits a quote from the frozen four-layer configuration.
Use the fabrication order minimum and shipping for the actual one-build cash
outlay. The parts list covers hand assembly. The [design BOM and cost model](v1-design-bom.md)
continues to hold the cross-board volume comparison.
