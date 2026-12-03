# Protected CV input prototypes

[#15](https://github.com/tahoma/t3k-diy-euro/issues/15) starts with two Dev v1
bench circuits. One parameter cell provides switched-jack pot replacement
with stuffing options for unipolar and bipolar controls. SEL.CV uses its own
high-impedance conditioner and a separate insertion signal. The circuits use
the [v1 board interface](dev-v1-control-sections.md#signal-groups-and-isolation).
[#16](https://github.com/tahoma/t3k-diy-euro/issues/16) owns replication and
encoder integration after the prototype is reviewed and characterized.
Use the [control placement screen](dev-v1-board-interface.md#common-control-circuitry-on-the-processor)
to compare processor-side conditioning with the standalone fixture's split.

- [Initial parameter cell KiCad project](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter.kicad_pro)
- [Buffered SEL.CV and insertion detection KiCad project](../../hardware/eurorack/dev-v1-io/cv-input-prototype/selector/t3k-euro-dev-v1-selector-cv.kicad_pro)

| Bench signal      | Existing assignment            | First test                                                     |
| ----------------- | ------------------------------ | -------------------------------------------------------------- |
| GAIN analog trial | J2.9, A0/D15/H22, ADC index 0  | 0–5 V, with a patched tip replacing the normalled pot wiper.   |
| Bipolar EQ trial  | J2.12, A2/D17/H24, ADC index 2 | −5 to +5 V, including 0 V at the control midpoint.             |
| SEL.CV analog     | J2.17, A6/D21/H28, ADC index 6 | All 61 addresses with a 1 kΩ source and both sweep directions. |
| SEL.CV insertion  | J1.12, D26/H33, active HIGH    | Distinguish a patched 0 V or floating lead from an empty jack. |

## Circuit drafts

[Through-hole replacement trials and models](through-hole-cv-study.md)

The historical coupons below use fine-pitch parts for protection,
isolation and low-leakage signal conditioning. The standalone Dev v1
PCB retains through-hole component options, with accessible 1206
alternates for ordinary passives. In the guarded SEL.CV network, use a
single footprint unless the dual lands also meet the leakage allocation.
Dev v1 now has leaded receivers and SEL.CV stages. Qualify those circuits
against the same fault, leakage and settling tests.

The [parameter fixture](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/README.md)
uses a switched TS jack with a buffered 10 kΩ pot on
the normal contact. The patch tip drives the nominal 100 kΩ attenuator and
fault-protected switch. The child sheet shows the unipolar baseline and the
bipolar stuffing and supply differences. A rail-bounded driver feeds a
processor-side analog switch, so the fixture can exercise independent I/O
and Seed supply states.

The [standalone Dev v1 board](dev-v1-control-sections.md#protected-conditioning-at-the-bench)
retains raw and return probe posts with one default-open Seed ADC shunt
per channel. The earlier onboard trial evaluated MCP6022-I/P output stages
and the original fine-pitch protection parts. The [active standalone schematic](dev-v1-control-sections.md#protected-conditioning-at-the-bench)
uses leaded PhotoMOS, shared rail supervision, and the earlier pot references
and wiper buffers.

The [SEL.CV fixture](../../hardware/eurorack/dev-v1-io/cv-input-prototype/selector/README.md)
uses a 2.2 MΩ resistor into the summing node of a low-input-bias dual
amplifier. The node is biased at 1.8 V. Its second amplifier restores a
rising transfer to the ADC. The switch in the jack's normal contact controls
a separate presence comparator. Inserting a plug opens the normal contact
and releases its independent pull-up, including when the plug carries 0 V.
Qualify the Qingpu contact sequence on the actual jack. The core analog and
digital links provide independent power-off protection candidates.

## Bench verification

Standalone Dev v1 buffers the SEL.CV tip and senses the jack normal on
separate paths. The test nodes expose raw and isolated signals. JP1101 isolates A6/H28 and JP1102 isolates D26/H33. Both start open.
Keep JP1102 open with stock pedal firmware, which drives D26. The retained
probe posts expose the tip, jack normal, and each side of the isolation shunts.
Power-state references are at TP4 (H21), H38 and TP80.
[Stand-alone CV split and probe map](dev-v1-control-sections.md#io-and-processing-split-jumpers) ·
[SEL.CV isolation schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-sel-cv-isolation.kicad_sch)

The jack footprint is a trial mapping. Verify the exact Qingpu body, contacts
and pad assignment. Before either link is closed, qualify the 2.2 MΩ buffer,
the 4.0 µA total current ceiling, all 61 positions from a 1 kΩ source including
patched 0 V, and the mixed-power cases. Probe the tip with at least 100 MΩ
and the normal contact with at least 1 GΩ where practical. Record probe leakage.
[Dev v1 SEL.CV buffer](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-sel-cv-buffer.kicad_sch) ·
[Dev v1 D26 presence receiver](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-sel-cv-normal.kicad_sch)

Keep the Seed-facing SEL.CV and D26 links open for initial tests with stock
pedal firmware. Verify the positive-slope conditioned response, both powered and with
the processor and I/O rails sequenced independently. Keep the analog and
presence links separate so probe work can start with the Seed disconnected.
Use the protected bench supplies and the USB-only, rack-only, both-supplied,
and all-off cases from [#14](dev-v1-board-interface.md#dev-v1-bench-power-draft-14).
Check sustained ±15 V on the selected input in each relevant power state.
Measure leakage and backfeed at the ADC rail and the unpowered input stages.

For the parameter cell, sweep the patched tip through the musical range at
0 Ω, 100 Ω and 1 kΩ source impedance. Measure pot endpoints and EQ midpoint
with the jack empty. Repeat at the pot extremes with the jack patched to
prove the CV owns the input. Record insertion and removal transients,
conditioner settling and ADC acquisition separately. The full control path
must meet the 10 ms GAIN/VOL and 20 ms EQ/THRSH targets from
[ADR 0002](decisions/0002-electrical-interface-contract.md).

For SEL.CV, measure total jack current across the powered supply and
temperature range, including −15 mV and 5.015 V. The limit is 4.0 µA in either
direction. Then compare unloaded and loaded source voltage, conditioned
output and calibrated Seed reading for every `id/12` voltage in increasing
and decreasing order. Include 0 V, 5 V and the ±10 mV source-error cases.
Use buffered metrology or document the probe loading. Exercise break/make
during insertion and removal, empty and floating jacks, 0 V, overrange and
power cycling. Hand measured margins and the D26 state to #24/#28 for
firmware verification. [Selector error budget](preset-capacity-and-selection.md)

## Modeled results

Both projects passed configured KiCad 10.0.8 ERC. The exported netlists
confirmed hardware normaling, the protected parameter stages, and the
separate downstream links to A6 and D26.

Run the [parameter circuit model](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter-cell.cir)
with `ngspice -b parameter-cell.cir` from the parameter project directory.
The nominal model has a 99.68 kΩ powered small-signal input impedance and
about 0.15 ms analog settling. With a 1 kΩ source, GAIN maps 0 V and +5 V to
0.192 and 2.563 V. The EQ option maps −5 V, 0 V and +5 V to 0.217, 1.416 and
2.616 V. Powered ±15 V cases clip near the driver rails. The model uses
idealized devices. ADC acquisition, actual leakage, switch transitions,
and sustained fault and partial-power behavior remain bench measurements.

Run the [SEL.CV arithmetic check](../../hardware/eurorack/dev-v1-io/cv-input-prototype/selector/verify_selector_cv.py)
with `python3`. It exercises 1,098 nominal cases across all 61 addresses with
0 Ω, 100 Ω and 1 kΩ sources. It gives 0.185–2.661 V at the ADC over 0–5 V, a
maximum nominal loading shift of 1.458 mV, and a conservative 8.667 mV guard
with the full 4.0 µA loading allowance. An empty jack and a seated 0 V source
are distinct in the schematic. The detector's modeled pull-up drive at its
decision threshold is only 64 nA when patched. Check connector insulation,
board leakage, switching transients, and the power-state behavior on a
coupon.
