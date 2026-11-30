# Dev v1 optional gate-controlled bypass

The production path continues to send the left bypass command over J1.14 to
Seed3 physical H30 / D23. This #18 draft adds a shared gate/toggle conditioner
and two independent command links on Dev v1. The optional JP5 adapter lets
the same command switch audio around the codec while using the existing input
conditioner and output driver. See the [#17 left-audio draft](left-audio-path.md)
and [issue #18](https://github.com/tahoma/t3k-diy-euro/issues/18).

Open the [Dev v1 project](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro).
From **Board overview**, open **Left bypass controls** or **Right bypass controls**.
The JP5 audio connection for the plug-in adapter is on **Left audio bench**.

- [Dev v1 bypass controls](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-bypass-controls.kicad_sch) · [Schematic preview](figures/dev-v1-bypass-controls-draft.png)
- [Plug-in adapter project](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_pro) · [Schematic preview](figures/dev-v1-bypass-adapter-draft.png)
- [Plug-in adapter schematic](../../hardware/eurorack/dev-v1-io/optional-bypass-adapter/t3k-euro-dev-v1-bypass-adapter.kicad_sch)
- [Shared processor project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro), **Seed3 carrier and power** · [D23 draft preview](figures/processor-left-bypass-draft.png)

## One command, two links

The normally closed jack contact selects the debounced maintained toggle
with no plug. Inserting a plug gives the gate tip priority, even when the
gate is low. The gate has its own divider, negative clamp and hysteresis.
The toggle-only RC leaves short external gate pulses on the fast path.
The LM393B comparator uses a dedicated current-limited 5 V bench supply.
Use TP201 to probe BYPASS_H and TP202 to probe PROCESS_H.

The shared command is high for PROCESS inside Dev v1 after inversion.
JP6 feeds the Seed3 gate transistor, which sinks D23 when PROCESS is
requested. The processor's 10 kΩ pull-up comes from Seed3 H38, its own
digital 3.3 V output. Physical D23 remains HIGH for BYPASS and LOW for
PROCESS. A weak gate pulldown leaves the transistor off when JP6 is open,
giving powered Seed3 HIGH/dry. The bench 5 V rail drives the transistor gate and stays separate from
H30 and H38. The 2.2 kΩ drain resistor limits contention current and
predicts about 0.60 V at D23 when sinking against the 10 kΩ pull-up.
Check that low level with the selected GPIO configuration.

JP7 independently sends the PROCESS command to the analog adapter.
The adapter's DG419LDJ+ connects COM to the normally closed dry input
for LOW and the normally open codec input for HIGH. Its control
pulldown selects analog dry with JP7 open while the adapter has valid
analog supplies. Leave JP7 open until both analog rails are stable and
the codec is ready for any wet comparison. See the
[DG419L datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/DG417L-DG419L.pdf).

| Comparison                                  | JP6 Seed3 command  | JP7 adapter command | JP5 audio routing  |
| ------------------------------------------- | ------------------ | ------------------- | ------------------ |
| Seed3 only                                  | 1–2, follow        | Open                | 1–2, codec direct  |
| Analog switch only, with Seed3 FX available | 2–3, force PROCESS | Closed              | Adapter fitted     |
| Both commands from toggle or gate           | 1–2, follow        | Closed              | Adapter fitted     |
| Standalone buffered analog dry              | Open               | Open                | 2–3, analog direct |

In the first three rows, close JP3 and JP4 once both audio stages are
qualified. Leave both open for standalone analog dry. With JP5 open,
TP105 remains available to inject a signal into the output stage. Fit
JP6 and JP7 shunts and swap JP5 wiring with all sources off. Use a
maintained-level bench build for tests at D23. Stock pedal firmware
interprets D23 with momentary footswitch semantics.

## Right Seed3 command

The right conditioner drives J1.15 / H31 / D24. Use J26.1 for a separate
current-limited +5 V supply and J26.2 as DGND. JP11 pins 1–2 follow the
conditioned right command. Pins 2–3 force PROCESS. With JP11 open, the
processor pull-up requests dry when firmware uses the right input. Keep
JP11 open with the stock pedal firmware, which uses D24 for an LED.
TP251/252 expose PROCESS_H and BYPASS_H, TP253 GATE_REF, TP254 local
+5 V and TP255 DGND. Fit the analog adapter to the left path only.
[Right bypass schematic](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-bypass-right.kicad_sch) ·
[Preview](figures/dev-v1-right-bypass-draft.png)

## Adapter connections

The adapter occupies all three JP5 contacts. JP5.1 supplies isolated
codec audio, JP5.2 returns the selected signal to the driver, and JP5.3
supplies the conditioned dry signal. Mark pin 1 on the harness. Remove
the manual JP5 shunt before plugging in the adapter. Use the separate
J20 connector for supplies and control.

| Adapter J20 | Connect to   | Function              |
| ----------- | ------------ | --------------------- |
| 1           | Dev v1 J5.1  | Analog +12 V          |
| 2           | Dev v1 J5.2  | Analog ground         |
| 3           | Dev v1 J5.3  | Analog −12 V          |
| 4           | Dev v1 J23.1 | PROCESS_H through JP7 |

J23.2 is the Dev control reference for probing. With the processor
attached, AGND and DGND meet at its existing NT1. In a standalone fixture,
reference the analog and control bench supplies to a single common point.
Verify ground continuity before fitting command or audio links. Use
a separate harness for the adapter so its bipolar supply pins cannot
reach the 3.3 V Seed3 pins.

The switch needs both analog rails while signals are attached. For
USB-only operation with the adapter unpowered, remove the adapter or
isolate the DAC with JP4 open and keep the other audio ports unpowered.
Opening JP7 controls route selection. It provides control isolation
while the analog connections still depend on JP5 and the power setup.

## Calculated thresholds

The 100 kΩ + 100 kΩ series path and 22 kΩ leg scale the gate. A 2.2 MΩ
feedback resistor sets hysteresis around the 100 kΩ / 4.7 kΩ reference.
With 5.00 V power and the nominal comparator-output levels, calculated
trip points are 2.28 V rising and 1.85 V falling. A corner calculation
with 1% resistors, 4.75–5.25 V and ±5 mV offset gives 2.01–2.54 V
rising and 1.63–2.09 V falling. The model omits diode leakage, jack
contact overlap and parasitics. The 1 nF gate-sense capacitor gives
about 20 µs with its nominal source resistance. Confirm the trip
pairs and complete high/low pulse timing on the actual fixture.

## Bench verification

1. With JP6 and JP7 open and the adapter unplugged, check the conditioned
   waveform for rising and falling thresholds between 1 V and 3 V.
   Exercise slow edges, 1 ms highs and lows, insertion and removal,
   the floating patched tip, and toggle bounce. Measure the gate input
   node, comparator output and the supply during the ±15 V tests.
2. With the Seed3 link fitted and the adapter absent, confirm J1.14
   HIGH=dry, LOW=PROCESS and dry with JP6 open. Check Seed3-only and
   control-only power states for rail rise and unexpected current, including
   a powered Seed3 while the control board loses power.
3. Test the adapter with a dummy load at codec level first. Verify pin
   orientation, both analog rails, powered default dry, independence
   from the Seed3 link, absence of shorts between throws, and selection
   delay with the same gate stimulus. Measure injection and output
   transients against the actual fixture load.
4. With both audio routes qualified, test each mode in the table. Capture
   the gate, conditioner, D23 and the audible transition. Compare dry
   gain, offset, headroom and pops. With both commands on, measure the
   handoff to an available FX route and keep LED indication tied to
   the route actually heard under #18/#29.

KiCad 10.0.8 ERC reported zero violations on Dev v1, the processor and
the plug-in adapter. The exported netlists verify the command fanout,
J1.14 / D23, and the three JP5 audio contacts. Thresholds, 1 ms pulse
preservation, 2 ms available-route response, partial-power behavior
and the final FX indicator need bench evidence.
The KiCad draft captures the left-channel fixture. Stereo duplication
and product bypass acceptance remain in #18 and #29.
