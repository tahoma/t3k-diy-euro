# Fixed Mono and Stereo I/O drafts

T3K Mono is the first hardware build. ST3K Stereo shares the processor and
adds a second audio and bypass path. The KiCad hierarchy follows the Dev v1
sheet order for equivalent circuits. Open either product project and select
a child sheet from **Board overview** or the schematic hierarchy. See the
[inter-board interface](dev-v1-board-interface.md).

| Sheet                      | 6 HP T3K Mono                               | 8 HP ST3K Stereo               |
| -------------------------- | ------------------------------------------- | ------------------------------ |
| Board overview             | Project entry and sheet links               | Project entry and sheet links  |
| Rack power                 | ±12 V input and local 5 V for the processor | Same power circuit             |
| Processing board interface | J1/J2, quiet H17 termination, H19 left open | J1/J2 with both audio channels |
| Left audio                 | IN and OUT                                  | IN.L and OUT.L                 |
| Left bypass controls       | One maintained toggle and gate input        | BYP.L toggle and gate          |
| Right audio                | —                                           | IN.R and OUT.R                 |
| Right bypass controls      | —                                           | BYP.R toggle and gate          |
| Panel ID                   | J2.19 to AGND through 1 kΩ, code 0x1        | 1.8 kΩ, code 0x2               |

- **Mono** [KiCad project](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pro) · [Rack power and interface preview](figures/mono-v1-io-draft.png) · [Left audio preview](figures/product-mono-left-audio-draft.png) · [Bypass preview](figures/product-mono-bypass-draft.png)
- **Stereo** [KiCad project](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pro) · [Rack power and interface preview](figures/stereo-v1-io-draft.png) · [Left audio preview](figures/product-stereo-left-audio-draft.png) · [Right audio preview](figures/product-stereo-right-audio-draft.png)

The signal paths use fixed connections to the codec and the two Seed3
bypass commands. Exposed pads give access to CORE_VIN, DGND, ID sense and
the conditioned bypass commands. The removable shunts, Berg posts and
analog bypass adapter are part of the Dev v1 fixture.
[Dev v1 audio and ID](dev-v1-audio-and-id.md) · [Dev v1 bypass](dev-v1-bypass-controls.md)

## Through-hole package review

Mono v1, Stereo v1 and the shared processing board favor through-hole assembly, including
passives. The captured ID, power and logic passives use axial or radial footprints.
Check component bodies, clipped leads and solder joints against both boards in the stack.
Place the leaded VIN bypass close to the Seed3 supply and return, and qualify its rail
response under #14. The capacitor for optional Panel ID filtering remains DNP.
[Assembly requirements](requirements.md) · [Component drawings](component-datasheets.md)

Mono and Stereo now use **AD823ANZ** for audio and **LM2903P** for bypass. Both use
8-pin through-hole DIP footprints with 7.62 mm row spacing and 2.54 mm pin pitch.
Mono fits one of each. Stereo fits one of each per channel. Dev v1 retains its
OPA1652 and LM393B circuits for bench work. Review the CV package options under
#15/#16/#34 before copying those fixture circuits into the products.

The optional MIDI header is DNP.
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
Review DIP body, solder tails and insertion height during placement.
[Audio design and bench evidence, #17](https://github.com/tahoma/t3k-diy-euro/issues/17)

### Bypass thresholds and timing

The LM2903P keeps the open-collector command, with the rack gate divided and
clamped before its input. Use 4.02 kΩ ±1% at R26/R56 for the gate reference.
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

The **Rack power** sheets use a polarized 10-pin Eurorack inlet, series Schottky
reverse-polarity protection on both analog rails and the RECOM 5 V stage
carried forward from the bench design. Net names AUDIO_±12V indicate the
rail domain. Actual voltages are reduced by protection diode drop. Measure
rail headroom at the target 20 Vpp with load, check dissipation and inrush,
and repeat the partial-power and USB backfeed checks at the processor.
The regulator, rack connector, rail filtering and footprints are still
subject to #14, #17 and #34. [Rack connector orientation](https://doepfer.de/a100_man/A100_bus_orientation.pdf) · [RECOM converter](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf)

The drafts still need Stereo LEFT/MONO normaling, the individual CV cells
and protected SEL.CV/presence, the encoder and the FX/display electronics.
Connector footprints, board placement and routing remain open. ERC and
netlist checks cover these draft connections. They leave electrical
qualification and physical DRC to the assembled boards and routed layouts.
[Bench control sections](dev-v1-control-sections.md)
