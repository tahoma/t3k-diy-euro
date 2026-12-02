# Dev v1 FX, onboard display and I²C accessory bus

Both FX LEDs and the two-digit preset display are on the standalone Dev v1
PCB. The display trial uses a red common-anode Houkem 2521 and a
through-hole MCP23017-E/SP I²C expander. Keep the display and FX links
open for the stock pedal smoke test. #8 and #19 own the product display
architecture and #30 owns the firmware behavior.
[Indicator sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-indicators.kicad_sch) ·
[Indicator and accessory drawing](figures/dev-v1-indicators-onboard-display.png) ·
[Display driver drawing](figures/dev-v1-houkem-display-schematic.png) ·
[Houkem 2521 family](https://www.dghongke.com/product/red-green-yellow-white-025-inch-mini-7-segment-led-display-2-digits) ·
[MCP23017 family](https://www.microchip.com/en-us/product/mcp23017)

| Link   | Seed3 or supply | Purpose                               |
| ------ | --------------- | ------------------------------------- |
| JP1200 | D28/H35         | Left FX command.                      |
| JP1210 | D27/H34         | Right FX command.                     |
| JP1220 | Onboard CTRL_5V | Local display supply.                 |
| JP1221 | D11/H12         | Clock to the onboard display circuit. |
| JP1222 | D12/H13         | Data to the onboard display circuit.  |

The local display circuit uses the through-hole P82B96P to keep the 5 V
display domain and the Seed's 3.3 V I²C domain independently testable.
The expander has 7-bit address `0x20`. Seven 1 kΩ resistors limit
segment current, and two 2N3906BU switches control the digit anodes.
Set the segment latch high before enabling its outputs. Leave both digit
pins as inputs to blank them, then enable one low output per digit.
A blank/write/enable sequence at 100 kHz takes about 0.81 ms per digit,
or 16% bus time at 100 Hz per digit. Provisionally budget 70 mA on
display CTRL_5V, independent of accessory power. Confirm brightness and
current before setting the production refresh rate.

Verify offset LOW on the Seed side, bus rise times and both power orders.
Expander power-on defaults leave the display dark. A Seed-only reset can
leave the display latch active. Blank and initialize on firmware startup.
[P82B96 data sheet](https://www.ti.com/lit/ds/symlink/p82b96.pdf)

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
before testing them together. Measure peak and average display current,
digit blanking, isolated power-up and power-down, bus edges and LOW
margin at the Seed. Check audio and ADC outputs during maximum display
activity. Verify the actual 2521 polarity, usable lead length and
small-quantity order code with a sample. The product panel seating and
viewing angle remain in #20.
