# Left audio path prototype

This first pass under [#17](https://github.com/tahoma/t3k-diy-euro/issues/17)
captures the rack-level input and output for the 6 HP Mono bring-up. Both analog
stages live on Dev v1 I/O. The shared processor connects them to Seed3 H16 and H18
through J2. Use the left path with the
[four-slot pedal bench plan in #3](https://github.com/tahoma/t3k-diy-euro/issues/3)
after the power and signal checks. The
[Dev v1 audio and ID guide](dev-v1-audio-and-id.md) covers the independent
right counterpart and both bench configurations. Product normaling, final
analog supply design and physical measurements remain open.

- [Dev v1 project](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro), **Left audio bench** · [Left audio draft preview](figures/dev-v1-left-audio-draft.png)
- [Shared processing project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro), **Seed3 carrier and power** · [Left audio draft preview](figures/processor-left-audio-draft.png)
- [Bench power and USB checks](dev-v1-board-interface.md#dev-v1-bench-power-draft-14)

## Input and output

Use an OPA1652 for both stages on provisional lab ±12 V analog rails. Bring
those rails in through the Dev v1 bench connector with AGND and local
decoupling. The digital power path uses the #14 CORE_VIN and JP1 arrangement.
Tie analog and digital returns at the processor's NT1. The bench setup
uses a controlled return so a second AGND/DGND tie does not bypass NT1.

- **IN** feeds a 100 kΩ resistor into the inverting summing node. The 75 kΩ
  feedback sets gain to −0.75. Two antiparallel BAT46 clamps reference the
  summing node to AGND. The 100 kΩ input limits clamp current to approximately
  150 µA for a sustained ±15 V source. Measure the actual clamp and rail
  currents with power off and during both partial-power cases.
- A 1.30 kΩ / 200 Ω divider following the input amplifier reduces its nominal
  gain to −0.10 and presents about 173 Ω to H16 before connector/parasitic
  effects. At 20 Vpp input, the amplifier swings ±7.5 V and the unloaded
  divider supplies ±1.0 V. Assuming a rail-bounded amplifier output and
  ±12.6 V maximum rails, the divider limits static H16 magnitude to 1.71 V
  with 1% resistors. Verify startup spikes, unpowered behavior and actual
  Seed3 input loading before closing JP3.
- In the codec configuration, H18 feeds the output amplifier through 10 kΩ.
  A 100 kΩ feedback resistor
  gives gain −10. The two inversions give an overall positive carrier
  transfer. An 82 Ω series resistor isolates **OUT** from cable capacitance.
  Driving 20 Vpp into 10 kΩ requires ±10.082 V at the amplifier output.
  The provisional ±11.4 V low-rail scenario leaves about 1.32 V to each
  rail before output-stage headroom and droop. Measure clean swing at the
  actual supply minimum before accepting it. Use the accepted thresholds
  from the [electrical interface contract](decisions/0002-electrical-interface-contract.md).
- Put 20 pF across the input feedback resistor and 15 pF across the output
  feedback resistor. The resulting ideal poles are each about 106 kHz.
  Measure stability and ultrasonic rejection with the assembled harness
  and expected cable capacitance. Check short-circuit current and resistor
  dissipation with a current-limited, timed bench test.

Daisy's reference uses a 100 kΩ Eurorack input and two inverting stages.
Its Seed3 datasheet gives ±1.8 V for the input ceiling and 1 Vrms for typical
nominal full scale on the single-ended output. Keep the clipping threshold,
gain setting and operating codec mode separate from that published nominal level.
[Seed3 datasheet, pin characteristics and Eurorack examples](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
· [OPA1652 datasheet](https://www.ti.com/lit/ds/symlink/opa1652.pdf)
· [BAT46 datasheet](https://www.vishay.com/docs/85662/bat46.pdf)

## Expected small-signal transfer

An ngspice AC check used ideal high-gain amplifiers, a unity codec, a 10 kΩ
illustrative ADC-side termination and a 10 kΩ output load. It produced
−0.220 dB at 20 Hz, −0.221 dB at 1 kHz and −0.524 dB at 20 kHz. The model
excludes the onboard coupling capacitors, codec response, nonlinear clipping
and op-amp parasitics. Replace the assumed ADC termination with impedance
measured in the configured codec mode.

An ideal resistor-corner check at midband and the same terminations gives
−0.72 to +0.28 dB for independent 1% gain-setting resistors. With 0.1%
parts it narrows to −0.27 to −0.17 dB, before measured codec and supply
effects. Use matched values or measured calibration to meet the ±0.5 dB
dry gain target and, later, the 0.2 dB left/right mismatch limit.

If the input codec reports 1 Vrms as full scale, the ideal unloaded input
ratio translates that calibration to 10 Vrms at the rack jack, or +22.2 dBu.
The stock pedal uses +2.2 dBu for NAM calibration. Keep that firmware
unchanged for first dry audio with its output-level knob fully up. Measure physical
full scale, polarity and dry gain before applying a Eurorack NAM calibration.
The output stage has an analog rail ceiling before the nominal 1 Vrms DAC
full scale would be reached at gain 10.

Use the Dev v1 Berg posts for analog measurements. TP101–TP103 expose the
bipolar supply and its return. TP104 probes the input divider, and TP105
provides a codec-level injection point for the output stage with JP5 open.
TP106, TP107 and TP108 give the rack output, AGND and rack input.

## Optional Dev v1 analog bypass

The product baseline sends the protected, hardware-normalled bypass command
to the Seed3 (`BYPASS_EFFECTIVE_L` at J1.14, Seed3 H30 / D23). The analog path is a
Dev v1 experiment for controlled comparisons under #17 and #18. It reuses
the input conditioner and output driver while sending dry audio around
the converters. The two stage inversions preserve polarity.

JP5 is a three-post source selector upstream of the 10 kΩ output-amplifier
input. Pin 1 receives the isolated codec output after JP4. Pin 2 feeds the
output driver at TP105. Pin 3 receives the conditioned analog signal at
TP104 before the JP3 isolation link. Fit one shunt with power off, or use
the whole header for a plug-in selector. Keep JP5 open for output injection.

| Bench configuration               | JP3 / JP4       | JP5                            | Bypass command                                                                                           |
| ---                               | ---             | ---                            | ---                                                                                                      |
| Seed3 bypass baseline             | Closed / closed | Shunt 1–2                      | Conditioned toggle/gate command drives Seed3 D23.                                                        |
| Standalone analog dry             | Open / open     | Shunt 2–3                      | Shunt fixes dry. No Seed3 required.                                                                      |
| Gate-controlled analog comparison | Closed / closed | Break-before-make SPDT adapter | Toggle/gate command drives the adapter. Hold the qualified Seed3 firmware in PROCESS for a valid preset. |
| Both controls together            | Closed / closed | Break-before-make SPDT adapter | Send the same conditioned command to D23 and the adapter. Compare transition timing.                     |
| Output-stage injection            | Open / open     | Open                           | Drive TP105 with a codec-level bench source.                                                             |

The [#18 control and plug-in adapter draft](dev-v1-bypass-controls.md)
defines the JP6 and JP7 command links, the shared toggle/gate conditioner
and the adapter power harness. Use the #18 mode table for live switching.

The direct jumper path is DC-coupled. With JP3 and JP4 open, ideal
midband gain is about −0.22 dB into 10 kΩ. In the ideal ngspice
model, adding an illustrative 5 kΩ ADC-side load gives −0.51 dB.
Measure the actual H16 loading with JP3 closed to compare the routes.
Measure offsets, transient peaks and switching artifacts before patching
it into a rack. Compare those results and latency to the codec path
with the same sources, load and rail conditions. Test startup, preset
handoff and the effective FX indication separately for the active adapter.
Production acceptance uses the Seed3 path.

## First bench pass

1. Keep Dev v1 JP3, JP4 and JP5 open. Check the bipolar supplies at the op-amp and
   ground continuity through J2 before fitting a Seed. Measure the input
   stage alone with a known termination at the divider. Exercise 10 Vpp
   nominal and 20 Vpp maximum, ±15 V sustained faults, positive and negative
   rail sequencing, both rails off and one rail at a time. Capture voltage
   peaks and current in the unpowered branches. Investigate any peak above
   1.75 V at the H16-side signal with a dummy load before attaching the Seed.
2. With the Seed isolated and JP5 open, inject a 1 V peak sine at TP105
   from a codec-like source. Measure 20 Vpp capability into 10 kΩ at
   low rails, output impedance with two known loads, clipping, output
   offset and settling at startup. Check the response from 20 Hz to 20 kHz.
3. Confirm both boards' rails, disable the sources, fit JP3 and JP4,
   select JP5 pins 1–2 and begin with low-level dry audio on stock firmware.
   Scope H16, H18 and the rack jacks. Measure gains and their signs separately and then together.
   Follow the stock four-slot USB/audio procedure after the signal paths
   work. Qualify analog-only and USB-only injection with the protected
   fixture before relying on any simultaneous or partial-power state.
4. Repeat under the named Eurorack supply tolerance, load and fault
   conditions. Record 1 kHz/10 Vpp THD+N, integrated idle noise, dry gain and
   overload recovery in #17. On the assembled two-channel fixture, measure
   stereo mismatch and crosstalk. Exercise the jack-normaling states after
   the Stereo normaling circuit is captured and built.

Record exact hardware and firmware revisions, generator/load impedance,
rail voltages and instrument settings. Device measurements are pending.
