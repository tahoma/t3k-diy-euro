# Shared processing board and v1 I/O interface

One Seed3 processing PCB will mate directly to Dev v1, Mono v1 and Stereo v1. Use the same
through-hole J1/J2 mating parts, relative connector centers, orientation, board spacing and pin mapping
on all three I/O boards. Dev v1 can extend past the module footprint to expose bench controls,
section shunts and probe posts. Mate or exchange boards with all power removed, including USB.

Start design work from the [four KiCad projects](../../hardware/eurorack/README.md). The
[frozen Seed3 allocation](decisions/0005-seed3-resource-allocation.md) and
[accepted jack-domain electrical requirements](decisions/0002-electrical-interface-contract.md)
apply across all four projects. Work through [#3](https://github.com/tahoma/t3k-diy-euro/issues/3)
for the bench fixture, [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) for the stack and
[#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the circuit/interface review.
The current KiCad symbols capture the logical contacts. Exact connectors, physical pad
mapping, board envelopes and stack height remain to be selected and verified in #20/#34/#35.

## Board ownership

| PCB                    | Owns                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ---                    | ---                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Shared processing      | Seed3 socketing, core decoupling and VIN service access, codec and ADC connections, the reference-side ID pull-up, and Seed-side receiver bias or protection. Hosts the DNP MIDI RX logic header and BOOT/RESET service access. The Seed3 onboard USB-C remains the USB device port.                                                                                                                                                                        |
| All three I/O boards   | Own external-facing circuits. Put audio jack normaling, attenuation/protection and output gain/drivers here, along with parameter pot/CV selection and conditioning, PRESET CV conditioning and insertion sensing, bypass gate conditioning/normaling, encoder, display, FX LED drivers, and the ID coding resistor. Put rail entry, protection and local I/O rail generation here. Export conditioned audio/control and regulated core power across J1/J2. |
| Dev v1 I/O (ID 0x0)    | Use the Stereo control inventory as the bench superset. Provide accessible current-limited power, probes and default-open group links for stereo audio, six parameter pot/CV pairs, SEL encoder, SEL.CV and presence, both BYP and FX paths, and the display. Direct-mate to the shared processor and place bench access outside its keepout. Profile support remains unqualified.                                                                          |
| Mono v1 I/O (ID 0x1)   | Fit the 6 HP mono controls and one set of audio, bypass and FX circuits. Give the unused right codec input a quiet, codec-compatible state. Leave its output unloaded and right FX output open, and keep unused right bypass/sense inputs at reviewed defaults. Keep the right contacts assigned to the right path for interchangeability.                                                                                                                  |
| Stereo v1 I/O (ID 0x2) | Fit the 8 HP stereo controls with two audio paths, bypass gate/toggle pairs and FX indicators. Implement LEFT/MONO normaling when RIGHT is unpatched. The six parameter settings and PRESET selection are shared.                                                                                                                                                                                                                                           |

The [Dev v1 control-section plan](dev-v1-control-sections.md) lists the full bench inventory,
current draft coverage, inter-board signals and isolated test sequence.
The [fixed product schematics](product-io-draft.md) carry over the captured
audio, bypass and ID stages. The [bench serial receiver](dev-v1-midi-select-bus.md)
uses the processor-local expansion header.
Use the [16-position Dev selector](dev-v1-audio-and-id.md#panel-id-shunt)
to exercise the three assigned identities and all reserved bands.
Use the onboard Seed3 USB-C port for the first Dev v1 tests. Then qualify the
[factory-terminated PROG connection and mount](usb-c-adapter.md#kit-assembly) on a fixture
that reproduces the product I/O mounting and processor clearance. Test both
external plug orientations.

For the final Mono and Stereo assemblies, prefer parts soldered directly to a PCB and
through-hole controls suited to hand assembly. Use panel hardware and standoffs to transfer
insertion and push loads. Where a cable is needed, prefer a preterminated plug-in assembly.
See the [front-panel assembly preference](requirements.md#accepted-requirements) and the
[fixed-position encoder study](front-panel-sketch.md#fixed-position-encoder-study).

The I/O board owns the entire raw-to-conditioned transfer. Rack-level CV, gate and audio never
reach the Seed3 contacts. Preserve the signed EQ mapping across both the pot and jack source, and
the six ADC scan indices independently of physical order. The effective bypass pins carry the
post-normaling command. Apply toggle debounce upstream so it cannot swallow short external gates.
PRESET jack presence is a separate digital signal that must detect a patched 0 V. The other eight
presence contacts are routed reserves, with no v1 sensing dependency. A low from an unequipped
front end conveys no patch-state information.

The [Daisy Pod push-encoder circuit](hardware-compatibility.md#daisy-pod-push-encoder-reference)
is a candidate for the PRESET A/B/push inputs on J1. Dev v1 can test the contacts and debounce
before selecting the product parts and pull-ups.

### First Mono audio with the pedal firmware

Use the Dev v1 I/O fixture or a pedal-compatible bench harness to exercise the Mono
signal path with an unchanged pedal build and the existing four-slot companion app.
Follow [hardware qualification](hardware-compatibility.md#board-qualification-checklist)
for supply, target identification, and restoration before applying power or flashing.

- Check continuity and GPIO direction with all power removed. The pedal firmware drives
  D24–D27 as preset LEDs. Disconnect any I/O drivers on D24 (right bypass), D25 (SPI spare),
  and D26 (PRESET CV presence). Leave D27 open or verify its right FX load is suitable.
  Isolate the encoder phases on D3/D4 and leave the four pedal selector inputs D1–D4 open
  to boot preset 1. A temporary selector that grounds one input at a time can check all
  four positions.
- Start with the conditioned left audio input and output, the six shared ADC channels
  A0–A5, and D23 held inactive or wired to a pedal-style momentary switch. Check dry and
  processed audio with a known working bank containing a model in slot 1. Exercise the
  pots, upload the four-slot bank with the existing app, and verify it loads after reboot.
- Record the board and firmware revisions, the fixture, and what passed under
  [#3](https://github.com/tahoma/t3k-diy-euro/issues/3).
- In [#95](https://github.com/tahoma/t3k-diy-euro/issues/95), use the production push
  encoder with a Mono test build and the same four-slot app and bank format. Verify
  turn-to-browse and push-to-load on a bank with four populated slots. Test the display,
  preset CV, and maintained bypass once their firmware is available.

### Power, service and reference

- Generate the proposed nominal +5 V **CORE_VIN** on the I/O PCB and qualify the full voltage window
  at Seed3 VIN (H39), including current, contact drop, USB and partial-power cases in
  [#14](https://github.com/tahoma/t3k-diy-euro/issues/14).
  In the product, the I/O board accepts rack ±12 V. Each I/O PCB supplies its own local analog
  and digital loads, including display, LEDs and logic. Rack rails and 3.3 V supply rails do not
  cross J1/J2. Seed3 H21/H38 are analog/digital **outputs**, with no external regulator driving them.
  Any independent bench VIN source requires a reviewed disconnect or isolation from I/O-sourced VIN.
- The 3.3 V logic interface uses DGND. Qualify reset defaults, inactive drive, and injection with
  either board unpowered. Allocate one set of I²C pull-ups after choosing the display and its
  power sequencing in [#19](https://github.com/tahoma/t3k-diy-euro/issues/19). Check bus loading,
  timing and display-related audio noise over the actual interconnect.
- Codec audio and ADC signals use AGND. The core biases FRONTEND_ID_ADC from its qualified ADC
  reference. Each I/O board returns its coding resistor via J2.20, a quiet AGND contact alongside
  the sense contact. An open connection must continue to resolve to the guarded invalid-high region.
  Verify return drop, ADC loading and settling against [the permanent ID bands](frontend-identification.md).
  Repeated return contacts are the respective AGND/DGND nets. Their connection, current paths and
  any shielding are layout/power decisions, including when both boards and USB are attached.
- Route PROG independently of J1/J2 to the Seed3 USB-C port with the
  [factory-terminated extender](usb-c-adapter.md#kit-assembly). Use catalog
  mounting hardware to carry insertion and withdrawal loads.
  [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) verifies orientation, CC/data,
  VBUS/backfeed, shielding and routine updates. Keep rear access to BOOT/RESET for forced recovery.
  [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) can qualify the received Seed3 standalone
  before attaching Dev v1. Verify the connected USB-only, rack-only, both-supplied and off states
  before treating the assembled circuit as qualified.
- Keep the separate processor-local DNP MIDI logic header with pin 1 `DGND`, pin 2
  `MIDI_RX_EXP` (D14/H15) and pin 3 `+3V3_EXP` (10 mA allocation subject to #14).
  [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) owns its part, conditioning and keepout.
  The four generic SPI-capable spares cross
  J1 with nearby DGND and no add-on supply assignment. SD, Select Bus and rack bus CV/gate have no
  allocated contacts.

### Dev v1 bench power draft (#14)

From **Board overview**, open **Bench power** in the
[Dev v1 project](../../hardware/eurorack/dev-v1-io/t3k-euro-dev-v1-io.kicad_pro)
and **Seed3 carrier and power** in the
[shared processing project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
[Bench power preview](figures/dev-v1-bench-power-draft.png) ·
[Shared processing power draft preview](figures/processor-bench-power-draft.png)

Dev v1 J3 takes **+12 V DC** from a regulated, current-limited bench supply.
J3.1 is `BENCH_12V_IN` and J3.2 is the return. D1 protects the converter
from reversed bench polarity. The provisional through-hole RECOM
R-78E5.0-0.5 converts 12 V to a nominal 5 V at `CORE_5V_REG`. C1 is
10 µF at the protected input and C2 is 100 nF at the output. J4 is a keyed,
**+5 V-only** service input with pin 1 positive and pin 2 return. It bypasses
the converter for independent processor testing. D2 and D3 limit reverse
current into the respective sources. Their forward drop and reverse leakage
need measurement. The bench supply provides overcurrent protection during
these checks. The rack connector, −12 V analog feed and assembled rail
budget remain downstream power work.
[RECOM converter datasheet](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf)
· [1N5817 datasheet](https://www.vishay.com/docs/88525/1n5817.pdf)

| Dev v1 JP2 | Source routed to CORE_VIN |
| ---------- | ------------------------- |
| Open       | Neither source            |
| Pins 1–2   | +12 V through U1 and D2   |
| Pins 2–3   | +5 V service through D3   |

Fit only one shunt on JP2 and move it with both supplies and USB off.
J1.2 and J1.4 feed `CORE_VIN` across the board-to-board connection. J1.1/3/5/8/13/26
return to DGND on both boards. On the processor, JP1 defaults open for
USB-only operation and isolation. Fit JP1 with all power removed to route
`CORE_VIN` to `SEED_VIN` at Seed3 H39. C1 provides 100 nF at H39.
NT1 ties H20 AGND and H40 DGND outside the Seed. Keep that tie near the
socket and review return routing during PCB layout. H21 and H38 are Seed
regulator outputs. The Seed3 datasheet gives a 4–17 V VIN operating range
and permits onboard USB alongside VIN. VBUS stays on the USB path and can
be measured through a test breakout. It has no J1 contact.
[Seed3 power and grounding, datasheet pp. 10–12](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=10)

| Probe | Dev v1                   | Shared processing |
| ----- | ------------------------ | ----------------- |
| TP1   | BENCH_12V_IN             | CORE_VIN          |
| TP2   | CORE_VIN after JP2       | SEED_VIN / H39    |
| TP3   | DGND at converter        | DGND              |
| TP4   | CORE_5V_REG before D2    |                   |
| TP5   | CORE_5V_12V before JP2   |                   |
| TP6   | DGND at service selector |                   |
| TP7   | DGND at +12 V input      |                   |

Use 2.54 mm male Berg posts on Dev v1 for grabber and hook clips. Keep the
ground posts near their respective measurements and label the supply voltage
or signal level on the PCB. Fit the shared processor's optional posts on
bench units. Leave those posts unpopulated in the panel stack until their
clearance is verified. As Dev v1 logic circuits are captured, group their
probe posts with a nearby ground for the logic analyzer. Use the power posts
with the DVM or scope.

#### Bench and USB backfeed checks

1. With both DC inputs and USB off and the Seed removed, verify J1
   straight-through continuity, ground (including NT1), D1/D2/D3 polarity,
   both JP2 selections and JP1 isolation. Open the Dev signal-group shunts
   and verify isolation before attaching the processor for power-only checks.
   If a test needs J2 physically disconnected with J1 attached, use a verified breakout fixture.
2. With JP2 and JP1 open, apply nominal +12 V to J3 at a low diagnostic
   current limit. Check U1 output at TP4 independently. Step a dummy load
   at TP5 through 100 and 250 mA after checking the parts and fixture
   ratings and setting the supply limit for each step. Record converter
   startup, ripple, load-step response, input current limit and D2 drop.
3. With power off, select JP2 pins 1–2 and fit processor JP1. Repeat the
   load steps at processor TP2 to include the mated contacts and shunts. Then
   disconnect J3, move JP2 to pins 2–3 and repeat using nominal +5 V at
   J4. Use **4.25–5.25 V steady at H39** as the provisional bench window
   and verify that it stays above **4.0 V** during load steps after
   startup. Actual Seed3 current and inrush remain to be measured.
4. To check the carrier in reverse, keep the Seed out and both bench
   supplies disconnected, open JP1 and apply current-limited 5 V to
   Dev v1 TP2. For each JP2 selection, monitor the corresponding inactive
   source. Check TP4 and J3.1 in 12 V mode and J4.1 in 5 V mode. Use a
   1 kΩ load to ground at each measurement point. The provisional pass
   limit is **100 mV across 1 kΩ after 5 seconds** (100 µA into the load).
   Record transient peaks and stop if an inactive branch stays powered.
5. Repeat with the received Seed3. For **USB-only**, start with both
   jumpers open and both external supplies disconnected. Confirm USB
   enumeration and probe H39 and the isolated `CORE_VIN`. Repeat with
   JP1 fitted and each JP2 selection, changing shunts with power off.
   Apply the inactive-branch load and limit to `CORE_VIN` with JP1 open
   and to the source-side points from step 4 with both shunts fitted.
   For **bench-only**, test both JP2 selections with JP1 fitted and the
   USB host disconnected. Apply the same 1 kΩ load and limit to
   device-side VBUS using a USB-C breakout.
6. After each single-source check passes, test **both powered** for each
   JP2 selection, then remove each supply in turn. Monitor H39 and the
   Seed3 3.3 V rails, verify USB enumeration with the data cable, and
   measure voltage on the disabled branch. Use a current measurement with
   known direction if an attached source can sink current. Measure the
   all-off discharge. Repeat on the populated carrier with its intended
   connections to check for injection through signal paths.

KiCad 10.0.8 ERC passes on both sheets. The exported power netlists confirm
the J1 mapping, source and isolation jumper pins, diode directions, and
the Berg probe nets. Physical backfeed and load tests are pending under #14.
The remaining unassigned J1/J2 and Seed socket connections use explicit
placeholders. Replace those markers as the remaining circuits are captured.

Dev v1 has a [left-audio bench selector](left-audio-path.md#optional-dev-v1-analog-bypass)
for comparing the Seed3 path with buffered analog dry. The shared J1/J2
interface and production bypass command remain as specified below.

## Draft numbered pinout

34 signals cross the interface. J1 adds two VIN and six DGND contacts. J2 adds eight AGND contacts.
`Hn` is a physical Seed3 header contact. `I/O → core` means the fitted I/O board drives the signal.
The three front ends reuse each contact number. Reserved and right-channel contacts retain their
roles on boards where the hardware is unpopulated.

### J1, upper connector, 30 logical contacts

Logic signals are in the 3.3 V domain and reference DGND. Pair the two VIN contacts with the nearby
power returns. The selected connector pair must be rated with margin for startup and
continuous current. Parallel contact count alone does not establish that rating.

|   J1 | Net                   | Direction / use                   | Seed3     |
| ---: | ---                   | ---                               | ---       |
|    1 | DGND                  | Power return                      | H40       |
|    2 | CORE_VIN              | I/O → core                        | H39 VIN   |
|    3 | DGND                  | Power return                      | H40       |
|    4 | CORE_VIN              | I/O → core                        | H39 VIN   |
|    5 | DGND                  | Logic return                      | H40       |
|    6 | DISPLAY_SCL           | Bidirectional, open-drain         | H12 / D11 |
|    7 | DISPLAY_SDA           | Bidirectional, open-drain         | H13 / D12 |
|    8 | DGND                  | Logic return                      | H40       |
|    9 | PRESET_ENCODER_A      | I/O → core                        | H4 / D3   |
|   10 | PRESET_ENCODER_B      | I/O → core                        | H5 / D4   |
|   11 | PRESET_ENCODER_PUSH   | I/O → core                        | H6 / D5   |
|   12 | CV_PRESET_PRESENT     | I/O → core, required              | H33 / D26 |
|   13 | DGND                  | Logic return                      | H40       |
|   14 | BYPASS_EFFECTIVE_L    | I/O → core                        | H30 / D23 |
|   15 | BYPASS_EFFECTIVE_R    | I/O → core                        | H31 / D24 |
|   16 | PROCESS_LED_L         | Core → I/O                        | H35 / D28 |
|   17 | PROCESS_LED_R         | Core → I/O                        | H34 / D27 |
|   18 | CV_INPUT_GAIN_PRESENT | I/O → core, reserved              | H1 / D0   |
|   19 | CV_OUTPUT_PRESENT     | I/O → core, reserved              | H8 / D7   |
|   20 | CV_BASS_PRESENT       | I/O → core, reserved              | H9 / D8   |
|   21 | CV_MID_PRESENT        | I/O → core, reserved              | H10 / D9  |
|   22 | CV_TREBLE_PRESENT     | I/O → core, reserved              | H11 / D10 |
|   23 | CV_NOISE_GATE_PRESENT | I/O → core, reserved              | H14 / D13 |
|   24 | BYPASS_GATE_PRESENT_L | I/O → core, reserved              | H36 / D29 |
|   25 | BYPASS_GATE_PRESENT_R | I/O → core, reserved              | H37 / D30 |
|   26 | DGND                  | Expansion return                  | H40       |
|   27 | EXP_GPIO_D1           | Spare, preferred SPI3 MISO        | H2 / D1   |
|   28 | EXP_GPIO_D2           | Spare, preferred SPI3 SCLK        | H3 / D2   |
|   29 | EXP_GPIO_D6           | Spare, preferred SPI3 MOSI        | H7 / D6   |
|   30 | EXP_GPIO_D25          | Spare, preferred SPI3 software CS | H32 / D25 |

### J2, lower connector, 20 logical contacts

Audio contacts use the codec-domain swing and bias. ADC contacts use the qualified unipolar Seed3
ADC range, bounded by its local reference. [#15](https://github.com/tahoma/t3k-diy-euro/issues/15),
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17) and
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24) establish actual voltage limits, bias, source
and load impedances, and powered/unpowered tolerance. Retain adjacent AGND paths. Verify clean audio,
channel isolation, preset CV acquisition and ID margins with the actual cable or mating connector.

|   J2 | Net                    | Direction / use                    | Seed3                    |
| ---: | ---                    | ---                                | ---                      |
|    1 | AGND                   | Audio input L return               | H20                      |
|    2 | SEED_AUDIO_IN_L        | I/O → core                         | H16                      |
|    3 | SEED_AUDIO_IN_R        | I/O → core                         | H17                      |
|    4 | AGND                   | Audio input R return               | H20                      |
|    5 | AGND                   | Audio output L return              | H20                      |
|    6 | SEED_AUDIO_OUT_L       | Core → I/O                         | H18                      |
|    7 | SEED_AUDIO_OUT_R       | Core → I/O                         | H19                      |
|    8 | AGND                   | Audio output R return              | H20                      |
|    9 | CONTROL_INPUT_GAIN_ADC | I/O → core                         | H22 / D15 / A0 / index 0 |
|   10 | CONTROL_OUTPUT_ADC     | I/O → core                         | H23 / D16 / A1 / index 1 |
|   11 | AGND                   | ADC return                         | H20                      |
|   12 | CONTROL_BASS_ADC       | I/O → core                         | H24 / D17 / A2 / index 2 |
|   13 | CONTROL_MID_ADC        | I/O → core                         | H25 / D18 / A3 / index 3 |
|   14 | CONTROL_TREBLE_ADC     | I/O → core                         | H26 / D19 / A4 / index 4 |
|   15 | AGND                   | ADC return                         | H20                      |
|   16 | CONTROL_NOISE_GATE_ADC | I/O → core                         | H27 / D20 / A5 / index 5 |
|   17 | CONTROL_PRESET_ADC     | I/O → core                         | H28 / D21 / A6 / index 6 |
|   18 | AGND                   | PRESET ADC return                  | H20                      |
|   19 | FRONTEND_ID_ADC        | Core-biased sense, resistor on I/O | H29 / D22 / A7 / index 7 |
|   20 | AGND                   | ID coding resistor return          | H20                      |

### Numbering and mating

In the panel-aligned projection as viewed from the **processor-side mating face**, the odd row
is nearest its respective panel edge. J1 has pin 1 at upper left. J2 is rotated 180° relative
to J1 and has pin 1 at lower right. Derive pad mapping from the exact footprint drawings before
capture. The view below runs from panel left to right on both connectors.

~~~text
             TOP EDGE
J1 odd     1   3   5  …  29
J1 even    2   4   6  …  30

J2 even   20  18  …   4   2
J2 odd    19  17  …   3   1
            BOTTOM EDGE
~~~

Map `J1.n → J1.n` and `J2.n → J2.n`. Mirror the opposite face as required by the exact
mating drawings. Mark pin 1 and verify continuity and resistance to reversed, offset and
wrong-header mating before applying power. Use common standoff datums to support the stack
and verify insertion access independently of connector contacts. Connector selection is open.

An optional extension or breakout can lay the boards side by side for probing pads that the
stack covers or for isolating whole connector groups. It must mate with the common J1/J2
hardware. Qualify its keying, continuity, returns, voltage drop and loading, and use the direct
stack for product-representative measurements. The earlier 1.27 mm Samtec SHF/FFSD study is a
reference for a cabled fixture.

## Placement and spacing study

### Centered connector baseline

[Earlier connector and processor envelope study](figures/interboard-envelope-study.png) ·
[Editable drawing](figures/interboard-envelope-study.svg)

Panel coordinates follow the [working front-panel study](front-panel-sketch.md), measured in mm
from the upper-left corner. Trial processor outline is **28.0 × 113.0 mm**, centered horizontally
on each panel with its top at panel y = 8.0 and bottom at y = 121.0. This leaves 1.09 mm per side
to the nominal 6 HP panel edges and 6.17 mm to the 8 HP edges. Neither figure is an assembled
tolerance allowance.

| Item       | PCB-local center (x, y) | Panel y | Row pitch and long span                      | Trial projected area |
| ---        |                    ---: |    ---: | ---                                          | ---                  |
| J1, top    |             (14.0, 5.0) |    13.0 | 1.27 mm pitch, 17.78 mm between end contacts | 27.0 × 8.0 mm        |
| J2, bottom |           (14.0, 108.0) |   116.0 | 1.27 mm pitch, 11.43 mm between end contacts | 20.5 × 8.0 mm        |

**There are 103.0 mm between connector centers**, with both axes horizontal. In this earlier centered
stack trial, panel x = 15.09 mm on Mono and x = 20.17 mm on Stereo for both connectors. The
trial projected areas include the connector body and working room at the footprint. Cable bend,
standoffs and latch/finger access require additional clearance. Carry the final mating datums
onto Dev v1 and place its bring-up posts and shunts outside the processor keepout.

The [Stereo selector stack-up check](stereo-preset-stackup.md#j1-in-the-panel-plane)
compares the current encoder pad projection with this centered J1 trial. Use the same final center
on both mates.

The centered baseline zones clear the illustrative rack rail bands at y = 0–6 and 122.5–128.5 mm.
On both panels, J1 overlaps the rear display and vertical USB-C envelopes in projection.
Both USB-C inlets are 4.84 mm from the right edge in the
[working panel study](front-panel-sketch.md). The provisional USB-C rear body extends
3.16 mm past the right edge on both panels, and intersects the Mono display rear body
by 3.16 × 10.00 mm. Check a compact or asymmetric right-angle receptacle, actual display
housing, inward cable bend, plug insertion path and J1 mating clearance in #20 and #21.

J2 overlaps all three bottom-row jack envelopes on Mono, including `SEL.CV`, and the
two inner audio jack envelopes on Stereo. The outer Stereo audio jack envelopes have
about 0.25 mm plan-view clearance to J2.

Use the [front-panel Z check](front-panel-z-stackup.md) to set the separate faceplate-to-I/O
spacing from the actual controls and mounting hardware.

Start with connector bodies on the inward PCB faces, controls to the panel side and Seed3
facing outward. Sketch the 18 × 51 mm Seed3 body with its long axis vertical and reserve more
room for sockets and USB plug travel. See the [Seed3 dimension drawing, p. 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf).
Include through-hole leads, board thickness, connector tails and insulation
when checking those projections in depth. Try a **10 mm nominal gap between facing PCB surfaces**
in the first CAD mock-up. Derive production spacing from the selected mated pair and actual
standoffs. [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) must check the selected rear body depths,
rack rails, mounting hardware, plug bend/extraction, mating access, encoder push load and
width/depth in both panels. Standoffs should support assembly loads independently of contacts.
[#81](https://github.com/tahoma/t3k-diy-euro/issues/81) covers assembled carrier continuity,
reference/ID, sensing and timing. Dimensions here are layout inputs and remain subject to
that clearance review and hardware evidence.

### Compact product J1 and USB relief trial

This fit model uses a compact fine-pitch SMT pair as a clearance reference. The DIY
connector selection uses through-hole parts. The [PROG and clip study](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route) keeps
the panel jack centers at (25.34, 12.25) mm on Mono and (35.50, 12.25) mm on Stereo. The
50 mm ADT-Link UT2D-UT4D model clears the display and compact J1 at those centers.
The upper-right board edge reliefs make room for the front sleeve and clip. A
separate slot in the shared processor clears the Seed-end sleeve and ribbon return.

| Item                    | Product trial                                                                                                                                                                                                                                                                          |
| ---                     | ---                                                                                                                                                                                                                                                                                    |
| J1 candidate            | Samtec `ERM5-020-05.0-L-DV-K-TR` and `ERF5-020-05.0-L-DV-K-TR`. The [manufacturer pairing](https://www.samtec.com/products/erm5?technicalDetailsblock=true) specifies 40 positions, 0.50 mm pitch and 10.00 mm nominal stack height. The modeled mating envelope is 19 × 8 mm in plan. |
| J1 location             | Processor-local (10.50, 5.00) mm on both product builds. Panel x is 11.59 mm on Mono and 16.67 mm on Stereo at y=13.00 mm. J1 and J2 stay 103 mm apart along panel y.                                                                                                                  |
| USB board passage       | Allow 5.00 × 11.50 mm for the sleeve, with y=6.50–18.00 mm on both panels, x=22.84–27.84 mm on Mono and x=33.00–38.00 mm on Stereo. Open the I/O cutout from the passage to the right board edge.                                                                                      |
| Shared processor relief | Open the upper-right corner from processor-local x=21.75 mm to the right edge, through y=0–10.00 mm. This clears the USB passage with the existing common centered processor position on both variants.                                                                                |
| J1-to-USB passage       | 1.75 mm plan gap on Mono and 6.83 mm on Stereo at those trial positions.                                                                                                                                                                                                               |

The SMT trial maps 30 signals to 40 contacts with ten unused positions. For the through-hole
layout, qualify a 30-contact J1 and 20-contact J2 as a pair at the same mated height. The Samtec
DWM stacker and SLM socket families offer vertical through-hole mating at 1.27 mm contact pitch
and 2.54 mm row spacing near the 10 mm study target. Check exact orderable pairs and small-quantity
availability before assigning footprints. Check PROG and display clearance, solder tail clearance,
polarization, standoffs, board insertion, contact-current derating and rail drop on the actual stack.
For a display mounted on the I/O PCB, include the [J1 clearance trial](front-panel-z-stackup.md#preset-display-on-the-io-pcb)
near panel y = 17.6 mm and check the same placement across all four PCB projects.
[Samtec stacking guide](https://suddendocs.samtec.com/ebrochures/samtec_flexstackingguide.pdf) ·
[DWM stacker](https://www.samtec.com/products/dwm) · [SLM socket](https://www.samtec.com/products/slm)

The [50 mm USB-C route](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route) places
the Seed3 USB mouth at processor-local x=10.50 mm, panel y=42.00 mm, pointing toward the
panel top. It uses an 8.50 mm socket seating budget, a right-angle cable exit toward
the faceplate and a proposed 10.4 × 12.5 mm processor slot.
Check the depth against the target case and power connection before fixing Seed placement. Confirm the physical display tails,
carrier, Seed3, regulator, strain relief and cable service path with the selected parts under
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) and
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35). The diagram shows the product
envelopes at nominal dimensions. [3D stack drawing](figures/usb-c-j1-stack.svg)

### Common connector placement alternatives

Use the same connector pair, contact numbering, and processor-relative mating
datums on Dev, Mono and Stereo. The trials use a centered 28 mm processor and
measure x from its left edge and y from the top of the faceplate. All candidate
centers below are for horizontal bodies. The display and round jack openings
retain their current positions.

| Trial                  | Processor x / panel y, mm | Finding on both panels                                                                                                                                                               |
| ---------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| J1 above SEL           | (9.80, 17.64)             | Leading upper fit trial. The revised stack leaves 1.03 mm nominal from display solder to J1. The exact PROG boot and the processor edge remain the limiting checks.                  |
| J1 below SEL           | (15.25, 36.60)            | About 0.51 mm nominal to the nearby rotated SEL and first pot pads. It sits in the Seed USB cable and plug service zone. Carry forward only if the chosen cable can avoid this area. |
| J2 between CV banks    | (14.75, 99.50)            | 1.01 mm nominal to modeled pads and plug-tip reliefs on each panel after rotating jack footprints. The I/O outline trial ends at y = 122.0 mm. First lower placement to try.         |
| J2 above the audio row | (14.75, 110.25)           | 1.01 mm nominal to pads and reliefs after a different set of jack rotations. The Mono I/O PCB needs a wider local edge to preserve copper margin.                                    |

For J2, the y = 99.50 trial uses 0.50 mm I/O side insets. The minimum
copper-to-edge bounds are 0.36 mm Mono and 0.54 mm Stereo. The y = 110.25
case uses a 0.22 mm side inset in the pad screen. The board-edge and rail
allowances apply to the front I/O PCB. The shared processor can keep its
current outline for these J2 trials. If paired with the upper J1, the two
new connector spacings along y are 81.86 and 92.61 mm respectively. Update
both mating footprints and the independent standoff datums together when
selecting a layout. Include the power header, jack housing orientation and
plug stops, solder tails, copper routing, support and insertion travel in
the next assembled check.

The lower placement calculation reads the actual face-hole locations and
the Qingpu pad and relief from the coupon. The candidate rotations are kept
with the verification code. Final even/odd numbering is independent of
physical orientation. [Pad clearance check](../../hardware/eurorack/interboard_placement_study.py) ·
[Combined upper-stack check](front-panel-z-stackup.md#combined-j1-display-and-prog-fit)

A narrower through-hole mate could expand these corridors. The 3.0 mm
Amphenol Minitek127 socket body is one geometry to compare. Verify the
matching stacker body, approximately 10 mm mated height and one-off purchase
for both contact counts before using it for placement.
[Receptacle drawing](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6180/20021311.pdf) ·
[Stacking matrix](https://cdn.amphenol-cs.com/media/wysiwyg/files/documentation/customerpresentation/minitek127_productpresentation.pdf)

```sh
python3 hardware/eurorack/interboard_placement_study.py
```
