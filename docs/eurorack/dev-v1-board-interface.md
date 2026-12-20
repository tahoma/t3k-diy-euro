# Shared processing board and mated I/O interface

One Seed3 processing PCB will mate directly to Mono v1, Stereo v1 and Dev v2.
Use the same through-hole mating parts, relative connector centers, orientation, board spacing
and pin mapping on those three I/O boards. Dev v2 can extend past the module footprint to expose
bench controls, section shunts and probe posts. Mate or exchange boards with all power removed,
including USB. Open the [Dev v2 project](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pro)
for the processor-mated bench fixture.

[Single-board Dev v1](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro) carries equivalent
circuits and Seed3 interfaces on local nets with bench isolation. This page specifies the detachable
interface for the products and Dev v2. [#108](https://github.com/tahoma/t3k-diy-euro/issues/108)
owns the Dev v1 design, [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) owns its assembly and checks,
and [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) owns the initial stock-audio and USB smoke test.

Start design work from the [KiCad project index](../../hardware/eurorack/README.md). The
[frozen Seed3 allocation](decisions/0005-seed3-resource-allocation.md) and
[accepted jack-domain electrical requirements](decisions/0002-electrical-interface-contract.md)
apply across the projects. Work through [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) for the stack and
[#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the circuit/interface review.
The [native product floorplan](product-placement.md#mating-and-panel-registration)
uses J1/J2/J3 (22/14/14 contacts) and an M2 standoff at panel-relative X+6.35/Y40.90 mm.
**Connector numbers in the text below are physical KiCad pads.** The
[pinout](#draft-numbered-pinout) lists the logical J1/J2 signal groups alongside those
pads for cross-reference to the electrical specifications. Dev v2 reflects the same
geometry for an upward-facing stack. Check fit and assembly in #20 and the electrical
contract in #34 before releasing the interface.
[#110](https://github.com/tahoma/t3k-diy-euro/issues/110) designs the passive connector coupon and
[#111](https://github.com/tahoma/t3k-diy-euro/issues/111) measures its mating, clearance and continuity.
[#112](https://github.com/tahoma/t3k-diy-euro/issues/112) develops the processor-mated
[Dev v2 fixture](dev-v2-mated-fixture.md). [#128](https://github.com/tahoma/t3k-diy-euro/issues/128)
measures the first populated pair.

## Board ownership

| PCB                | Owns                                                                                                                                                                                                                                                    |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shared processor   | Rack power and protected rails, +5 V regulator, hardwired Seed3 VIN and left audio stage, left bypass receiver, both bypass pull-ups, encoder bias and filters, ID reference, MIDI RX/plug-detect provision and USB service.                            |
| Mated I/O boards   | Audio jacks and physical normaling, pots and CV jacks, bypass jack/toggle conditioning, encoder contacts, local display and FX, and the ID coding resistor.                                                                                             |
| Dev v2 fixture     | Right audio stage and bypass receiver, stereo jack/control inventory, I/O section shunts and probe posts, and fixed ID 0x3 (2.7 kΩ).                                                                                                                    |
| Mono v1 (ID 0x1)   | Left panel audio, bypass and FX. Grounds the unused right codec input at J1.3 and leaves J1.7, right bypass and right FX open.                                                                                                                          |
| Stereo v1 (ID 0x2) | Right audio stage and bypass receiver, both audio jack and bypass pairs, and shared parameter controls and selector. LEFT/MONO normaling remains with #17.                                                                                              |

The [Dev v1 control and isolation guide](dev-v1-control-sections.md) lists the full bench inventory,
its local shunts, and the equivalent inter-board signals on the mated designs.
The [product schematics](product-io-draft.md) show how the fixed jack, bypass and ID circuits mate to the common stages. The [bench serial receiver](dev-v1-midi-select-bus.md)
connects locally to the standalone Dev v1 Seed3 through isolation links.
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
[SEL encoder and inventory](front-panel-sketch.md#sel-encoder-and-inventory).

Left rack-level audio crosses J1.2 and J1.6 to and from the processor input and output stages.
The right stage on Dev v2 and Stereo sends the conditioned codec input and receives codec
output over J1.3 and J1.7. Verify ±15 V sustained jack faults, channel isolation, ringing, ground
drops and partial-power behavior on the mated assembly. The left 0–5 V PROCESS command
crosses J2.12 to its processor receiver. The right I/O receiver returns an open-drain
signal on J2.13. Both pull-ups are on the processor. Debounce the manual toggle before
selecting the external gate.
Keep the six ADC indices and required PRESET presence routing. The eight remaining presence routes
stay reserved.

The I/O encoder's A, B and push contacts close to DGND, following the
[Daisy Pod contact circuit](hardware-compatibility.md#daisy-pod-push-encoder-reference).
J2.7–9 carry the three contact signals. The processor's **Front-end connectors**
sheet biases them from Seed H38 through 10 kΩ per line and uses 1 kΩ in series
with each GPIO. Processing provides optional 10 nF edge filters at the
encoder B and push inputs (C61 and C62). Dev v1 provides filter lands on
all three inputs (C60–C62). Start with the capacitors unpopulated and
qualify bias, reset and fast turns with the selected encoder in #95.
Revisit a Processing encoder A filter if bench timing calls for it.
Leave JP31–JP33 open during stock pedal bring-up on Dev v1.
[Processor connector and encoder sheet](../../hardware/eurorack/processor/t3k-euro-processor-interboard.kicad_sch) ·
[Standalone Dev v1 encoder filter sheet](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-encoder-filter.kicad_sch)

### First Mono audio with the pedal firmware

Use standalone Dev v1, or another qualified pedal-compatible fixture, to exercise the Mono
signal path with an unchanged pedal build, the existing companion app, and a four-slot bank.
The [stock-audio procedure](dev-v1-bringup.md#stock-mono-audio-and-four-slot-bank)
specifies the isolated Seed pins, fixed ADC levels, left audio links, and onboard USB test.
Record the fixture and results in [#3](https://github.com/tahoma/t3k-diy-euro/issues/3)
and [#109](https://github.com/tahoma/t3k-diy-euro/issues/109). Then use the same bank and app
for the first encoder firmware test in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
[Seed3 qualification checklist](hardware-compatibility.md#board-qualification-checklist)

### Standalone Seed3 GPIO access

Dev v1 brings all 12 otherwise unused Seed3 socket contacts to
through-hole bench headers. J8 groups the four generic SPI-capable
spares, DGND, and digital 3.3 V from H38 through the normally open JP2.
J9 provides eight reserved presence lines and two DGND posts. The
onboard detectors reach those lines through JP3001–JP3008. The optional
MIDI plug detector can reach D6 on J8.2 through JP1702. Keep those shunts
open through stock bring-up and leave JP1702 open for SPI testing.
Pin 1 is marked on both board headers.
[Pinout and first-power checks](dev-v1-bringup.md#seed3-bench-breakouts)

### Power, service and reference

- The processor takes rack ±12 V at J5, protects both rails, and generates +5 V locally
  without rack +5 V. The fixed `CTRL_5V` feed goes through D83 to `CORE_VIN` at
  Seed3 H39. J2.2 and J2.4 export the protected bipolar rails. J1.21 exports
  `CTRL_5V` for the I/O circuits. J1.22, J2.1/.3/.11 and J3.10 provide DGND.
  Probe ±12 V on J2.2/.4 where a dedicated test pad is unavailable.
  Qualify contact and ground drops, rail noise, inrush and partial-power behavior in
  [#14](https://github.com/tahoma/t3k-diy-euro/issues/14). Seed H21/H38 are 3.3 V outputs
  used locally.
- Panel logic uses DGND and 3.3 V levels except the bounded 0–5 V left PROCESS command.
  Check startup defaults, rail ramps and input injection before connecting the Seed.
  The display supplies the I²C pull-ups. Verify bus loading and rise time in
  [#19](https://github.com/tahoma/t3k-diy-euro/issues/19).
- Rack audio, the attenuated CV links, buffered SEL.CV and panel ID use AGND on J1. The core biases
  `FRONTEND_ID_ADC`. The coding resistor and quiet return stay together at J1.19/.20.
  Verify off-state behavior and settled voltage against the [permanent ID bands](frontend-identification.md).
  Keep the processor's AGND/DGND bond. Review return currents with USB, rack power and
  a loaded panel before accepting the layout.

- Route PROG independently of the inter-board signal contacts to the Seed3 USB-C port with the
  [factory-terminated extender](usb-c-adapter.md#shared-mechanical-placement-and-seating). Use catalog
  mounting hardware to carry insertion and withdrawal loads.
  [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) verifies orientation, CC/data,
  VBUS/backfeed, shielding and routine updates. Keep rear access to BOOT/RESET for forced recovery.
  [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) can qualify the received Seed3 standalone
  before attaching Dev v1. Verify the connected USB-only, rack-only, both-supplied and off states
  before treating the assembled circuit as qualified.
- Reserve conditioned MIDI RX at J3.11 to D14/H15 and independent plug detect at J3.13
  to D6/H7. A later isolated panel receiver can use CTRL_5V and DGND on J1.21/.22.
  [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) owns Processing conditioning and
  routing. Keep the panel I²C bus on J2.5/.6 and J3.12/.14 for GPIO and Processor ID.
  SD, Select Bus and rack bus CV/gate have no allocated contacts.

### Dev v1 bench power draft (#14)

Open **Bench power and service** and **Seed3 carrier** in the
[single-board Dev v1 project](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro).
[Rack inlet and source selectors](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-power.kicad_sch) ·
[Seed3 VIN source and isolation](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1-seed3.kicad_sch)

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

Use the [first-power checklist](dev-v1-bringup.md) for shunt states,
current-limited rail testing, load transients, and USB backfeed. Verify
that the lowest loaded `CTRL_5V` clears the CV receiver's startup supervisor
and the analog rails support 20 Vpp output into 10 kΩ. Record powered
results under [#109](https://github.com/tahoma/t3k-diy-euro/issues/109).

### Product rack-power checkout

Use **Rack power** and **Seed3 carrier and power** in the
[shared processing project](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pro).
The product feeds H39 from D83 without a configuration step. TP2 probes the resulting
`CORE_VIN` rail and TP3 provides DGND. The bench +5 V inlet and the power selection
shunts belong to standalone Dev v1. The product left codec output also connects directly to its driver
stage, with [the isolation experiment on Dev v1](left-audio-path.md#dev-v1-codec-output-isolation).
See [#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the product integration decision.
[Product rack power](../../hardware/eurorack/processor/t3k-euro-processor-power.kicad_sch) ·
[Seed3 VIN connection](../../hardware/eurorack/processor/t3k-euro-processor-carrier.kicad_sch)

With USB and rack power removed, confirm J1/J2/J3 orientation and continuity, J5 negative
stripe and the AGND/DGND bond before attaching a panel. Current-limit rack power at
J5 and check rail startup, ripple and contact drop, first with the Seed removed and then
with the fitted Seed and I/O board. Check the rack-only, USB-only, both-powered and all-off
states with the normal path connected. Measure backfeed and unexpected rail rise with the
inactive source and during USB enumeration. Qualify the assembled design under #21/#39/#105.

## Draft numbered pinout

The [three physical mates](#numbering-and-mating) carry 34 signals, three supply
contacts, five DGND returns and eight AGND returns. **Use the PCB column for probing.**
The logical column names the group and contact used in the interface contracts.
`Hn` is the Seed3 header number at Processing J30. `I/O → core` means the fitted
I/O board drives the signal. Reserved and right-channel contacts retain their
numbers on boards where the hardware is unpopulated.

### Logical J1 group for power and controls

Check the supply ratings and transient voltage drop across the mated contacts. `PROCESS_CMD_L` is a bounded 0–5 V input to the processor receiver.
`BYPASS_EFFECTIVE_R` has its 3.3 V pull-up on the processor and its sink on Dev v2 or Stereo.

| Logical | PCB   | Net                   | Direction / use                          | Seed3                |
| ------- | ----- | --------------------- | ---------------------------------------- | -------------------- |
| J1.1    | J2.1  | DGND                  | Power return                             | H40                  |
| J1.2    | J2.2  | AUDIO_+12V            | Core → I/O, protected positive rack rail | —                    |
| J1.3    | J2.3  | DGND                  | Power return                             | H40                  |
| J1.4    | J2.4  | AUDIO_-12V            | Core → I/O, protected negative rack rail | —                    |
| J1.5    | J1.21 | CTRL_5V               | Core → I/O, regulated panel supply       | —                    |
| J1.6    | J2.5  | DISPLAY_SCL           | Bidirectional, open-drain                | H12 / D11            |
| J1.7    | J2.6  | DISPLAY_SDA           | Bidirectional, open-drain                | H13 / D12            |
| J1.8    | J1.22 | DGND                  | Logic return                             | H40                  |
| J1.9    | J2.7  | SEL_CONTACT_A         | I/O contact to DGND                      | H4 / D3              |
| J1.10   | J2.8  | SEL_CONTACT_B         | I/O contact to DGND                      | H5 / D4              |
| J1.11   | J2.9  | SEL_CONTACT_PUSH      | I/O contact to DGND                      | H6 / D5              |
| J1.12   | J2.10 | SEL_CV_PRESENT_PANEL  | I/O → core, qualified active HIGH        | Receiver → H33 / D26 |
| J1.13   | J2.11 | DGND                  | Logic return                             | H40                  |
| J1.14   | J2.12 | PROCESS_CMD_L         | I/O → core, bounded 0–5 V                | Receiver → H30 / D23 |
| J1.15   | J2.13 | BYPASS_EFFECTIVE_R    | I/O → core, open drain                   | H31 / D24            |
| J1.16   | J2.14 | PROCESS_LED_L         | Core → I/O                               | H35 / D28            |
| J1.17   | J3.1  | PROCESS_LED_R         | Core → I/O                               | H34 / D27            |
| J1.18   | J3.2  | CV_INPUT_GAIN_PRESENT | I/O → core, reserved                     | H1 / D0              |
| J1.19   | J3.3  | CV_OUTPUT_PRESENT     | I/O → core, reserved                     | H8 / D7              |
| J1.20   | J3.4  | CV_BASS_PRESENT       | I/O → core, reserved                     | H9 / D8              |
| J1.21   | J3.5  | CV_MID_PRESENT        | I/O → core, reserved                     | H10 / D9             |
| J1.22   | J3.6  | CV_TREBLE_PRESENT     | I/O → core, reserved                     | H11 / D10            |
| J1.23   | J3.7  | CV_NOISE_GATE_PRESENT | I/O → core, reserved                     | H14 / D13            |
| J1.24   | J3.8  | BYPASS_GATE_PRESENT_L | I/O → core, reserved                     | H36 / D29            |
| J1.25   | J3.9  | BYPASS_GATE_PRESENT_R | I/O → core, reserved                     | H37 / D30            |
| J1.26   | J3.10 | DGND                  | Expansion return                         | H40                  |
| J1.27   | J3.11 | MIDI_RX_EXP           | Reserved conditioned MIDI RX             | Receiver → H15 / D14 |
| J1.28   | J3.12 | EXP_GPIO_D2           | Generic internal GPIO                    | H3 / D2              |
| J1.29   | J3.13 | MIDI_PLUG_PRESENT     | Reserved MIDI plug detect, active HIGH   | H7 / D6              |
| J1.30   | J3.14 | EXP_GPIO_D25          | Startup Processor ID and generic GPIO    | H32 / D25            |

### Logical J2 group for audio, CV and panel ID

Audio contacts carry left rack levels and right codec levels. The six ordinary CV contacts
carry the selected attenuated signals into protected Processing receivers. The buffered SEL.CV
link feeds the local ADC guard. The ADC nodes behind those stages use the qualified unipolar
Seed3 range. Verify changes against all four mated schematics together.
[Inter-board review](interboard-cv-review.md) · [#15](https://github.com/tahoma/t3k-diy-euro/issues/15),
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17) and
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24) establish actual voltage limits, bias, source
and load impedances, and powered/unpowered tolerance. Retain the adjacent AGND paths. Verify clean audio,
channel isolation, connector faults, preset CV acquisition and ID margins with the actual mating connectors.

| Logical | PCB   | Net                    | Direction / use                    | Seed3                                           |
| ------- | ----- | ---------------------- | ---------------------------------- | ----------------------------------------------- |
| J2.1    | J1.1  | AGND                   | Audio input L return               | H20                                             |
| J2.2    | J1.2  | RACK_AUDIO_IN_L        | I/O → core, rack-level audio       | Processor input stage → H16                     |
| J2.3    | J1.3  | SEED_AUDIO_IN_R        | I/O → core, codec-level audio      | H17                                             |
| J2.4    | J1.4  | AGND                   | Audio input R return               | H20                                             |
| J2.5    | J1.5  | AGND                   | Audio output L return              | H20                                             |
| J2.6    | J1.6  | RACK_AUDIO_OUT_L       | Core → I/O, rack-level audio       | H18 → processor output stage                    |
| J2.7    | J1.7  | SEED_AUDIO_OUT_R       | Core → I/O, codec-level audio      | H19                                             |
| J2.8    | J1.8  | AGND                   | Audio output R return              | H20                                             |
| J2.9    | J1.9  | CONTROL_INPUT_GAIN_ATT | I/O → core, attenuated GAIN        | Processing receiver → H22 / D15 / A0 / index 0  |
| J2.10   | J1.10 | CONTROL_OUTPUT_ATT     | I/O → core, attenuated VOL         | Processing receiver → H23 / D16 / A1 / index 1  |
| J2.11   | J1.11 | AGND                   | ADC return                         | H20                                             |
| J2.12   | J1.12 | CONTROL_BASS_ATT       | I/O → core, attenuated LOW         | Processing receiver → H24 / D17 / A2 / index 2  |
| J2.13   | J1.13 | CONTROL_MID_ATT        | I/O → core, attenuated MID         | Processing receiver → H25 / D18 / A3 / index 3  |
| J2.14   | J1.14 | CONTROL_TREBLE_ATT     | I/O → core, attenuated HIGH        | Processing receiver → H26 / D19 / A4 / index 4  |
| J2.15   | J1.15 | AGND                   | ADC return                         | H20                                             |
| J2.16   | J1.16 | CONTROL_NOISE_GATE_ATT | I/O → core, attenuated THLD        | Processing receiver → H27 / D20 / A5 / index 5  |
| J2.17   | J1.17 | SEL_CV_BUFFERED        | I/O → core, buffered SEL.CV        | Processing ADC guard → H28 / D21 / A6 / index 6 |
| J2.18   | J1.18 | AGND                   | PRESET ADC return                  | H20                                             |
| J2.19   | J1.19 | FRONTEND_ID_ADC        | Core-biased sense, resistor on I/O | H29 / D22 / A7 / index 7                        |
| J2.20   | J1.20 | AGND                   | ID coding resistor return          | H20                                             |

### Numbering and mating

In a panel-aligned view of the product, J1 sits beside the top display,
J2 at the lower left and J3 at the lower right. Processing carries the
DWM headers on F.Cu. Mono and Stereo carry the corresponding SLM sockets
on B.Cu. The Dev v2 sockets face up on F.Cu, so the bench fixture
reflects the product geometry across X114 mm. Use the
[product coordinates](product-placement.md#mating-and-panel-registration)
and [bench coordinates](dev-v2-mated-fixture.md#upward-processor-mount)
for the respective assemblies.

Each physical pad mates to the same number on the matching connector.
Check all 50 pad pairs with the [mating checker](../../tools/check_dev_v2_mating.py).
Inspect pin-1 marks, exclude reversed or offset mating, and verify continuity
and clearance on the coupon before applying power.

## Placement and spacing study

### KiCad placement and assembly preview

Inspect the [native Processing PCB](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
alongside the [board and stack views](board-mockups.md#multi-board-stacks).
The [shared stack model](usb-c-adapter.md#shared-mechanical-placement-and-seating)
uses a nominal 10 mm gap between the facing circuit boards. The M2 screw
and spacer retain the stack independently of the three connectors.
Confirm mated height, solder-tail clearances, retention and tool access
before release. The bottom PROG reliefs remain provisional under
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21).
[Exact connector candidates and stock](retail-sourcing-audit.md#j1j2j3-mating-set)

### Product soldering faces

Processing uses F.Cu for SMT. Mono and Stereo use B.Cu. Insert panel
controls from F.Cu on the I/O boards and the Seed3 sockets and rack
connector from B.Cu on Processing. Through-hole parts inserted from the
SMT face must be soldered from the opposite face.

| Board      | SMT face | Parts soldered from the opposite face |
| ---------- | -------- | ------------------------------------- |
| Processing | F.Cu     | J1, J2, J3                            |
| Mono       | B.Cu     | J1, J2, J3, Q1, U1101, U1106          |
| Stereo     | B.Cu     | J1, J2, J3, Q1100, Q1101, U1100, U703 |

Processing C80–C82 and U80 insert from the rack face. C83 uses a front
0603 land. Check the fitted cans and power ribbon against the Seed3 and
PROG assembly before release.
[Assembly direction](decisions/0011-single-product-v1-layouts.md) ·
[Placement clearances](product-placement.md#clearance-review-before-routing)

### Common control circuitry on the processor

The [two-board CV layout](two-board-cv-feasibility.md#electrical-cut-and-routing-gates)
keeps the pot references, buffered wipers, jack normaling, limiters and
attenuators on the I/O board. Each attenuated control crosses J1 once.
Processing carries the six protected receivers, their shared supplies
and the Seed-side SEL.CV protection alongside encoder support, rack
power and the U20 left audio stage.

Stereo and Dev v2 carry the right audio stage at U21 and the right
bypass receiver. J1.3 and J1.7 carry the two codec-level right audio
signals. Check those returns, the unused Mono input termination,
partial-power behavior and default bypass state on the assembled
pair. Standalone Dev v1 carries the equivalent local stages with
[split jumpers](dev-v1-control-sections.md#io-and-processing-split-jumpers)
and the experimental TRS MIDI and Select Bus receivers.
[Expansion decision](decisions/0004-midi-expansion-reservation.md)
