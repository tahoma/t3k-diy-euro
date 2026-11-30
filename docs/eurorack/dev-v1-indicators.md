# Dev v1 FX and display bench interface

This [Dev v1 sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-indicators.kicad_sch)
uses separate transistor sinks for the two active-HIGH FX LEDs and a reversible
3.3 V I²C display connection. The displayed information and product module
remain with [#8](https://github.com/tahoma/t3k-diy-euro/issues/8) and
[#19](https://github.com/tahoma/t3k-diy-euro/issues/19).
[Sheet preview](figures/dev-v1-indicators-draft.png)

| Link   | Seed3 or supply     | Purpose                                                   |
| ------ | ------------------- | --------------------------------------------------------- |
| JP1200 | D28/H35             | Left FX LED command.                                      |
| JP1210 | D27/H34             | Right FX LED command.                                     |
| JP1220 | Protected CTRL_5V   | Power for the dedicated MCP1700 display regulator.         |
| JP1221 | D11/H12             | Seed3 I²C clock through the powered-off-safe buffer.      |
| JP1222 | D12/H13             | Seed3 I²C data through the powered-off-safe buffer.       |

Start with all links open. Stock pedal firmware drives D27 and D28 with its
existing LED semantics, so leave both FX links open during the stock smoke
test. J1220 pins 1–4 are SCL, SDA, 3.3 V out and DGND. Use a display powered
by that port and connect with both domains off. The TCA9800 keeps the Seed
side on its B port with internal bias. Leave MCU and external B-side pull-ups
off. Use the display's 3.3 V pull-ups on side A or the optional local pair
after checking the combined resistance and rise times. Use 100 kHz for the
initial bench exerciser. [TCA9800 data sheet](https://www.ti.com/lit/ds/symlink/tca9800.pdf)

A stock Adafruit 4440 OLED on a 4424 PH-to-SH harness can exercise the bus and
the power boundary. Use the accepted two-digit panel plan for product
mechanical work. Allow 50 mA for the trial display plus the regulator and
about 8 mA for both FX LEDs on CTRL_5V. Separately screen a 3 mA total load on
Seed3 digital 3.3 V for the buffer and GPIO drives. These allowances require
measurement. [Display module](https://www.adafruit.com/product/4440) ·
[Stock cable](https://www.adafruit.com/product/4424)

For #109, check both power orders and source removal before use with the
other bench circuits. Measure backfeed, low and high I²C margins, edges,
display inrush and steady brightness current. Measure noise at audio and
control outputs during maximum intended update activity, check both LEDs
against actual processing, and record the default-open behavior. Review the
provisional fine-pitch buffer and its assembly before fitting it.
