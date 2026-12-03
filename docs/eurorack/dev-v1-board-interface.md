# Shared processing board and mated I/O interface

One Seed3 processing PCB will mate directly to Mono v1, Stereo v1 and Dev v2.
Use the same through-hole J1/J2 mating parts, relative connector centers, orientation, board spacing
and pin mapping on those three I/O boards. Dev v2 can extend past the module footprint to expose
bench controls, section shunts and probe posts. Mate or exchange boards with all power removed,
including USB. Open the [Dev v2 project](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pro)
for the processor-mated bench fixture.

[Single-board Dev v1](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro) carries equivalent
circuits and Seed3 interfaces on local nets with bench isolation. This page specifies the detachable
J1/J2 implementation for the products and Dev v2. [#108](https://github.com/tahoma/t3k-diy-euro/issues/108)
owns the Dev v1 design, [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) owns its assembly and checks,
and [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) owns the initial stock-audio and USB smoke test.

Start design work from the [KiCad project index](../../hardware/eurorack/README.md). The
[frozen Seed3 allocation](decisions/0005-seed3-resource-allocation.md) and
[accepted jack-domain electrical requirements](decisions/0002-electrical-interface-contract.md)
apply across the projects. Work through [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) for the stack and
[#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the circuit/interface review.
The current KiCad symbols capture the logical contacts. Exact connectors, physical pad
mapping, board envelopes and stack height remain to be selected and verified in #20/#34/#35.
[#110](https://github.com/tahoma/t3k-diy-euro/issues/110) designs the passive connector coupon and
[#111](https://github.com/tahoma/t3k-diy-euro/issues/111) measures its mating, clearance and continuity.
[#112](https://github.com/tahoma/t3k-diy-euro/issues/112) develops the processor-mated
[Dev v2 fixture](dev-v2-mated-fixture.md). [#128](https://github.com/tahoma/t3k-diy-euro/issues/128)
measures the first populated pair.

## Board ownership

| PCB                | Owns                                                                                                                                                                                                                                                    |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shared processor   | Rack power and protected rails, +5 V regulator, hardwired Seed3 VIN and left audio stage, left bypass receiver, both bypass pull-ups, encoder bias and filters, ID reference, MIDI RX provision and USB service.                                        |
| Mated I/O boards   | Audio jacks and physical normaling, pots and CV jacks, bypass jack/toggle conditioning, encoder contacts, local display and FX, and the ID coding resistor.                                                                                             |
| Dev v2 fixture     | Right audio stage and bypass receiver, stereo jack/control inventory, I/O section shunts and probe posts, and fixed ID 0x3 (2.7 kΩ).                                                                                                                      |
| Mono v1 (ID 0x1)   | Left panel audio, bypass and FX. Grounds the unused right codec input at J2.3 and leaves J2.7, right bypass and right FX open.                                                                                                                          |
| Stereo v1 (ID 0x2) | Right audio stage and bypass receiver, both audio jack and bypass pairs, and shared parameter controls and selector. LEFT/MONO normaling remains with #17.                                                                                              |

The [Dev v1 control-section plan](dev-v1-control-sections.md) lists the full bench inventory,
current draft coverage, inter-board signals and isolated test sequence.
The [product schematics](product-io-draft.md) show how the fixed jack, bypass and ID circuits mate to the common stages. The [bench serial receiver](dev-v1-midi-select-bus.md)
uses the processor-local expansion header.
Use the [16-position Dev selector](dev-v1-audio-and-id.md#panel-id-shunt)
on standalone Dev v1 to exercise the four assigned identities and the unsupported bands.
Use the onboard Seed3 USB-C port for the first Dev v1 tests. Then qualify the
[factory-terminated PROG connection and mount](usb-c-adapter.md#kit-assembly) on a fixture
that reproduces the product I/O mounting and processor clearance. Test both
external plug orientations.

For the final Mono and Stereo assemblies, prefer parts soldered directly to a PCB and
through-hole controls suited to hand assembly. Use panel hardware and standoffs to transfer
insertion and push loads. Where a cable is needed, prefer a preterminated plug-in assembly.
See the [front-panel assembly preference](requirements.md#accepted-requirements) and the
[fixed-position encoder study](front-panel-sketch.md#fixed-position-encoder-study).

Left rack-level audio crosses J2 to and from the processor input and output stages.
The right stage on Dev v2 and Stereo sends the conditioned codec input and receives codec
output over J2. Verify ±15 V sustained jack faults, channel isolation, ringing, ground
drops and partial-power behavior on the mated assembly. The left 0–5 V PROCESS command
crosses J1.14 to its processor receiver. The right I/O receiver returns an open-drain
signal on J1.15. Both pull-ups are on the processor. Debounce the manual toggle before
selecting the external gate.
Keep the six ADC indices and required PRESET presence routing. The eight remaining presence routes
stay reserved.

The I/O encoder's A, B and push contacts close to DGND, following the
[Daisy Pod contact circuit](hardware-compatibility.md#daisy-pod-push-encoder-reference).
J1.9–11 carry the three contact signals. The processor's **Front-end connectors**
sheet biases them from Seed H38 through 10 kΩ per line and uses 1 kΩ in series
with each GPIO. C60–C62 allow optional 10 nF edge filtering at the GPIO ends.
Start with those capacitors unpopulated and qualify bias, reset and fast turns
with the selected encoder and #95 firmware. Leave JP31–JP33 open during stock
pedal bring-up on Dev v1.
[Processor connector and encoder sheet](figures/processor-interface-encoder-draft.png)

### First Mono audio with the pedal firmware

Use standalone Dev v1, or another qualified pedal-compatible fixture, to exercise the Mono
signal path with an unchanged pedal build and the existing four-slot companion app.
Follow [hardware qualification](hardware-compatibility.md#board-qualification-checklist)
for supply, target identification, and restoration before applying power or flashing.

- Check continuity and GPIO direction with all power removed. The pedal firmware drives
  D24–D27 as preset LEDs. Disconnect any I/O drivers on D24 (right bypass), D25 (SPI spare),
  and D26 (PRESET CV presence). Leave D27 open or verify its right FX load is suitable.
  Leave J8 and J9 unplugged and the SPI 3.3 V link JP2 open.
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

### Standalone Seed3 GPIO access

Dev v1 brings all 12 otherwise unused Seed3 socket contacts to
through-hole bench headers. J8 groups the four generic SPI-capable
spares, DGND, and digital 3.3 V from H38 through the normally open JP2.
J9 provides eight reserved presence lines and two DGND posts. The
headers expose the logic pins directly. Firmware assigns their roles
as needed for each experiment. Pin 1 is marked on both board headers.
[Pinout and first-power checks](dev-v1-bringup.md#seed3-bench-breakouts)

### Power, service and reference

- The processor takes rack ±12 V at J5, protects both rails, and generates +5 V locally
  without rack +5 V. The fixed `CTRL_5V` feed goes through D83 to `CORE_VIN` at
  Seed3 H39. J1.2 and J1.4 export the protected bipolar rails. J1.5 exports
  `CTRL_5V` for the I/O circuits. J1.1/3/8/13/26 return to the processor's DGND domain.
  In the current I/O drafts the bipolar rails reach TP1/TP2. The planned pot/CV
  circuits can use these rails after their integration review.
  Qualify contact and ground drops, rail noise, inrush and partial-power behavior in
  [#14](https://github.com/tahoma/t3k-diy-euro/issues/14). Seed H21/H38 are 3.3 V outputs
  used locally.
- J1 logic uses DGND and 3.3 V levels except the bounded 0–5 V left PROCESS command.
  Check startup defaults, rail ramps and input injection before connecting the Seed.
  Allocate one set of I²C pull-ups once the display is selected in
  [#19](https://github.com/tahoma/t3k-diy-euro/issues/19).
- Rack audio, the attenuated CV links, buffered SEL.CV and panel ID use AGND on J2. The core biases
  `FRONTEND_ID_ADC`; the coding resistor and quiet return stay together at J2.19/.20.
  Verify off-state behavior and settled voltage against the [permanent ID bands](frontend-identification.md).
  Keep the processor's AGND/DGND bond. Review return currents with USB, rack power and
  a loaded panel before accepting the layout.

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

Open **Bench power and service** and **Seed3 carrier** in the
[single-board Dev v1 project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro).
See the [rack inlet and source selector drawing](figures/dev-v1-rack-power.png).

On Dev v1, J5 is a keyed 16-pin inlet for the bench fixture or rack ribbon. Match
pin 1 and the red stripe to −12 V. Pins 1–2 are −12 V, 3–8 are DGND, 9–10
are +12 V, 11–12 are optional rack +5 V, and 13–14 carry `INT_CV_RAW` to
the optional [Select Bus receiver](dev-v1-midi-select-bus.md). Pins 15–16
are unused. Use the local regulator for the initial ±12 V bench setup.
[Doepfer bus orientation drawing](https://doepfer.de/a100_man/A100_bus_orientation.pdf)

JP83 selects the local regulator (1–2) or the protected external feed (2–3)
for the full `CTRL_5V` domain. JP82 selects rack +5 V (1–2) or bench +5 V
from J6 (2–3) for the external path. Fit at most one shunt on each header and
change selections with USB and external power removed. The local rail remains
the default, with JP82 open. Pull JP83 to disconnect the control-feed sources
or bridge the selected contacts with an ammeter for a rail-current measurement.
Q85 is a through-hole P-channel reverse-polarity stage. Its specified maximum
15 mΩ on-resistance at −4.5 V gate drive and 25 °C corresponds to 7.5 mV at
0.5 A. The selector isolates the unused supply. Measure connector, shunt and
board drops with the lowest intended loaded rack voltage.
[Q85 datasheet](https://www.vishay.com/docs/77632/sup70101el.pdf)

With +12 V present, U80 remains energized when JP83 selects the external
feed. JP83 isolates U80's output from `CTRL_5V`, and C83 stays on the
converter side.

JP80 routes `CTRL_5V` through D83 (1–2) or the J6 Seed-only service branch
through optional D84 (2–3) to `CORE_VIN`. JP1 separately disconnects H39.
For a Seed-only J6 service test, leave JP82 and JP83 open. The ±12 V analog
rails follow J5 independently of the 5 V selectors. Check voltage drop,
converter operation, rail isolation and USB backfeed on the assembled board.
[RECOM converter](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf) ·
[Seed3 power, datasheet pp. 10–12](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=10)

1. With USB and supplies disconnected and Seed removed, verify the J5 negative stripe,
   continuity through the protection circuits and the AGND/DGND bond. Start with the
   signal links, JP82 and both VIN jumpers open. Fit JP83 1–2 for the first local-rail test.
2. Current-limit rack-style bipolar power and prove the protected analog rails plus
   `CTRL_5V`. Measure DC, drop/ripple, startup and load steps. Confirm rail margin
   for 20 Vpp into 10 kΩ.
3. With all power off, select normal VIN at JP80 and close JP1. Repeat the VIN load steps
   up to the qualified budget. Exercise each external control-rail selection separately,
   then the Seed-only service branch if D84 is fitted. Use **4.25–5.25 V steady at H39**
   and above **4.0 V** during load steps as provisional bench targets. Check that the
   lowest loaded `CTRL_5V` also clears the CV receiver's startup supervisor.
4. Exercise USB-only, rack-only, +5 V-only, dual-source and all-off cases with the received
   Seed. Check startup and disconnection in both orders, VBUS and disabled-input backfeed,
   rail injection, and the DNP expansion allowance. For an inactive protected source, test
   the provisional 100 mV across 1 kΩ limit after five seconds. Repeat during USB enumeration.
   Record standalone results under [#109](https://github.com/tahoma/t3k-diy-euro/issues/109).

### Product rack-power checkout

Use **Rack power** and **Seed3 carrier and power** in the
[shared processing project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
The product feeds H39 from D83 without a configuration step. TP2 probes the resulting
`CORE_VIN` rail and TP3 provides DGND. The bench +5 V inlet and the power selection
shunts belong to standalone Dev v1. The product left codec output also connects directly to its driver
stage, with [the isolation experiment on Dev v1](left-audio-path.md#optional-dev-v1-analog-bypass).
See [#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the product integration decision.
[Product rack power](figures/processor-rack-power-draft.png) ·
[Seed3 VIN connection](figures/processor-bench-power-draft.png)

With USB and rack power removed, confirm J1/J2 orientation and continuity, J5 negative
stripe and the AGND/DGND bond before attaching a panel. Current-limit rack power at
J5 and check rail startup, ripple and contact drop, first with the Seed removed and then
with the fitted Seed and I/O board. Check the rack-only, USB-only, both-powered and all-off
states with the normal path connected. Measure backfeed and unexpected rail rise with the
inactive source and during USB enumeration. Qualify the assembled design under #21/#39/#105.

## Draft numbered pinout

34 signals cross the interface. J1 uses three supply and five DGND contacts. J2 adds eight AGND contacts.
`Hn` is a physical Seed3 header contact. `I/O → core` means the fitted I/O board drives the signal.
The three front ends reuse each contact number. Reserved and right-channel contacts retain their
roles on boards where the hardware is unpopulated.

### J1, upper connector, 30 logical contacts

J1 supplies the panel and carries its logic. Verify rating and transient drop on the exact
connector. `PROCESS_CMD_L` is a bounded 0–5 V input to the processor receiver.
`BYPASS_EFFECTIVE_R` has its 3.3 V pull-up on the processor and its sink on Dev v2 or Stereo.

|  J1 | Net                   | Direction / use                          | Seed3                |
| --: | --------------------- | ---------------------------------------- | -------------------- |
|   1 | DGND                  | Power return                             | H40                  |
|   2 | AUDIO_+12V            | Core → I/O, protected positive rack rail | —                    |
|   3 | DGND                  | Power return                             | H40                  |
|   4 | AUDIO_-12V            | Core → I/O, protected negative rack rail | —                    |
|   5 | CTRL_5V               | Core → I/O, regulated panel supply       | —                    |
|   6 | DISPLAY_SCL           | Bidirectional, open-drain                | H12 / D11            |
|   7 | DISPLAY_SDA           | Bidirectional, open-drain                | H13 / D12            |
|   8 | DGND                  | Logic return                             | H40                  |
|   9 | SEL_CONTACT_A         | I/O contact to DGND                      | H4 / D3              |
|  10 | SEL_CONTACT_B         | I/O contact to DGND                      | H5 / D4              |
|  11 | SEL_CONTACT_PUSH      | I/O contact to DGND                      | H6 / D5              |
|  12 | SEL_CV_PRESENT_PANEL  | I/O → core, qualified active HIGH        | Receiver → H33 / D26 |
|  13 | DGND                  | Logic return                             | H40                  |
|  14 | PROCESS_CMD_L         | I/O → core, bounded 0–5 V                | Receiver → H30 / D23 |
|  15 | BYPASS_EFFECTIVE_R    | I/O → core, open drain                   | H31 / D24            |
|  16 | PROCESS_LED_L         | Core → I/O                               | H35 / D28            |
|  17 | PROCESS_LED_R         | Core → I/O                               | H34 / D27            |
|  18 | CV_INPUT_GAIN_PRESENT | I/O → core, reserved                     | H1 / D0              |
|  19 | CV_OUTPUT_PRESENT     | I/O → core, reserved                     | H8 / D7              |
|  20 | CV_BASS_PRESENT       | I/O → core, reserved                     | H9 / D8              |
|  21 | CV_MID_PRESENT        | I/O → core, reserved                     | H10 / D9             |
|  22 | CV_TREBLE_PRESENT     | I/O → core, reserved                     | H11 / D10            |
|  23 | CV_NOISE_GATE_PRESENT | I/O → core, reserved                     | H14 / D13            |
|  24 | BYPASS_GATE_PRESENT_L | I/O → core, reserved                     | H36 / D29            |
|  25 | BYPASS_GATE_PRESENT_R | I/O → core, reserved                     | H37 / D30            |
|  26 | DGND                  | Expansion return                         | H40                  |
|  27 | EXP_GPIO_D1           | Spare, preferred SPI3 MISO               | H2 / D1              |
|  28 | EXP_GPIO_D2           | Spare, preferred SPI3 SCLK               | H3 / D2              |
|  29 | EXP_GPIO_D6           | Spare, preferred SPI3 MOSI               | H7 / D6              |
|  30 | EXP_GPIO_D25          | Spare, preferred SPI3 software CS        | H32 / D25            |

### J2, lower connector, 20 logical contacts

Audio contacts carry left rack levels and right codec levels. The six ordinary CV contacts
carry the selected attenuated signals into protected Processing receivers. The buffered SEL.CV
link feeds the local ADC guard. The ADC nodes behind those stages use the qualified unipolar
Seed3 range. Capture these still-open CV contacts on all four mated schematics together.
[Inter-board review](interboard-cv-review.md) · [#15](https://github.com/tahoma/t3k-diy-euro/issues/15),
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17) and
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24) establish actual voltage limits, bias, source
and load impedances, and powered/unpowered tolerance. Retain the adjacent AGND paths. Verify clean audio,
channel isolation, connector faults, preset CV acquisition and ID margins with the actual cable or mating connector.

|  J2 | Net                    | Direction / use                    | Seed3                                           |
| --: | ---------------------- | ---------------------------------- | ----------------------------------------------- |
|   1 | AGND                   | Audio input L return               | H20                                             |
|   2 | RACK_AUDIO_IN_L        | I/O → core, rack-level audio       | Processor input stage → H16                     |
|   3 | SEED_AUDIO_IN_R        | I/O → core, codec-level audio      | H17                                             |
|   4 | AGND                   | Audio input R return               | H20                                             |
|   5 | AGND                   | Audio output L return              | H20                                             |
|   6 | RACK_AUDIO_OUT_L       | Core → I/O, rack-level audio       | H18 → processor output stage                    |
|   7 | SEED_AUDIO_OUT_R       | Core → I/O, codec-level audio      | H19                                             |
|   8 | AGND                   | Audio output R return              | H20                                             |
|   9 | CONTROL_INPUT_GAIN_ATT | I/O → core, attenuated GAIN        | Processing receiver → H22 / D15 / A0 / index 0  |
|  10 | CONTROL_OUTPUT_ATT     | I/O → core, attenuated VOL         | Processing receiver → H23 / D16 / A1 / index 1  |
|  11 | AGND                   | ADC return                         | H20                                             |
|  12 | CONTROL_BASS_ATT       | I/O → core, attenuated LOW         | Processing receiver → H24 / D17 / A2 / index 2  |
|  13 | CONTROL_MID_ATT        | I/O → core, attenuated MID         | Processing receiver → H25 / D18 / A3 / index 3  |
|  14 | CONTROL_TREBLE_ATT     | I/O → core, attenuated HIGH        | Processing receiver → H26 / D19 / A4 / index 4  |
|  15 | AGND                   | ADC return                         | H20                                             |
|  16 | CONTROL_NOISE_GATE_ATT | I/O → core, attenuated THRSH       | Processing receiver → H27 / D20 / A5 / index 5  |
|  17 | SEL_CV_BUFFERED        | I/O → core, buffered SEL.CV        | Processing ADC guard → H28 / D21 / A6 / index 6 |
|  18 | AGND                   | PRESET ADC return                  | H20                                             |
|  19 | FRONTEND_ID_ADC        | Core-biased sense, resistor on I/O | H29 / D22 / A7 / index 7                        |
|  20 | AGND                   | ID coding resistor return          | H20                                             |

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

### KiCad placement and assembly preview

The [processor PCB](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
has 55 placed schematic-linked footprints, including the Seed3 socket, J1/J2
mating patterns, power inlet and regulation, left audio and bypass, and encoder
support. The unrouted trial places J4 and R4–R6. J4 is DNP. The
[current Processor and Mono placement trial](mono-processor-placement-trial.md)
records the projected service clearance and the space needed for control circuits.

![KiCad 3D views of the processor rough-in](figures/processor-rough-in-kicad.png)

Export from the repository root with the outline's upper-left corner
at `(100, 30)` mm as the STEP origin. Use the installed KiCad model libraries
and the repository's CadQuery environment.

```sh
placement_dir=$(mktemp -d)
kicad-cli pcb export step --user-origin 100x30mm --subst-models --no-dnp \
  -o "$placement_dir/processor.step" hardware/eurorack/processor/t3k-euro-processor.kicad_pcb
python3 hardware/eurorack/upper_stack_study.py "$placement_dir" \
  --processor-step "$placement_dir/processor.step" --processor-j1-x 10.15
```

The assembly script replaces the mock processor slab with the actual board
export, placing its B.Cu face toward the rack for both panel widths. It
includes the Seed3 model at the trial socket height. The I/O and faceplate
are upper-section models. The screw-in PROG and motion envelopes come from
the earlier fit study. The current uncut outline intersects that boot
envelope on both widths. Recheck the selected cable, connector, board
relief and assembly access in #35 before routing.

The command omits the three unpopulated encoder filter capacitors. The
generic KiCad capacitor model projects 10.1 mm past the rack-facing PCB
surface. The earlier footprint study assumed a 5.5 mm part. If the filters
are needed, use a capacitor with a verified body height and repeat the
stack check with it included.

### 6 HP processor placement and CV routing room

The trial keeps the common 28 × 113 mm outline. J1 and J2 face the I/O board.
Their through-hole patterns use 1.27 mm along rows and 2.54 mm between rows.
J1 sits at processor-local x = 10.15 mm and panel y = 17.64 mm, 0.35 mm
inboard from the earlier trial to clear the edge rule. J2 stays at x = 14.75 mm
and y = 99.50 mm. Connector order codes, mated height and lead clearances
remain open. [Samtec socket landing pattern](https://suddendocs.samtec.com/prints/slm-d.pdf)

The Seed3 sockets and regulator are on the rack face. The left AD823 is on
the I/O-facing side between the Seed socket rows. The RECOM's 10.4 mm body
exceeds the 10 mm nominal gap between PCBs. Its KiCad model reaches 35.4 mm
from the visible face in the assembly. The rack header reaches 34.0 mm before
its mating plug and ribbon. The vendor Seed3 model at the nominal 8.5 mm seat
reaches 38.2 mm before the USB plug. Recheck cable and seating before approving
the 39.8 mm stack. [RECOM package drawing](https://recom-power.com/pdf/Innoline/R-78E-0.5.pdf)

The earlier placement screen predates removal of the processor's bench links.
It uses footprint courtyards on each mounting face,
opposite-side through-hole pad access, the Seed projection, a 0.5 mm edge
reserve, trial standoffs, and the current PROG and historical ADT reserves.
It screens room near the regulator for quiet analog routing.

| Remaining room                               |      I/O face |    Rack face |  Combined |
| -------------------------------------------- | ------------: | -----------: | --------: |
| Free within the screened outline             |     1,329 mm² |      812 mm² | 2,141 mm² |
| Free from panel y = 50 mm to 100 mm          |       552 mm² |      287 mm² |   839 mm² |
| Largest pocket with both axes at least 5 mm  | 11.9 × 8.1 mm | 7.8 × 5.5 mm |         — |
| Free with the historical ADT reserve removed |     1,462 mm² |      945 mm² | 2,406 mm² |

![6 HP CV component and route clearance screen](figures/processor-6hp-cv-room.png)

[Editable clearance diagram](figures/processor-6hp-cv-room.svg)

The six-cell #15 screen needs at least **2,807 mm²** even with compact flat
DIN0204 passives and shared active-package proxies. An optimistic standing
DIN0204 variant takes **2,438 mm²**, before the reference circuitry and routing.
Lifting the historical ADT reserve alone leaves 2,406 mm², much of it split into
strips. Placing parts under the Seed3 requires separate height and assembly
checks. The six complete through-hole conditioners exceed this trial's available
space. Keep that move open while developing a smaller circuit or partition.

The J2–ADC breakout screen found a **2.25 mm** clear corridor over a short
section. Six 0.25 mm traces with 0.25 mm spacing and edge allowance need
**3.25 mm** on one layer. J2 has 0.22 mm between neighboring pads in each
row, so break the signals out away from the rows. A layer split is a candidate
for #35. Verify pad escape, a continuous reference, separation from the
converter and left audio return, and the longer path to the ADC.

The current trial has zero physical DRC errors and zero schematic-parity
findings. KiCad reports 28 inherited silkscreen warnings and 123 unrouted
connections. PROG relief, component clearances to the I/O board and routing
remain open.

### Common control circuitry on the processor

The earlier footprint-area screen uses the common 28 × 113 mm outline,
which gives 3,164 mm² per face before placement. The 8 HP panel uses the
same outline. The processor schematic and KiCad courtyards give these values.
Area sums include both sides, with parts and mounting keepouts still to be placed.

The encoder passives have a nominal outward-face placement near J1.
The trial keeps at least 0.52 mm to the modeled connector and cable regions.
The nominal envelope in that study assumed a maximum placement depth of
30.3 mm from the visible faceplate surface.
Check pad access, board routing and the final PROG cable on the shared
stack in #35. [Placement preview](figures/processor-encoder-placement.png) ·
[Editable placement diagram](figures/processor-encoder-placement.svg)

| Screen or candidate                                                        | Area (mm²) |
| -------------------------------------------------------------------------- | ---------: |
| Gross two-face area                                                        |      6,328 |
| Earlier processor with both right stages, including Seed and trial J1/J2   |      3,197 |
| Processor encoder parts, including three optional filter sites             |        216 |
| Six CV cells, horizontal axial parts and optimistic shared THT packages    |     +3,851 |
| Trial total with CV cells and encoder                                      |      7,264 |
| Move the right input passives, protection diodes and probe pad             |       −188 |
| Move the whole right input and output stage, including its dual amplifier  |       −435 |
| Move the right bypass receiver and keep its Seed pull-up local             |        −84 |
| Trial total with CV cells and the right stages now off the processor       |      6,745 |

The CV estimate uses 72 axial resistors, 18 radial capacitors and rough DIP
and TO-92 package proxies. It assumes shared actives, fewer capacitors than
the literal fixture and a separate solution for the pot buffers. These are
footprint proxies, with through-hole electrical equivalents still to be
qualified. References, SEL.CV, standoffs, plug travel and routing need
additional space. Standing resistors reduce the area estimate by about
1,000 mm² but consume inter-board height and still require an actual placement
screen. [CV fixture](protected-cv-prototypes.md) ·
[#35 placement](https://github.com/tahoma/t3k-diy-euro/issues/35)

For #16, trial panel pots and switched jacks with one selected analog signal
per parameter on the current six J2 contacts. Keep scaling, filtering and
powered-off ADC protection on the processor in this trial. Reusing the #15
pot buffer on the processor would add six wiper feeds and six buffered returns
to the fit problem, plus two shared pot references. With passive panel
normaling, qualify wiper loading against the 100 kΩ target, loaded tapers,
jack overlap, fault current, reference backfeed and ADC acquisition before
changing the J2 pinout. With a nominal 10 kΩ linear pot, a 2.2 kΩ
series limiter and the fixture's 99.68 kΩ load biased at 0.169 V, removing
the wiper buffer adds up to 68 mV of unipolar and 49 mV of bipolar wiper
error across travel. This estimate excludes part tolerances and transients.
A candidate generates the pot references on each I/O board from the
protected ±12 V feeds that also supply the right audio stages on Dev v2 and
Stereo. On single-board Dev v1, these rail feeds and analog paths are local. Preserve the
Seed ADC indices, SEL.CV sensing, the nine presence contacts and SPI spares.

The right in/out halves share U21, separate from the left channel's U20.
The whole right audio stage and the bypass receiver sit on Dev v2 and
Stereo and save about 519 mm² of footprint courtyard on the processor.
The right audio signals cross J2.3 and J2.7 at codec levels. Recheck those
returns, the unused Mono input termination,
partial-power behavior and the bypass receiver's default dry state before
changing the interface contract. The optional DG419 and raw MIDI receiver
already live on stand-alone Dev fixtures. The processor's DNP RX
provision is small and stays allocated under
[ADR 0004](decisions/0004-midi-expansion-reservation.md).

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
onto Dev v2 and place its bring-up posts and shunts outside the processor keepout.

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
datums on Dev v2, Mono and Stereo. The trials use a centered 28 mm processor and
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
