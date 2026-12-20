# Fixed Mono and Stereo I/O drafts

euT3K Mono is the first product build. euT3Ks Stereo shares the processor and adds a second audio
and bypass path. Advance all three product PCB designs alongside single-board Dev v1.
The KiCad hierarchy follows the mated Dev sheet order for equivalent circuits. Open either product project and select
a child sheet from **Board overview** or the schematic hierarchy. See the
[inter-board interface](dev-v1-board-interface.md).

The schematic scope applies to the 8 HP euT3K Mono and 10 HP euT3Ks Stereo targets. Use the physical pad numbers in the
[three-mate map](dev-v1-board-interface.md#draft-numbered-pinout).

| Sheet                      | euT3K Mono                            | euT3Ks Stereo                    |
| -------------------------- | ------------------------------------- | -------------------------------- |
| Board overview             | Project entry and sheet links         | Project entry and sheet links    |
| Processing board interface | Panel power, J1.3 grounded, J1.7 open | Panel power and both rack paths  |
| Left audio jacks           | IN and OUT                            | IN.L and OUT.L                   |
| Left bypass controls       | One maintained toggle and gate input  | BYP.L toggle and gate            |
| Right audio jacks          | —                                     | IN.R and OUT.R                   |
| Right bypass controls      | —                                     | BYP.R toggle and gate            |
| Panel ID                   | J1.19 to AGND through 1 kΩ, code 0x1  | 1.8 kΩ, code 0x2                 |
| SEL encoder                | A, B and push contacts to J2.7–9      | A, B and push contacts to J2.7–9 |

- **Mono** [KiCad project](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pro) · [Processor interface](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-processor-interface.kicad_sch) · [Left audio](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-audio-left.kicad_sch) · [Bypass](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-bypass-left.kicad_sch)
- **Stereo** [KiCad project](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro) · [Processor interface](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-processor-interface.kicad_sch) · [Left audio](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-audio-left.kicad_sch) · [Right audio](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-audio-right.kicad_sch)

The left audio jacks connect to the AD823 stage on the common processor. Stereo
uses a separate AD823 on its I/O board for the right jacks. Gate/toggle qualifiers
stay on the I/O boards. Stereo adds the right bypass receiver and sends its
open-drain signal back to the processor through J2.13. The processor supplies the bipolar rails and regulated +5 V.
The bench designs add raw audio shunts, Berg posts and independent bypass command links.
[Audio layout](left-audio-path.md) · [Stereo active stage](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-audio-right-stage.kicad_sch) · [Dev v1 bypass](dev-v1-bypass-controls.md)

## Package review

The current v1 product schematics carry **AD823ARZ-R7** audio and
**LM2903DR** gate comparator candidates in 1.27 mm-pitch SOIC-8. They
carry forward the matching circuit and pin numbers from the reviewed
through-hole and Dev v2 package trials. The left amplifier sits on the
Processor. Dev v2 and Stereo add the right amplifier on their I/O board.
Each gate channel uses one comparator on its I/O board. The left
2N7002 receiver stays on the Processor. Dev v2 and Stereo carry the
right receiver on their I/O boards.
[Product layout decision](decisions/0011-single-product-v1-layouts.md)

Keep the rack converter, fitted connectors, controls and jacks through-hole.
Processing carries SMT on F.Cu and the product I/O boards carry SMT on B.Cu.
The [routed layouts](board-mockups.md#native-product-placement) have zero opens.
Recheck the display, exact stock cable and mechanical access before fabrication.

J3.11 and J3.13 carry dedicated future MIDI RX and plug-detect logic.
V1 leaves the panel receiver unpopulated. Verify all three through-hole
[connector pairs](dev-v1-board-interface.md#numbering-and-mating) on the mating coupon.

### Audio headroom and loading

Each driver must produce ±10.082 V to deliver 20 Vpp into 10 kΩ behind the
82 Ω output resistor. The load and the feedback resistor draw about 1.10 mA
peak together. ADI's AD823 data shows typical 80 mV rail loss at ±2 mA on
±15 V supplies. The OPA2134PA comparison budgets about 1.2 V typical positive
rail loss at 10 kΩ. This difference matters after the rack tolerance and
series protection drop. A 20 Vpp, 20 kHz sine at the jack requires about
1.27 V/µs at the amplifier. The AD823's ±15 V table gives 17 V/µs minimum
under its stated step conditions.
[AD823 data](https://www.analog.com/media/en/technical-documentation/data-sheets/ad823.pdf) ·
[OPA2134 comparison](https://www.ti.com/lit/ds/symlink/opa2134.pdf)

With 10 kΩ in parallel with 2 nF at the jack, the datasheet-based model
produced 19.996 Vpp at 1 kHz and 19.57 Vpp at 20 kHz with the same 1.008 V
peak DAC stimulus. A 1.026 V peak stimulus at 20 kHz brought the output to
19.92 Vpp. At the proposed ±10.95 V at the IC, a separate swing check with
250 mV rail loss leaves about 0.61 V to clipping at the required peak. The
model omits converter response, device distortion and cable-load stability.
[Output-stage ngspice deck](../../hardware/eurorack/product-io-verification/audio-output.cir)

On the first hardware, measure the diode drop and rail minimum, 20 Vpp
headroom, THD+N, noise, dry gain and polarity, and ringing with cable loads.
Check ±15 V input faults, startup and partial-power injection before attaching
Seed3. The AD823's typical 80/60 mA source/sink short currents at ±15 V
would dissipate about 0.52/0.30 W in 82 Ω. Qualify the resistor and amplifier
with current-limited, timed tests before accepting output short behavior.
Check soldering and rework access for each package and repeat the noise,
headroom and load-stability measurements with the final decoupling and
return placement.
[Audio design and bench evidence, #17](https://github.com/tahoma/t3k-diy-euro/issues/17)

### Bypass thresholds and timing

The LM2903 senses the divided and clamped panel gate. The panel inverter
sends a bounded 0–5 V PROCESS command over J2.12. The common processor receiver
sinks the Seed3 bypass pin locally. Use 4.02 kΩ ±1% at R26/R56 for the gate reference.
Moving the 4.7 kΩ to R33/R63 limits current into the grounded input of the
unused half. The second input retains the reference and the output is open.
This follows TI's comparator input guidance.
[LM2903P](https://www.ti.com/product/LM2903/part-details/LM2903P) ·
[TI application guidance, §9.1](https://www.ti.com/lit/an/snoaa35f/snoaa35f.pdf)

An independent corner calculation covers 4.70–5.30 V control power,
0–1 kΩ gate source, ±1.65% resistor variation including temperature,
±20% gate capacitor, ±15 mV comparator offset, 0–500 nA input bias and
up to 5 µA BAT46 reverse leakage. Across those corners, rising trips are
1.43–2.94 V, falling trips 1.09–2.48 V, and paired hysteresis is at least
0.33 V. The calculated RC-only crossings for 1 V ↔ 3 V steps are at most
82 µs rising and 76 µs falling. The BAT46 leakage bound applies through
60 °C diode junction temperature at the modeled trip point. Qualify actual
5 V rail limits, 1 ms highs and lows, 2 ms audible onset, floating/insertion
behavior, power ramps and ±15 V fault recovery on the assembled hardware.
[BAT46 data](https://www.vishay.com/docs/85662/bat46.pdf) ·
[Reproducible corner check](../../hardware/eurorack/product-io-verification/bypass-corners.py) ·
[Bypass design and bench evidence, #18](https://github.com/tahoma/t3k-diy-euro/issues/18)

**Rack power** on the processor carries the polarized rack inlet, Schottky rail
protection and RECOM 5 V stage. Its rack-derived feed reaches Seed3 H39 through
D83. Seed3 H18 connects directly to the left output stage. Use standalone Dev v1
for selectable supply and isolated left-driver tests. Measure both rails with the
fitted panel, analog headroom, dissipation, inrush and USB backfeed. The processor's
39 mm width, rack ribbon and through-hole stack need an assembled fit check.
[Product rack-power checkout](dev-v1-board-interface.md#product-rack-power-checkout)

The [routed CV and display circuits](two-board-cv-feasibility.md) share the
same connector map. The SEL encoder contacts on
[Mono](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-sel-encoder.kicad_sch) and
[Stereo](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-sel-encoder.kicad_sch)
connect to the shared Processing board.

## Processor identity provision

The [Seed3 carrier sheet](../../hardware/eurorack/processor/t3k-euro-processor-carrier.kicad_sch)
connects physical H32 (D25/A10) to J3.14 on `EXP_GPIO_D25`. Populate R7 with
10 kΩ ±1% from Seed3 H21/3V3A. Leave the R8 coding position open to select
baseline Processor ID `0x0`. R8 returns to local AGND when a later coding
resistor is fitted. Both use hand-solderable 0603 lands on the F.Cu assembly
face.

With R8 open and D25 driven LOW by the stock pedal LED output, the added
pull-up current is 0.33 mA nominal and at most 0.364 mA using a 3.6 V
upper-bound rail and a −1% resistor. With D25 in high impedance, R7
biases it near H21 voltage. The actual H21-to-ADC reference relationship,
acquisition time and leakage under both power sources need qualification
before enabling startup decoding. Keep the A0–A7 scan and the A7 front-end
divider independent. Future SPI must qualify CS inactive levels and
both directions of partial-power loading with the actual peripheral.
[ADR 0009](decisions/0009-processor-id-on-spi-select.md) ·
[STM32H750 electrical characteristics](https://www.st.com/resource/en/datasheet/stm32h750vb.pdf)
