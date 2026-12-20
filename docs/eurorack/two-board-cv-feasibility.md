# Two-board CV placement feasibility

Both the **8 HP euT3K Mono** and **10 HP euT3Ks Stereo** route the six
parameter inputs and SEL.CV on their I/O board and the same 39 × 113 mm
Processing board. The [bottom-PROG layout](front-panel-sketch.md#working-bottom-prog-layout)
uses one SMT assembly face per PCB. Its electrical routing is complete
for the footprints in KiCad. The [sourcing and fit review](retail-sourcing-audit.md#product-buildability-before-dev-v1-fabrication)
is still open for the display, PROG assembly and other stack hardware.

## Native KiCad proof of concept

The [routed product boards](board-mockups.md#native-product-placement)
use three physical mates with 22, 14 and 14 contacts and a single M2
standoff. Dev v2 mirrors the same pattern for the
[upward Processor mount](dev-v2-mated-fixture.md#upward-processor-mount).
Two single-row sockets on Processing receive the Seed3. The
[stack model](usb-c-adapter.md#shared-mechanical-placement-and-seating)
puts the cable between those sockets. Both local edge reliefs are provisional.

Use the physical pad numbers below when probing the mated assembly.
The [complete pinout](dev-v1-board-interface.md#draft-numbered-pinout)
maps each pad to the signal names used in the logical allocation.

| Physical pad | Control     | Net                    | Seed3 endpoint |
| ------------ | ----------- | ---------------------- | -------------- |
| J1.9         | GAIN        | CONTROL_INPUT_GAIN_ATT | H22 / A0       |
| J1.10        | VOL         | CONTROL_OUTPUT_ATT     | H23 / A1       |
| J1.12        | LOW         | CONTROL_BASS_ATT       | H24 / A2       |
| J1.13        | MID         | CONTROL_MID_ATT        | H25 / A3       |
| J1.14        | HIGH        | CONTROL_TREBLE_ATT     | H26 / A4       |
| J1.16        | THLD        | CONTROL_NOISE_GATE_ATT | H27 / A5       |
| J1.17        | SEL.CV      | SEL_CV_BUFFERED        | H28 / A6       |
| J1.19        | Panel ID    | FRONTEND_ID_ADC        | H29 / A7       |
| J2.10        | SEL present | SEL_CV_PRESENT_PANEL   | H33 / D26      |

J2.5/.6 carry the display I²C bus. Dev v1, Dev v2, Mono and Stereo
share the [PCA9531D display circuit](dev-v1-indicators.md#display-circuit-and-assembly).
LED0–LED6 drive segments A–G and LED7 selects the digit. The decimal
points are unused. The routed DS1230 footprint has no verified retail part.
Recheck J1, the display window and solder tails for any
[replacement display](front-panel-z-stackup.md#stocked-display-placement-trial).

### Jack and pot registration

The two parameter CV rows and audio row use 14 mm vertical pitch. Every
Qingpu jack is oriented at 180° in KiCad, sleeve toward the top. The six
pots share one orientation on each board. The
[registration check](../../tools/check_eurorack_panel_registration.py)
compares all 20 Mono and 25 Stereo control centers with the sketches.
PROG mounts to the faceplate and requires a separate mechanical check.

### Product assembly faces

Processing uses F.Cu for SMT, and both I/O boards use B.Cu. The mating
headers and sockets require soldering from the opposite face. Verify
access to the [remaining through-hole joints](dev-v1-board-interface.md#product-soldering-faces)
before assembly.
[Assembly decision](decisions/0011-single-product-v1-layouts.md) ·
[Component candidates](v1-design-bom.md#current-product-assembly-substitutions)

## Electrical cut and routing gates

The I/O board carries the pot reference and wiper buffer, 2.2 kΩ overlap
limiter, switched jack and 86.6 kΩ / 20 kΩ divider for each ordinary
parameter. A patch passively overrides the pot. Processing receives
one selected signal per control and supplies both PhotoMOS contacts,
gain and offset, filtering, ADC limiting and the default-on shunt.
Keep the attenuated links away from bare ADC pins. They can swing
negative even with a normal EQ patch. See the
[receiver review](interboard-cv-review.md) for voltages and fault checks.

The I/O board buffers the high-impedance SEL.CV input. Processing
protects the ADC side and qualifies the separate presence signal
to D26. Check insertion at 0 V and all 61 slot centers through a
1 kΩ source. The eight parameter and bypass presence inputs on
J3.2–.9 stay reserved on the product I/O boards. Dev v2 provides
probe access. J3.11/.13 reserve MIDI receive and plug detect.

On the standalone Dev v1 board, use the
[seven split jumpers](dev-v1-control-sections.md#io-and-processing-split-jumpers)
to measure each side of the same circuit boundaries.
Verify the [inner-layer signal returns](board-mockups.md#display-fanout-and-cv-feedback),
rail transitions, ADC settling and noise with the display active.
Repeat under [#128](https://github.com/tahoma/t3k-diy-euro/issues/128)
on the mated fixture and [#107](https://github.com/tahoma/t3k-diy-euro/issues/107)
for mechanical access on the populated panels.
