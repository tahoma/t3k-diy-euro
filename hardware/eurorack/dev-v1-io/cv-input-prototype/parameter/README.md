# Protected parameter CV prototype

This [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) bench fixture
captures one normalled pot/CV cell and its processor-side ADC isolation.
Open [the KiCad project](parameter.kicad_pro) for the bench/ADC sheet,
[parameter circuit](parameter-cell.kicad_sch), and
[pot reference supply](pot-references.kicad_sch). The populated resistor
values are for GAIN. Change the listed resistors and JP1 together to test LOW
with the same circuit. The six product channels and the separate SEL.CV
circuit have their own downstream integration.

![Normalled parameter CV circuit](figures/parameter-cell.png)

[Bench and ADC isolation](figures/bench-and-adc-interface.png) ·
[Pot references and range shunt](figures/pot-references.png)

## Transfer and protection

J101 tip opens the normal contact and selects the patch, including 0 V.
With the jack empty, the normal contacts select the current pot position.
The OPA2197 drives the normal contact through 2.20 kΩ. The pot references
compensate for that resistor's nominal loading. Confirm the real jack's
contact order, including a brief overlap or tip-to-sleeve short, and measure
the Alpha pot's taper. A 20.1 V difference across 2.20 kΩ limits a normal
contact overlap to about 9.2 mA.

| Build                        | Pot low via JP1 | R107     | R109     | R110     | Nominal prefilter output for loaded jack voltage \(V\)    |
| ---------------------------- | --------------- | -------- | -------- | -------- | --------------------------------------------------------- |
| Unipolar GAIN / THLD / VOL   | AGND            | 66.5 kΩ  | 10.5 kΩ  | 16.9 kΩ  | 0.19296 + 0.48387 × V, from 0.193 to 2.612 V              |
| Bipolar LOW / MID / HIGH     | −5.11 V         | 28.7 kΩ  | 11.8 kΩ  | 13.7 kΩ  | 1.43018 + 0.24478 × V, from 0.206 to 2.654 V              |

J101 has 99.68 kΩ nominal small-signal input impedance with the front
switch on and a small 0.169 V open-circuit bias from the level shift.
A 1 kΩ patch source sees about 48 mV of loading at +5 V. Calibrate using
the measured voltage at the jack and quantify the source dependence
separately. The loaded pot endpoints are nominally +5.004 V and −4.996 V
with ±5.1105 V references. An AGND-connected pot endpoint reads about
3.7 mV at the jack before calibration. The selected parameter span is
independent of the eventual software smoothing law.

The raw input divider limits the ADG source pin to ±2.82 V for sustained
±15 V with the switch open. The enabled network keeps the OPA2320
noninverting input at 0.417–2.314 V in that fault sweep. ADG blocks the
source when its supply is absent. A drain-side 47 kΩ shunt keeps the
independently powered 2.5 V bias from imposing more than about 0.49 V
on the drain when the ±12 V rails are absent. The OPA2320 uses a 2.8 V
supply, and its saturated output is still within the powered ADC's range.
The front comparator enables the ADG only when the ±12 V window is valid.
Its complementary output shunt grounds the filtered signal during
analog rail loss with the 5 V analog service supply still powered.

The TMUX1574 runs from Seed H21/3V3A. Below the supervisor threshold,
it grounds the ADC when the switch itself can operate. When the processor
rail is off, its signal path has powered-off isolation and R7 discharges
the ADC node. The 100 nF filter is on the front side of that isolation
boundary. Initial calibration uses the endpoints and EQ midpoint measured
at J5 with the actual converter. The firmware should clamp after applying
the calibrated transfer. Check the real VDDA, acquisition time, reference
tracking and scan memory before choosing a conversion configuration.

## Bench checks

1. Leave the Seed disconnected. Use current-limited ±12 V and +5 V on
   the analog fixture and an independent 3.3 V at the mock Seed supply.
   Check the pot references, both rail qualifiers, and the unpowered ADC
   node before applying a patch. Check that the regulated 2.8 V upper
   limit stays below the lowest measured valid Seed analog rail.
2. With each stuffing option, record loaded jack voltage and J5 for the
   pot sweep and CV sweep across its musical range. Test 0 Ω, 100 Ω and
   1 kΩ CV sources. Patch at 0 V with the pot set high. Observe the normal
   contact, filtered output, and return to the pot on removal. Probe
   overload recovery, channel noise, and step settling. Discover and label
   the normal contact and clockwise pin of the physical jack and pot.
3. Test sustained +15 V and −15 V, insertion/removal, and both signs of
   a rapid fault recovery with both supplies active, core-only, I/O-only,
   and all off. Include loss of either bipolar rail and slow/unequal ramps
   while the +5 V fixture input remains on. Record injected currents
   and rail rise with the source still attached. Verify there is no
   unsafe ADC voltage, false enable, or meaningful phantom rail power.
4. After bench qualification, repeat at the Seed pin during the normal
   multi-channel scan. Check acquisition kick and release, rail/temperature
   drift, and actual 95% settling. The circuit filter's response and
   software settling are separate measurements.

Run the nominal model and the schematic checks from a temporary copy.

```sh
ngspice -b parameter-cell.cir
kicad-cli sch erc --exit-code-violations parameter.kicad_sch
kicad-cli sch export netlist --format kicadxml -o /tmp/t3k-parameter.xml parameter.kicad_sch
```

KiCad 10.0.8 ERC reports zero errors and warnings across three sheets.
The nominal ngspice deck models hardware selection and both power-domain
switches. With a 1 kΩ CV source, it reports about 0.192/2.563 V for
unipolar 0/+5 V, 0.217/1.416/2.616 V for bipolar −5/0/+5 V, and 0.020
to 2.752 V across the ±15 V sweep. A full unipolar step takes about 0.15 ms
to reach the nominal analog settling threshold. The rail-fault portion
illustrates the intended switch states. It models ideal contacts and
behavioral amplifiers, omitting physical leakage, slew and phase response,
ADC kicks, contact bounce and supply ramps.

## Parts for this fixture

| Part                         | Function                                               | Reference                                                                                                                                                                                                |
| ---------------------------- | ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Qingpu WQP-WQP518MA          | Board-mounted tip-normalled TS jack.                   | [Drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf)                                                                                                                     |
| Alpha RD901F-40-15F-B10K     | 10 kΩ linear pot.                                      | [Drawing](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5)                                                                                                                         |
| ADG5412FBRUZ-RL7             | Fault-protected front switch, 0.65 mm TSSOP.           | [Datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/adg5412f_5413f.pdf) · [Cut tape](https://www.digikey.com/en/products/detail/analog-devices-inc/ADG5412FBRUZ-RL7/5011525) |
| OPA2197IDR / OPA2320AIDR     | ±12 V pot buffer and 2.8 V scale/offset amplifier.     | [OPA2197](https://www.ti.com/lit/ds/symlink/opa2197.pdf) · [OPA2320](https://www.ti.com/lit/ds/symlink/opa2320.pdf)                                                                                      |
| TPS7A2028PDBVR               | Local 2.8 V regulator, supplied from bench +5 V.       | [Datasheet](https://www.ti.com/lit/ds/symlink/tps7a20.pdf)                                                                                                                                               |
| REF3125AIDBZR / REF5050AIDR  | 2.5 V amplifier setting and 5 V pot references.        | [REF3125](https://www.ti.com/lit/ds/symlink/ref31.pdf) · [REF5050](https://www.ti.com/lit/ds/symlink/ref50.pdf)                                                                                          |
| TPS3700DDCR / BAT46          | Analog rail window and negative-sense clamp.           | [TPS3700](https://www.ti.com/lit/ds/symlink/tps3700.pdf) · [BAT46](https://www.vishay.com/docs/85662/bat46.pdf)                                                                                          |
| SN74LVC1G04DBVR / AO3400A    | Rail-invalid output shunt.                             | [Inverter](https://www.ti.com/lit/ds/symlink/sn74lvc1g04.pdf) · [MOSFET](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf)                                                           |
| TPS3808G33DBVR / TMUX1574PWR | Processor voltage supervisor and ADC isolation.        | [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf) · [TMUX1574](https://www.ti.com/lit/ds/symlink/tmux1574.pdf)                                                                                    |

This is a bench schematic. The exact jack footprint, fixture construction,
production reference sharing, parts cost, and measured protection remain
open before replicating the cell.
