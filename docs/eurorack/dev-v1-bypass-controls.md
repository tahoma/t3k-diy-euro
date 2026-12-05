# Dev v1 gate-controlled bypass

The left and right toggle/gate conditioners drive their respective Seed3
bypass command inputs. Open **Left bypass command** or **Right bypass
command** in the [single-board Dev v1 project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro).
The codec carries both the processed and dry signal under firmware control.

- [Dev v1 left bypass command](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-left.kicad_sch)
- [Shared processor bypass receiver](../../hardware/eurorack/processor/t3k-euro-processor-bypass.kicad_sch)

## Left Seed3 command

The normally closed jack contact selects the debounced maintained toggle
with no plug. Inserting a plug gives the gate tip priority, even when the
gate is low. The gate has its own divider, negative clamp and hysteresis.
The toggle-only RC leaves short external gate pulses on the fast path.
The Same Sky bypass jacks expose separate ring-normal flags through
JP3007 and JP3008 for bench experiments. The gate command stays on the tip path.
[Plug-insertion checks](dev-v1-bringup.md#plug-insertion-checks)

On standalone Dev v1, JP202 connects the onboard CTRL_5V supply to the
left bypass conditioner. Start with it open. Use the local supply and ground posts for checking the rail.
On standalone Dev v1, use TP401 to probe BYPASS_H and TP402 to probe PROCESS_H.

The shared command is high for PROCESS after inversion. JP6 sends the
bounded 0–5 V `PROCESS_CMD_L` command to the left receiver on Dev v1.
In the mated design the command crosses J1.14. The receiver transistor sinks
D23 when PROCESS is requested. The 10 kΩ pull-up comes from Seed3 H38, its own
digital 3.3 V output. Physical D23 remains HIGH for BYPASS and LOW for
PROCESS. A weak gate pulldown leaves the transistor off when JP6 is open,
giving powered Seed3 HIGH/dry. The bench 5 V rail drives the transistor gate and stays separate from
H30 and H38. The 2.2 kΩ drain resistor limits contention current and
predicts about 0.60 V at D23 when sinking against the 10 kΩ pull-up.
Check that low level with the selected GPIO configuration.

JP201 is the two-pin codec-to-driver isolation link. Open it to inject
at TP202 with the codec output isolated, or fit a shunt to run the full
codec path. TP203 probes the codec output and TP201 probes the conditioned
codec input. Change link state with power and USB disconnected. The stock
pedal firmware treats D23 as a momentary footswitch.

## Right Seed3 command

The right conditioner drives the open-drain Q702 receiver. Its drain circuit
connects to H31/D24 locally on Dev v1, or through J1.15 in the mated design, with
the 10 kΩ pull-up at the Seed. On standalone Dev v1, JP252 enables the
right bypass conditioner from the onboard CTRL_5V supply. Start with it open.
JP11 pins 1–2 follow the
conditioned right command. Pins 2–3 force PROCESS. With JP11 open, the
processor pull-up requests dry when firmware uses the right input. Keep
JP11 open with the stock pedal firmware, which uses D24 for an LED.
TP251/252 expose PROCESS_H and BYPASS_H, TP253 GATE_REF, TP254 local
+5 V and TP255 DGND.
[Dev v1 right bypass schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-right.kicad_sch) ·
[Right open-drain output schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-bypass-right-output.kicad_sch)

## Calculated thresholds

Both standalone Dev v1 channels use LM2903P PDIP-8. Dev v2, Mono and
Stereo carry the matching LM2903DR SOIC-8 circuit. R26/R56 are 4.02 kΩ ±1%.
The unused comparator half has 4.7 kΩ in series with its grounded input,
at R33/R69 on standalone Dev v1 or R33/R63 on Dev v2. The bench links select
the source of the same circuit's power and expose its signals for probing.

The common corner check predicts 1.43–2.94 V rising, 1.09–2.48 V falling,
and at least 0.33 V hysteresis. Check actual 5 V rail limits, jack overlap,
and high/low pulse timing on the assembled fixture.
[Product circuit and timing](product-io-draft.md#bypass-thresholds-and-timing) ·
[TI comparator datasheet](https://www.ti.com/lit/ds/symlink/lm2903.pdf)

## Bench verification

1. Leave JP6 and JP11 open while checking the conditioners. Exercise
   rising and falling thresholds between 1 V and 3 V, slow edges,
   1 ms highs and lows, insertion and removal, the floating patched tip,
   and toggle bounce. Monitor the gate input, comparator output and its
   supply while applying the specified ±15 V faults.
2. In the Eurorack firmware configuration, place JP6 and JP11 on 1–2
   for their respective gate commands. Confirm that `PROCESS_CMD_L`
   reads HIGH for PROCESS and LOW for dry. Check the inverse 3.3 V
   behavior at D23 and the right open-drain command at D24. Check
   Seed3-only and control-only supplies for rail rise and unexpected
   current.
3. Link the verified codec path and capture gate, command, audio transfer
   and the FX LED together. Measure fixed dry gain and handoff at the
   actual fixture load. Test both channel paths independently.

Thresholds, 1 ms pulse preservation, 2 ms available-route response,
partial-power behavior and the final FX indicator still need bench evidence.
