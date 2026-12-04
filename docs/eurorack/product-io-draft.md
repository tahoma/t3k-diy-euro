# Fixed Mono and Stereo I/O drafts

euT3K Mono is the first product build. euT3Ks Stereo shares the processor and adds a second audio
and bypass path. Advance all three product PCB designs alongside single-board Dev v1.
The KiCad hierarchy follows the mated Dev sheet order for equivalent circuits. Open either product project and select
a child sheet from **Board overview** or the schematic hierarchy. See the
[inter-board interface](dev-v1-board-interface.md).

The schematic scope applies to the 8 HP euT3K Mono and 10 HP euT3Ks Stereo targets. The native
board outlines must be updated from the compact placement drafts.

| Sheet                      | euT3K Mono                            | euT3Ks Stereo                     |
| -------------------------- | ------------------------------------- | --------------------------------- |
| Board overview             | Project entry and sheet links         | Project entry and sheet links     |
| Processing board interface | Panel power, J2.3 grounded, J2.7 open | Panel power and both rack paths   |
| Left audio jacks           | IN and OUT                            | IN.L and OUT.L                    |
| Left bypass controls       | One maintained toggle and gate input  | BYP.L toggle and gate             |
| Right audio jacks          | —                                     | IN.R and OUT.R                    |
| Right bypass controls      | —                                     | BYP.R toggle and gate             |
| Panel ID                   | J2.19 to AGND through 1 kΩ, code 0x1  | 1.8 kΩ, code 0x2                  |
| SEL encoder                | A, B and push contacts to J1.9–11     | A, B and push contacts to J1.9–11 |

- **Mono** [KiCad project](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pro) · [Connector preview](figures/mono-v1-io-draft.png) · [Left audio preview](figures/product-mono-left-audio-draft.png) · [Bypass preview](figures/product-mono-bypass-draft.png)
- **Stereo** [KiCad project](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro) · [Connector preview](figures/stereo-v1-io-draft.png) · [Left audio preview](figures/product-stereo-left-audio-draft.png) · [Right audio preview](figures/product-stereo-right-audio-draft.png)

The left audio jacks connect to the AD823 stage on the common processor. Stereo
uses a separate AD823 on its I/O board for the right jacks. Gate/toggle qualifiers
stay on the I/O boards. Stereo adds the right bypass receiver and sends its
open-drain signal back to the processor through J1.15. The processor supplies the bipolar rails and regulated +5 V.
The bench designs add raw audio shunts, Berg posts and independent bypass command links.
[Audio layout](left-audio-path.md) · [Stereo active stage preview](figures/product-stereo-right-audio-stage-draft.png) · [Dev v1 bypass](dev-v1-bypass-controls.md)

## Package review

The current v1 product schematics carry **AD823ARZ-R7** audio and
**LM2903DR** gate comparator candidates in 1.27 mm-pitch SOIC-8. They
carry forward the matching circuit and pin numbers from the reviewed
through-hole and Dev v2 package trials. The left amplifier sits on the
Processor. Dev v2 and Stereo add the right amplifier on their I/O board.
Each gate channel uses one comparator on its I/O board. The left
2N7000 receiver stays on the Processor. Dev v2 and Stereo carry the
right receiver on their I/O boards.
[Product layout decision](decisions/0011-single-product-v1-layouts.md)

Keep the rack converter, fitted connectors, controls and jacks through-hole.
The captured ID, power and logic passives still use axial or radial footprints.
Processing and Mono have the reviewed SOIC candidates in the PCB drafts.
Stereo has the candidates in the schematic and needs native placement.
The package replay keeps every schematic pin-to-net assignment across
84 Processing nets, 49 Mono nets and 69 Stereo nets. KiCad 10.0.8 reported
zero configured ERC and no added physical DRC or parity findings. The
Processor and Mono layouts still have 123 and 69 unrouted connections.
Stereo retains its outline and 76 missing-footprint findings.

Place the VIN bypass close to the Seed3 supply and return and qualify its rail
response under #14. The optional Panel ID capacitor is DNP. Compare compact
passives and check routing and hand-solder access under #35. Review the CV
circuits and packages under #15/#16/#34 before integrating them.
[Assembly requirements](requirements.md) · [Component drawings](component-datasheets.md)

J1 carries dedicated future MIDI RX and plug-detect logic. V1 leaves the panel receiver unpopulated.
J1/J2 use the [common through-hole mating plan](dev-v1-board-interface.md#numbering-and-mating).
Their footprints remain open pending part selection and stack verification.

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
sends a bounded 0–5 V PROCESS command over J1. The common processor receiver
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
28 mm width, rack ribbon access and through-hole stack need #20/#35 clearance.
[Product rack-power checkout](dev-v1-board-interface.md#product-rack-power-checkout)

The drafts still need Stereo LEFT/MONO normaling, the individual CV cells
and protected SEL.CV/presence, the encoder footprint and the FX/display electronics.
The product boards carry only the encoder contacts. See the
[Mono](figures/mono-v1-sel-encoder-draft.png) and
[Stereo](figures/stereo-v1-sel-encoder-draft.png) contact sheets.
Connector footprints, board placement and routing remain open. ERC and
netlist checks cover these draft connections. They leave electrical
qualification and physical DRC to the assembled boards and routed layouts.
[Bench control sections](dev-v1-control-sections.md)

## Processor identity provision

The [Seed3 carrier sheet](../../hardware/eurorack/processor/t3k-euro-processor-carrier.kicad_sch)
connects physical H32 (D25/A10) to J1.30 on `EXP_GPIO_D25`. Populate R7 with
10 kΩ ±1% from Seed3 H21/3V3A. Leave the R8 coding position open to select
baseline Processor ID `0x0`. R8 returns to local AGND when a later coding
resistor is fitted. Both use hand-solderable 0603 lands on the F.Cu assembly
face. The lands are near H32 in the unrouted compact KiCad draft. Preserve the
same placement intent when moving to the wider outline in #35.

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
