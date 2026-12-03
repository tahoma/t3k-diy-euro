# Dev v1 MIDI and Select Bus receiver

The bench receiver tests how TRS MIDI Type A or Eurorack Select Bus reaches
Seed3 USART1 RX. Standalone Dev v1 has the optional isolated TRS MIDI
receiver and a conditioned Select Bus input onboard. Separate plug-in fixtures
are available for receiver and raw Select Bus tests.
The shared processor uses its #55 DNP JST SH J4. Fit it on a bench unit
when needed, with power off. The production pin allocation, Mono/Stereo
front panels, and J1/J2 interface follow the existing contract.
[ADR 0004](decisions/0004-midi-expansion-reservation.md) ·
[#55](https://github.com/tahoma/t3k-diy-euro/issues/55) ·
[#56](https://github.com/tahoma/t3k-diy-euro/issues/56)

## Standalone Dev v1

The receiver is an optional fit on Dev v1. JP1701 and JP1710 start open.
Fit JP1701 at 1–2 for isolated TRS MIDI Type A or 2–3 for the conditioned
Select Bus stimulus. JP1710 enables local 3.3 V for the MIDI receiver.
D14/H15 sees the selected signal through R4.

Use TP1701 with DGND at TP3 to apply a qualified open-drain stimulus. Check
the idle HIGH and asserted LOW at H15. Raw INT.CV needs its own protected
conditioning before it can drive this test node. The rack power inlet
carries the power rails only.

The optional H11L1M DIP-6 MIDI optocoupler has a local 4.7 kΩ receiver pull-up.
Check turn-on and release timing at the actual 3.3 V supply and pull-up,
and exercise both 3.3 V and 5 V MIDI transmitters. Qualify a through-hole
raw Select Bus conditioner separately under #56.
[H11L1M datasheet](https://www.onsemi.com/pdf/datasheet/h11l3m-d.pdf)

Confirm the TRS jack mapping, isolation, 31,250 bit/s timing and the
10 mA supply allowance in #109. For Select Bus, measure loading, leakage,
thresholds and both power orders before a rack connection.
[MIDI sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-midi.kicad_sch) ·
[Current optional receiver drawing](figures/dev-v1-midi-select-bus-post-only.png) ·
[Earlier raw conditioner drawing](figures/dev-v1-onboard-select-bus-draft.png)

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
