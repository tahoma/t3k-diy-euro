# Dev v1 buffered SEL.CV coupon

This schematic for [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) tests the separate 2.2 MΩ SEL.CV conditioner and cable detection for A6 and D26. It uses a switched mono jack and has independent Seed-facing links. The electrical design is provisional. PCB layout, assembly, and the acceptance measurements are pending.

[KiCad project](t3k-euro-dev-v1-selector-cv.kicad_pro) · [Schematic](t3k-euro-dev-v1-selector-cv.kicad_sch) · [Schematic preview](selector-schematic.png) · [Nominal calculation](verify_selector_cv.py)

## Circuit and connection

U3A keeps the summing node near 1.800 V, so the 2.20 MΩ resistor defines the tip's incremental impedance. D2 is a pair of antiparallel low-leakage diodes between the summing node and that bias. The nodes sit at the same nominal voltage in the musical range. U3A maps the tip voltage to `2.700 V − 0.500 × VTIP`. U3B uses a second reference voltage from the same 2.5 V reference to complement the signal and restore positive slope. Its output is approximately `0.187324 V + 0.500 × VTIP`. With both the 100 Ω series resistor and the proposed ADC switch and load connected, A6 reads approximately 0.185–2.661 V over the 0–5 V nominal tip span. The logical selector still needs its own two-point calibration. The R8/C7 feedback pole alone has a 110 µs time constant. ADC sampling, firmware filtering, and request timing need measurement.

The Qingpu tip-normal contact closes when empty. R12 pulls on the normal terminal, and the 2.20 MΩ path to the virtual bias pulls the empty normal terminal down to roughly 2.093 V before clamp loading. The terminal opens when a plug is inserted, letting the sense node rise above the comparator's 2.50 V reference. The comparator responds to the physical contact. The ADC can therefore receive a valid 0 V preset request while D26 indicates a patch. At the ideal comparator threshold there is roughly 153 nA of empty-state sink current and 64 nA of patched-state source current. Verify contact and assembly leakage with the actual jack. Ordinary 10 MΩ instrumentation can alter the detector state.

| Coupon connection | Function                                    | Seed/Dev v1 connection                                                   |
| ----------------- | ------------------------------------------- | ------------------------------------------------------------------------ |
| J2                | Adjustable current-limited bench 5 V / AGND | Independent coupon supply                                                |
| J3                | Analog switch supply and return             | Seed H21 analog 3.3 V and the corresponding AGND                         |
| J4                | D26 buffer supply and return                | Seed H38 digital 3.3 V and the corresponding DGND                        |
| JP1, J5.1         | Analog output link and test pin             | J2.17 / Seed A6, D21, H28 / ADC index 6, AGND return on J2.18            |
| JP2, J5.2         | Presence output link and test pin           | J1.12 / Seed D26, H33, digital active high                               |

Bond the two ground domains at the processor or at its bench substitute, using the designated returns. Take measurements at TP1 tip, TP2 buffer, TP3 jack normal, TP4 comparator output, and J5 Seed-facing outputs. Start with both shunts removed. Close them independently after verifying the corresponding path on the bench. The inherited pedal image configures D26 as an output. Keep JP2 open with that firmware and use a logging fixture or the qualified Eurorack input profile for the insertion test.

U5 provides a candidate static-off A6 guard. With the analog Seed rail at 0 V, the analog switch specifies ±15 µA for power-off leakage. The 10 kΩ post-link shunt converts 15 µA into 0.15 V before MCU input effects. U6 has `Ioff` support and a 10 kΩ post-link pull-down at D26. Its input is pulled down when the coupon front end is absent. Check front-only power, core-only power, USB-only vehicle states, and both ramp orders. These devices and rail bleeders provide defined fixture conditions for that test. Validate logic and injection behavior through intermediate supply voltages and classify any transient before closing the links on a Seed. J3 and J4 each add approximately 0.33 mA from the prototype 10 kΩ bleeder to the corresponding rail budget.

For a sustained ±15 V fully seated input, R7 limits the clamp path to the single-digit µA range as long as the diode excursion is referenced to the expected local bias. A partial insertion can touch the normal terminal while carrying the fault. R13 limits its comparator input current to approximately 18 µA even with the front end powered. Measure the actual unloaded bias, peak IC pin excursions, and each rail's residual voltage under both polarities and all supply states. Check sustained recovery including negative input excursions with the op amp unpowered. D1 and the local bleeders are part of this test fixture and require backfeed measurement.

## Nominal model

Run `python3 verify_selector_cv.py` from this folder. The calculation covers all 61 note centers with 0 Ω, 100 Ω, and 1 kΩ source impedances, center and ±10 mV nominal source cases, two signed readback error cases, and ideal 12-bit ADC rounding. It allows for 6 mV hysteresis offset on the nearer selection boundary. Component variation, PCB leakage, ADC acquisition, source transients and actual firmware behavior need hardware measurements.

| Modeled quantity                                      | Result                          |
| ----------------------------------------------------- | ------------------------------- |
| Slot cases exercised                                  | 1,098 across 61 slots           |
| Minimum margin in modeled sweep                       | 11.492 mV                       |
| Worst modeled shift from nominal source loading       | 1.458 mV                        |
| Loaded tip for nominal 0 V through 1 kΩ               | +0.818 mV                       |
| Ideal tip current over −15 mV to +5.015 V             | −0.825 to +1.461 µA             |
| Margin with full allowed 4.0 µA at 1 kΩ and ±10 mV    | 8.667 mV to the biased boundary |
| Input-referred effect of 2 nA summing-node leakage    | 4.400 mV                        |
| ADC rounding at 3.3 V and 12 effective bits           | 0.814 mV input-referred         |

The ideal tip current is `(VTIP − 1.800 V) / 2.20 MΩ`, so at a 0 V patch the jack supplies a small current to the source. The full 4.0 µA allowance applies to the populated jack with every path and protection device present. Leakage into the first-stage summing node consumes the readback budget separately at 2.2 mV per nA. Allocate up to 2 nA provisionally to this node, including temperature and contamination. Guard its layout around the 1.8 V bias, minimize exposed high-impedance copper, and keep both source and detector fixtures clean and dry. Use buffered or verified ≥100 MΩ measurement at the tip. Use a ≥1 GΩ buffer or probe where practical on the normal node, and measure meter loading if probing it directly. Measure the stable D26 output to determine patch state.

## Bench acceptance

1. Confirm connector contacts using the actual Qingpu jack and representative TS plugs. Check continuity, insulation, contact sequence, and insertion/removal bounce. Verify empty LOW and fully patched HIGH with 0 V and 5 V driven, with the plug's far end floating, and after normal unplugging. Measure insertion/unplug through the physical contact including the 0 V from 1 kΩ case. Check a minimum of 20 repeated operations across more than one sample for the prototype exercise.
2. With both Seed links open, compare source and loaded tip voltage using a known precision series resistor or SMU. Sweep −15 mV to +5.015 V and check the worst absolute settled current against 4.0 µA. Measure over the prototype's supply and temperature range with the enclosure or panel attached. Verify monotonic, unclipped analog transfer from −30 mV to +5.030 V and measure output noise and settling under the eventual ADC load.
3. Run the ±15 V and rail-sequencing matrix with the isolated fixture and a current-limited source. Record rail rise, pin voltages, unplug recovery, and overshoot. Repeat with the actual MCU only after the limits are clear. Check low and high D26 levels at the MCU side and verify that a reset or missing coupon has a valid inactive state.
4. Calibrate near 0 V and 5 V, then sweep all 61 centers in both directions with the measured 1 kΩ source. Repeat the endpoint and worst-margin cases with 0 Ω and 100 Ω source impedance, and add ±10 mV unplugged-source error. Include stationary-noise and sample-timing logging with representative load and controls active. Follow [the catalog contract](../../../../../docs/eurorack/preset-capacity-and-selection.md#proposed-preset-cv-qualification-budget) for acceptance and dwell. Check that patched 0 V owns slot 1, and unplugging while slot 1 plays leaves it active.

## Prototype parts

| Reference | Part               | Role                                                        |
| --------- | ------------------ | ----------------------------------------------------------- |
| J1        | WQP-WQP518MA       | Switch-normal mono jack, TS footprint to verify on the part |
| D1        | PMEG2010ER         | Fixture supply isolation                                    |
| U1        | TPS7A2030PDBVR     | Local 3.0 V LDO                                             |
| U2        | REF3425IDBVR       | 2.5 V precision reference with local force/sense connection |
| U3        | OPA2391DGKR        | Low-bias two-stage conditioner, 0.65 mm pitch VSSOP         |
| D2, D3    | BAV199             | Low-leakage antiparallel clamp pairs                        |
| U4        | TLV7011DBVR        | Normal-contact comparator                                   |
| U5        | TS5A3160DBVR       | A6 normally-open analog isolation on the Seed supply        |
| U6        | SN74LVC1G17DBVR    | Seed-side Schmitt buffer for D26 with partial-power `Ioff`  |

[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) · [PMEG2010ER](https://assets.nexperia.com/documents/data-sheet/PMEG2010ER.pdf) · [TPS7A20](https://www.ti.com/lit/ds/symlink/tps7a20.pdf) · [REF34](https://www.ti.com/lit/ds/symlink/ref34.pdf) · [OPA2391](https://www.ti.com/lit/ds/symlink/opa391.pdf) · [BAV199](https://assets.nexperia.com/documents/data-sheet/BAV199.pdf) · [TLV7011](https://www.ti.com/lit/ds/symlink/tlv7011.pdf) · [TS5A3160](https://www.ti.com/lit/ds/symlink/ts5a3160.pdf) · [SN74LVC1G17](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf)
