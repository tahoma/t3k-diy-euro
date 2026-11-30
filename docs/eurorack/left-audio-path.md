# Shared rack audio path

Rev B puts both AD823ANZ audio stages on the [shared processor](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
Each I/O board carries the jacks and any physical normaling. J2 carries rack-level
audio. The Seed3 codec signals stay on the processor. The previous Dev-only OPA1652
prototype is available in the [earlier review snapshot](https://github.com/tahoma/t3k-diy-euro/blob/562c9de/docs/eurorack/left-audio-path.md).
[Dev left jack preview](figures/dev-v1-left-audio-draft.png) · [Shared left stage preview](figures/processor-left-audio-draft.png) · [Shared right stage preview](figures/processor-right-audio-draft.png)

## Input and output

The left input uses 100 kΩ into an inverting amplifier with 75 kΩ feedback,
BAT46 input limiting and a 1.3 kΩ / 200 Ω codec divider. Its nominal small-signal
gain is −0.1 V/V. The −10 V/V output amplifier feeds the rack output through
82 Ω, making the nominal end-to-end inversion cancel and the unloaded dry
gain approximately unity. Both stages use the protected bipolar rails.
The right channel repeats the circuit with its own gain, protection and driver.
[Headroom calculation and modeled load](product-io-draft.md#audio-headroom-and-loading)

| Stage       | Left                             | Right                 |
| ----------- | -------------------------------- | --------------------- |
| Rack input  | J2.2 before R201                 | J2.3 before R211      |
| Codec input | TP201 and Seed H16               | TP211 and Seed H17    |
| Codec out   | TP203 at H18, via JP201 to TP202 | TP212 and Seed H19    |
| Rack output | After R207, then J2.6            | After R217, then J2.7 |

Mono shorts its unused right **rack input** to AGND on the I/O board and leaves
the right output contact open. The codec pin sees the right attenuator/divider.
Stereo LEFT/MONO normaling remains a #17 task. Check input impedance with the
right normalled: directly paralleling the two 100 kΩ stages would give only
50 kΩ at the left jack. Qualify right-only, both patched and neither patched.

## Optional Dev v1 analog bypass

Dev v1 carries the independent JP6 Seed command and JP7 analog switch command.
The optional DG419 fixture connects its wet, selected and dry signals to
TP203, TP202 and TP201. Open the normally closed processor JP201 copper link
to isolate H18 from the driver during the comparison. A standard product
build leaves the bridge intact and needs no fitted jumper. Restore the
bridge after testing. Disconnect all power before altering the bridge or
the fixture leads. For standalone dry tests, remove the Seed or open JP201.
[Analog fixture](dev-v1-bypass-controls.md#adapter-connections)

## First bench pass

1. With the Seed removed, verify the Rev B connector pinout, probe the two
   bipolar rails, and check input and output at the processor test pads.
2. Open the Dev shunts for jack continuity and isolated stage checks. Close
   them for assembled measurements with the [Dev audio and ID fixture](dev-v1-audio-and-id.md#audio-links).
3. Measure no-signal offset, nominal 10 Vpp, clean 20 Vpp, 10 kΩ and cable
   loads, audio bandwidth, noise, THD+N, crosstalk and fixed dry gain.
   Exercise ±15 V input faults with rack and USB power in each allowed state.
4. Check actual rail drop, connector seating, test access and right-channel
   termination. Record #17 results before qualifying the routed carrier in #39.
