# Standalone Dev v1 purchasing BOM

Use the [one-board purchasing CSV](dev-v1-purchasing-bom.csv) for [#108](https://github.com/tahoma/t3k-diy-euro/issues/108).
It reconciles all 535 component references against the standalone Dev v1
[KiCad snapshot from PR #153](https://github.com/tahoma/t3k-diy-euro/tree/0ad2ba878231940a409ad811280f4771a860f3e7/hardware/eurorack/dev-v1).
The [routed PR #157 snapshot](https://github.com/tahoma/t3k-diy-euro/tree/d09496c278e715ac31ae7f2cca037ae8d6241ea7/hardware/eurorack/dev-v1)
has the same schematic inventory, footprints, alternate lands and placements. The
worksheet uses that verified inventory dated 2026-12-02. Recheck later changes
to references, values, DNP and package choices before release.

## First power and stock left audio

Filter **First-power quantity** to nonzero and use **First-power references** to see the
specific sites. The 73 on-board items include two socket strips for J3 and four probe
posts. Add one verified Seed3, the data cable, stock bench hardware and the reviewed
ADC stimulus. Add the left analog bypass option, right channel, controls and display
as the bench reaches their respective tests. [Dev v1 first-power plan](dev-v1-bringup.md)

| Stage                 | Gather or populate                                                                                                                                       |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Inspect power first   | J5, U80, D80–D83, C80–C83, TP80/TP81 and TP481/TP482. Use the current-limited keyed harness. Keep J6 and D84 separate as the optional +5 V branch.       |
| Bring up the Seed3    | Both J3 sockets, the carrier items, JP1/JP80 and TP1–TP4. Confirm orientation, reach and socket seating with the received Seed3 before fitting it.       |
| Qualify the left path | Left audio and bypass receiver parts, J106/J7, JP3/JP4/JP201 and the codec/rack posts. Follow the shunt sequence in the first-power plan.                |
| Set stock ADC levels  | Six ADC shunt headers plus R901/R931/R961/R973/R1003/R1033. Leave each shunt open. Use the isolated Seed-side pins for the qualified fixed-level source. |
| Check the bench ID    | JP10, R40 for the 0x0 code and TP301/TP302. Populate the other 15 coding legs for the full fixture.                                                      |

TP1–TP4 are marked DNP in the sourced KiCad revision. The CSV counts them under a
**first-power probe override** because the bench worksheet uses them for VIN, return
and analog reference checks. Reconcile those four flags in the release BOM. The
remaining 26 DNP references have zero default purchase quantity.

The onboard ADC links require an external six-channel stimulus for this first run.
Use a tested existing source that tracks Seed analog power, or review a passive
divider harness before making one. Any divider calculation needs the fitted 47 kΩ
pulldowns. The stock pedal's optional selector and footswitch tests use separately
qualified hardware. [Stock ADC and switch checks](dev-v1-bringup.md#set-known-adc-inputs-before-enabling-audio)

Budget a known data-capable USB cable and one keyed 2 × 5 ribbon for the bench
supply interface. A stocked SparkFun 150 mm ribbon and a compatible 3M header are
listed in the CSV. Check the shroud and both ends of the keyed cable before
attaching supply power. Use the existing bench source and an insulated bench
breakout or termination. The 3M crimp socket is an alternate way to make that
lead. [3M header](https://www.digikey.com/en/products/detail/3m/D2510-6002-AR/1886312) ·
[SparkFun ribbon](https://www.sparkfun.com/2x5-pin-idc-ribbon-cable.html)

Four insulating 10 mm M3 standoffs are a stock candidate for the bare bench
board. Use fasteners sized for the actual support and confirm clearance below the
solder tails. An existing verified Seed3 and USB cable can be reused. The board
uses the Seed3 USB-C directly. The jack nuts are optional for standalone bench use
and separate from the Qingpu bodies. [Seed3 store](https://daisy.audio/products/seed3) ·
[Qingpu jacks](https://www.taydaelectronics.com/hardware-tools/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html)

## Optional population

The optional +5 V service feed is J6/D84. The left analog-bypass experiment
uses U610 and its local passives. TRS MIDI uses U1701/J1701 and its separately
isolated parts. The Qwiic branch takes the optional J1220 cable and any
pull-ups selected after rail and bus measurements. Leave C2 and the encoder
filter capacitors C60–C62 empty for the first stock run. Supply and signal
shunt headers can be present with their removable links stored off-board.

## Review before buying the full fixture

The CSV supplies exact through-hole catalog candidates, quantity-one links where
checked, and an alternate part code at each of the 196 dual-land sites. A
**Verify exact listing** entry calls for confirmation of the exact suffix, package,
stock and minimum at order. Family codes for commodity passives and SMT alternatives
are starting points. Stock and price can change. **Hold selection** calls for review
before ordering that item. **Vendor inquiry only** identifies a part that still
needs a written confirmation and sample order. **CAD clearance passed, bench checks pending**
identifies a candidate with verified layout clearance and outstanding checks on
the assembled hardware.

- R1107 and R1108 need 2.20 MΩ and 1.10 MΩ respectively at ±0.1% in leaded footprints.
  The ordinary 1% parts exceed the specified tolerance. The checked 2.20 MΩ axial
  order code is nonstock with a 1,000-piece minimum. The checked 1.10 MΩ military
  axial listing is discontinued. Keep both selections open until an orderable match
  or a reviewed tolerance and footprint change is available. These sites affect later
  SEL.CV tests. [Vishay 2.20 MΩ listing](https://www.mouser.com/ProductDetail/Vishay-Dale/CMF552M2000BHEB) ·
  [Vishay 1.10 MΩ listing](https://www.digikey.com/en/products/detail/vishay-dale/RNC55J1104BSRE8/10620608)
- For DS1230, ask Houkem to quote HOUKEM-2521-BSR. That suffix is inferred from
  the manufacturer's 3021 red common-anode version. The 2521 family page offers
  samples and combines both polarities. Get written confirmation of the exact
  red common-anode suffix, PCB pin map for the nine leads, and small-quantity
  sample terms before placing an order.
  [Houkem 2521 family](https://www.dghongke.com/product/red-green-yellow-white-025-inch-mini-7-segment-led-display-2-digits) ·
  [Houkem 3021 suffix reference](https://www.houkem.com.cn/electronic-led-digital-display-0-3-inch-two-digit-7-segment-led-display-red-common-anode-15-5-15mm-s)
- The 2.2 µF leaded TDK FG14X7R1H225KRT00 cleared the CAD screen at C2601,
  C2900 and C2901. The test enlarged the front courtyards in a temporary KiCad
  copy to cover the 4.5 × 3.0 mm maximum board-plane body plus 0.25 mm per
  side. KiCad 10.0.8 found no courtyard, board-edge or connectivity issues.
  It reported three library-mismatch findings from the temporary outlines.
  Check actual seating and effective capacitance under bias on the bench.
  C2601 also offers a 1206 land. C2900 and C2901 use leaded footprints.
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

Fit one part per reference. Through-hole and SMT columns are alternatives for
the same site. Read resistor tolerance, power and working-voltage ratings from
the chosen datasheet. Confirm pulse behavior at jack/wiper current limiters
before using a chip substitution. Use C0G in specified compensation, filter and
guard paths. Verify effective X7R capacitance under operating bias and retain
electrolytic polarity, ripple rating and dimensional constraints. The listed
switches, jacks, sockets and headers are through-hole candidates.

The bare-board line awaits a quote from the frozen four-layer configuration.
Use the fabrication order minimum and shipping for the actual one-build cash
outlay. The parts list covers hand assembly. The [design BOM and cost model](v1-design-bom.md)
continues to hold the cross-board volume comparison.
