# Dev v1 FX, onboard display and I²C accessory bus

Both FX LEDs and the two-digit preset display are on the standalone Dev v1
PCB. The bench circuit uses the same PCA9531D interface and common-anode
Houkem 2521 family as Dev v2. Keep the display and FX links open for
the stock pedal smoke test. #8 and #19 own the product display
architecture and #30 owns the shared firmware driver.
[Indicator sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-indicators.kicad_sch) ·
[Display driver sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-display.kicad_sch) ·
[Houkem 2521 family](https://www.dghongke.com/product/red-green-yellow-white-025-inch-mini-7-segment-led-display-2-digits) ·
[PCA9531 datasheet](https://www.nxp.com/docs/en/data-sheet/PCA9531.pdf)

| Link   | Seed3 or supply | Purpose                               |
| ------ | --------------- | ------------------------------------- |
| JP1200 | D28/H35         | Left FX command.                      |
| JP1210 | D27/H34         | Right FX command.                     |
| JP1220 | Onboard CTRL_5V | Local display supply.                 |
| JP1221 | D11/H12         | Clock to the onboard display circuit. |
| JP1222 | D12/H13         | Data to the onboard display circuit.  |

## Display circuit and assembly

JP1220 supplies the local MCP1700 3.3 V regulator for U1230, the anodes,
and two 4.7 kΩ I²C pull-ups. JP1221 and JP1222 isolate those pull-ups
from the Seed and accessory bus. TP1220 and TP1230 expose the switched
input and regulated output. The PCA9531D uses 7-bit address `0x60`.
LED0–LED6 sink segments A–G through separate 330 Ω resistors. LED7
selects the left digit when low and the right digit when released.
The decimal points are unused. Release the segment sinks before every
digit change, then write the new segment pattern. At display power-on,
the outputs release and the display starts dark. Also blank and
initialize on firmware startup because a Seed-only reset can leave
the display state latched.

The default U1230 is one hand-soldered `PCA9531D,118` on the
front 1.27 mm-pitch SOIC-16 lands. The separate solder-mask openings
allow either package to be hand-soldered. The adjacent 7.62 mm DIP-16 lands are the
through-hole option. Solder a narrow socket and insert a
same-number PCA9531 carrier such as the compact `PA0005C`.
Align pin 1 to the mark for the chosen package and populate
one set of lands. The alternate socket and carrier are separate
purchases only for builds using that option.
[#108](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[Shared display topology](two-board-cv-feasibility.md#native-kicad-proof-of-concept) ·
[Socket and carrier choices](dev-v1-purchasing-bom.md#dip-ic-sockets) ·
[KiCad land pattern](figures/dev-v1-pca9531-lands.svg)

The Dev v1 layout connects both sets of U1230 lands pin for pin on the
outer copper layers. KiCad 10.0.8 reported zero ERC findings, DRC
violations, open connections, or schematic-to-board mismatches. The
assembly check confirmed single-sided stuffing and clear printed
reference designators against both footprint envelopes.

## Optional I²C accessory port

J1220 is a through-hole 4-pin JST PH with the STEMMA mapping. Pins 1–4
are SCL, SDA, 3.3 V and DGND. The stock Adafruit 4424 PH-to-SH cable
connects Qwiic and STEMMA QT accessories without a PCB adapter.
The port branches from the 3.3 V Seed side of the bus.
[STEMMA pin mapping](https://learn.adafruit.com/introducing-adafruit-stemma-qt/technical-specs) ·
[Stock adapter cable](https://www.adafruit.com/product/4424)

Keep JP1223 open for initial tests. Its cross-row pairs 1–2, 3–4 and
5–6 connect 3.3 V, SDA and SCL respectively. Fit all three shunts
together with power removed. Start with a single
bus-powered, 3.3 V device. Qualify total current, bus pull-ups, rise time
and address conflicts before using the display and an accessory together.
Test a conflicting I²C device with the display bus links open.

## Bench checks

In #109, verify the separate display, FX and accessory configurations
before testing them together. Verify pin-for-pin continuity and pin 1
before power. Check display address, left and right digit order, patterns
such as `11`, `18`, and `61`, and visible blanking or ghosting. Measure
refresh, brightness, peak and average current, bus edges and LOW margin
at the Seed. Scope LED7 and both digit anodes after warm-up to check
that the unselected digit stays dark with the leaded Q1232. Verify
C1223 has at least 1 µF effective capacitance at 3.3 V across the
operating range. Test both power orders and isolated power-down. Open the
display bus links when the display rail is off and another bus device
supplies pull-ups. Check for backfeed before combining powered
sections. Check audio and ADC outputs during maximum display activity.
Verify the actual 2521 polarity, usable lead length and small-quantity
order code with a sample. The product panel seating and viewing angle
remain in #20.
[TN0702 switching limits](https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/TN0702-N-Channel-Enhancement-Mode-Vertical-DMOS-FET-Data-Sheet-20005941A.pdf#page=2) ·
[MCP1700 output capacitor requirements](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1700-Data-Sheet-20001826F.pdf#page=13)
