# Dev v1 MIDI and Select Bus receiver

The bench receiver tests how TRS MIDI Type A or Eurorack Select Bus reaches
Seed3 USART1 RX. Standalone Dev v1 has the optional isolated TRS MIDI receiver
and a protected, receive-only Select Bus conditioner onboard. Separate plug-in
fixtures are available for tests of the mated Processing board.
The shared processor uses its #55 DNP JST SH J4. Fit it on a bench unit
when needed, with power off. The production pin allocation, Mono/Stereo
front panels, and J1/J2 interface follow the existing contract.
[ADR 0004](decisions/0004-midi-expansion-reservation.md) ·
[#55](https://github.com/tahoma/t3k-diy-euro/issues/55) ·
[#56](https://github.com/tahoma/t3k-diy-euro/issues/56)

## Standalone Dev v1

The receiver is an optional fit on Dev v1. JP1701, JP1702, JP1710, JP1720 and
JP1721 start open. Fit JP1701 at 1–2 for isolated TRS MIDI Type A or 2–3
for conditioned Select Bus. Fit JP1710 to enable local 3.3 V for either receiver.
D14/H15 sees the selected signal through R4. Keep both sources isolated
during stock pedal bring-up.

For a conditioned external stimulus, leave JP1721 open and use TP1701 with
DGND at TP3. Check idle HIGH and asserted LOW at H15. For receive-only rack
tests, pins 13–14 of 16-pin J5 bring `INT.CV` to JP1720. Fit JP1720 to
enable the protected input, then JP1721 to connect the conditioner's
open-drain output to the receiver. The rack `INT.GATE` pair is unused.
Use a bus segment assigned to Select Bus traffic for this experiment.
[Doepfer bus orientation](https://doepfer.de/a100_man/A100_bus_orientation.pdf) ·
[Make Noise Select Bus](https://www.makenoisemusic.com/wp-content/uploads/2024/03/tempimanual.pdf#page=32)

At 5 V, the prototype divider loads `INT.CV` by 290 kΩ, or about 17 µA.
Its first two series resistors limit worst-case clamp current to 76 µA
at ±15 V with 1% resistors. The ground-referenced 1N3595 and second divider
limit negative pin voltage, and a +15 V input gives about 1.14 V at the
LM2903P input. Calculated thresholds at nominal parts and 5 V are 2.13 V
rising and 1.79 V falling. For a 4.75–5.25 V rail, 1% resistors and worst-case
comparator and diode leakage allowances, the calculated thresholds are
1.62–2.71 V rising and 1.29–2.36 V falling. The MOSFET output sinks the receiver's local
pull-up. Verify clamp voltage and leakage over temperature, released idle,
and 32 µs bit timing on the assembled receiver.
[LM2903P datasheet](https://www.ti.com/product/LM2903/part-details/LM2903P) ·
[1N3595 datasheet](https://www.onsemi.com/pdf/datasheet/1n3595-d.pdf)

The optional H11L1M DIP-6 MIDI optocoupler has a local 4.7 kΩ receiver pull-up.
Check turn-on and release timing at the actual 3.3 V supply and pull-up,
and exercise both 3.3 V and 5 V MIDI transmitters.
[H11L1M datasheet](https://www.onsemi.com/pdf/datasheet/h11l3m-d.pdf)

Confirm the TRS jack mapping, isolation, 31,250 bit/s timing and the
10 mA supply allowance in [#109](https://github.com/tahoma/t3k-diy-euro/issues/109).
For Select Bus, measure loading, leakage, thresholds, and fault recovery with
the board powered and unpowered. Exercise both attachment orders with a
current-limited substitute source before connecting a shared rack bus. Capture
the raw input, conditioned edge timing and H15 serial stream, then verify the
receiver releases when the on-board source is disconnected.
[MIDI and Select Bus sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-midi.kicad_sch) ·
[Raw Select Bus conditioner drawing](figures/dev-v1-raw-select-bus.png)

### TRS MIDI plug presence

J1701 is a right-angle Same Sky `SJ3-35063BG`. Its isolated normally open
contact on pins 5 and 6 closes on plug insertion. Pins 2 and 3 carry the
Type A ring and tip current loop through the optocoupler. Leave sleeve pin 1
and the tip normal on pin 4 open. The two detect terminals stay on the
local logic side of the MIDI isolation boundary. The plug enters from the
left edge of the PCB. The jack's molded nose clears the board edge by a
nominal 0.25 mm where it extends below the top surface. Check that fit
before soldering the prototype.
[Same Sky contact and mounting drawing](https://jp.sameskydevices.com/product/resource/sj3-3506x.pdf#page=2)

With JP1710 fitted, R1706 feeds the switch from `MIDI_LOCAL_3V3` through
1 kΩ. R1707 pulls `MIDI_PRESENT_RAW` low through 10 kΩ. Closing the switch
raises it to 3.0 V nominal. C1702 forms a 100 µs nominal release time
constant with R1707. Qualify bounce separately in firmware.

JP1702 connects `MIDI_PRESENT_RAW` to Seed3 D6/H7 and J8.2. It sits near J8
with an approximately 8 mm branch from SPI3 MOSI. Leave the shunt
off for initial bring-up and SPI3 tests. For the MIDI experiment, configure
D6 as an input and disconnect any other use of J8.2 before fitting the shunt
with power off. D14/H15 continues to carry the selected UART data path through
JP1701.
[Seed3 bench breakouts](dev-v1-bringup.md#seed3-bench-breakouts)

In [#109](https://github.com/tahoma/t3k-diy-euro/issues/109), verify the detect
contact changes with a floating TRS plug and with an idle, powered MIDI source.
Measure both logic levels and check partial insertion, withdrawal and bounce.
Verify continuity through JP1702 with its shunt fitted and isolation with it
open. Inspect the assembled jack and U1701 socket and check tip/ring isolation
from local logic in both plug states. Confirm UART receive with 3.3 V and 5 V MIDI
transmitters while exercising plug detection.

For future control arbitration in [#56](https://github.com/tahoma/t3k-diy-euro/issues/56),
qualify the detection edge before using it to release MIDI ownership. A
confirmed unplug returns each MIDI-controlled parameter to its patched CV or
current knob position, with the usual control smoothing. Exercise unplug during a CV patch,
including patched 0 V, and with the CV jack empty. Test the feature with a
development firmware build that reads D6.

## Standalone plug-in fixtures

- [Receiver KiCad project](../../hardware/eurorack/dev-v1-io/optional-midi-receiver/t3k-euro-dev-v1-midi-receiver.kicad_pro) · [Preview](figures/dev-v1-midi-receiver-draft.png)
- [Raw Select Bus conditioner KiCad project](../../hardware/eurorack/dev-v1-io/optional-midi-receiver/t3k-euro-dev-v1-select-bus-conditioner.kicad_pro) · [Preview](figures/dev-v1-select-bus-conditioner-draft.png)
- [Shared processor project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro), **Seed3 carrier and power** · [Draft preview](figures/processor-stereo-id-draft.png)

Both bench fixtures use leaded 100 nF supply bypass capacitors. Before building, check
through-hole or preassembled options for the active stages. Qualify MIDI input current
and timing, Select Bus leakage, and powered-off isolation before substituting parts.
Review J3 and processor J4 as a mating pair if changing connector families.
[Dev v1 assembly requirements](requirements.md)

| Receiver JP1 | Selected input         | What reaches Seed3                                                               |
| ------------ | ---------------------- | -------------------------------------------------------------------------------- |
| Open         | No receiver selected   | Processor R5 biases H15 / D14 high                                               |
| 1–2          | Isolated TRS MIDI      | TLP2361 output, idle high                                                        |
| 2–3          | Conditioned Select Bus | Local 3.3 V Schmitt-buffer output, idle high when conditioned source is released |

Use one shunt, with all sources off. J4.1 is DGND, J4.2 is 3.3 V
MIDI_RX_EXP and J4.3 is +3V3_EXP. The processor uses a 1 kΩ input series
resistor, 100 kΩ idle pull-up to Seed3 digital 3.3 V, and a link in the
expansion supply for bench measurement. The receiver uses another series
resistor from each source to the selector. Budget the receiver against
the reserved 10 mA digital rail and measure the fitted load and transients.
Keep raw MIDI current-loop or rack signals outside the 3.3 V RX header.

TRS MIDI uses the Type A pin assignment. The ring sources current through
220 Ω into the optocoupler LED, the tip sinks it, and the sleeve stays
isolated from the local logic. A reverse diode protects the LED against
reverse bias. Test with both 3.3 V and 5 V transmitters.
[MIDI Association TRS wiring](https://midi.org/specification-for-use-of-trs-connectors-with-midi-devices) ·
[Toshiba TLP2361](https://toshiba.semicon-storage.com/info/TLP2361_datasheet_en_20260309.pdf?did=14229&prodName=TLP2361)

The Select Bus bench receiver expects a ground-referenced open-drain
conditioned signal on keyed J2.2, with J2.1 DGND. Its 10 kΩ pull-up
and SN74LVC1G17 buffer are local. The active-low serial stream is
31,250 bit/s. Bring raw INT.CV and rack ground to the dedicated
receive-only bench conditioner through an identified breakout. Isolate
that CV line from other CV drivers. The product rack connector and bus
contacts have no Select Bus assignment.
[Make Noise René, Select Bus and receiver circuit](https://www.makenoise-manuals.com/rene/rene-manual.pdf#page=32) ·
[Expert Sleepers Select Bus breakout](https://www.expert-sleepers.co.uk/selectbusbreakout.html) ·
[TI SN74LVC1G17](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf)

The raw conditioner takes a separate, current-limited +5 V supply at
J2.2 and DGND at J2.1. Raw INT.CV enters J1.2 with J1.1 as its rack return.
The divider loads the bus by about 2.33 MΩ and applies no pull-up. The
provisional thresholds are approximately 2.16 V rising and 1.85 V falling.
The conditioned J3 output sinks the receiver's local pull-up only, with
no supply transferred over the grounded logic link. A source-less raw
bus can read as a continuous LOW. Remove receiver JP1 to park Seed3 RX
high when bench work is idle.

Capture idle, edges and decoded bytes at the source, conditioned output
and H15. With 0x55 or equivalent repetitive traffic, measure bit width
and startup/unpowered behavior. Exercise both single-source selections
and the open selector. For Select Bus, scope actual idle/mark polarity,
loading, release and unpowered injection on the shared bus before
enabling UART reception. Exercise both source types with bench UART
logging while leaving production preset, CV ownership and USB behavior
with their existing owners.

Probe the high-impedance sense node with a low-capacitance probe. The
roughly 283 kΩ source impedance gives a nominal 2.8 µs time constant
with 10 pF before comparator and interconnect delays. Check alternating
bit patterns on the populated bus and sweep fault voltages with the
conditioner both powered and off before connecting a rack. Validate
threshold variation, current into the unpowered conditioner and recovery
after faults. The nominal thresholds and protection have schematic
evidence only.
