# Dev v1 controls and section isolation

Use the Stereo inventory as the bench superset. Single-board Dev v1 has room to expose both
audio channels and bypass pairs, the six shared parameter controls, and the
shared preset controls so each section can be tested on its own. The front-end
identity selects a diagnostic or firmware profile. It does not supply missing
I/O circuitry or establish support for a product profile. Use the J1/J2 columns below to cross-check the mated Dev v2 interface. Dev v1
implements these signal domains as local nets.
Start with isolated bench power, onboard Seed3 USB and the stock left-audio path before the
four-slot encoder milestone. [Dev v1 design](https://github.com/tahoma/t3k-diy-euro/issues/108) ·
[Dev v1 assembly](https://github.com/tahoma/t3k-diy-euro/issues/109) ·
[Frozen pin allocation](decisions/0005-seed3-resource-allocation.md) ·
[Mated interface](dev-v1-board-interface.md)

## Inventory and capture status

| Section           | Bench superset                                                                  | Current scope and owner                                                                    |
| ----------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Audio             | IN.L, IN.R, OUT.L and OUT.R. Mono uses IN and OUT on the left path.             | Left/right drafts and shunts in #17. Product jack normaling remains open.                  |
| Parameters        | GAIN, THRSH, VOL, LOW, MID and HIGH pots and their six matching CV jacks.       | #15 defines the protected cell. #16 replicates it. #24 qualifies acquisition.              |
| Manual preset     | One preset encoder with phase A, phase B and a push, labeled SEL.               | Reuse the mated contact circuit. #95 owns the four-slot test. #28 owns final behavior.     |
| Preset CV         | One SEL.CV jack and separate insertion detection.                               | #15/#16 own its conditioner and sensing. #24/#28 qualify patched 0 V.                      |
| Bypass and FX     | BYP.L and BYP.R maintained toggles and held-gate jacks, plus two FX indicators. | #18 left/right command drafts. FX drivers remain follow-on.                                |
| Preset indication | Shared two-digit PRESET display.                                                | #8/#19 select and build the electrical interface. #30 drives it.                           |
| USB and recovery  | USB-C access labeled PROG, with service access to the Seed3 BOOT/RESET.         | Use Seed3 onboard USB-C at the bench. #21 owns the product inlet/harness.                  |

These sections account for six parameter pots, one push encoder, thirteen signal
jacks, two bypass toggles, two FX LEDs, one display and one USB-C access point.
Keep the bench service headers and posts separate from panel controls. The
[left audio draft](left-audio-path.md) and [left bypass draft](dev-v1-bypass-controls.md)
describe captured circuits and their bench jumpers. The [#15 CV prototypes](protected-cv-prototypes.md)
provide separate parameter and SEL.CV circuit drafts for characterization.

## Standalone parameter input draft

The [Dev v1 schematic](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro)
uses one repeated sheet for GAIN/LOW, THRSH/MID and VOL/HIGH. Each section
buffers an Alpha 10 kΩ linear pot with a through-hole AD823ANZ candidate.
The Same Sky jack's tip normal selects the buffered wiper with the jack empty
and the external CV when patched. A 2.20 kΩ series resistor limits current
during contact overlap. Use AGND for the references, pots and jack sleeves.
The independent ring normal serves [plug insertion sensing](#dev-v1-plug-insertion-sensing).
[Parameter bank overview](figures/dev-v1-parameter-controls-draft.png) ·
[Unipolar and bipolar pair](figures/dev-v1-parameter-pair-draft.png)

JP2600 and JP2601 connect the onboard positive and negative pot references.
Start with both links open. Measure the isolated sources and then fit both
shunts, with power removed, to check loaded rails at TP2600 and TP2601.
The three unipolar pots use AGND at their low end. The EQ pots use the
negative reference at their low end. The buffers run from protected analog rails.
[Onboard pot references](figures/dev-v1-pot-references-local.png) ·
[Earlier pot reference study](figures/dev-v1-pot-references-draft.png)

Each channel has separate probe posts for the raw jack/wiper signal and
the return side of its ADC shunt. Keep the shunts open for first power.
A 47 kΩ pull-down defines each disconnected Seed ADC. Raw test nodes can
carry rack voltage. Use the Seed-side shunt pins for the bounded stock
smoke stimulus.

| Parameter | Raw signal post | Conditioned return post | ADC shunt |
| --------- | --------------- | ----------------------- | --------- |
| GAIN      | TP900           | TP901                   | JP900     |
| THRSH     | TP930           | TP931                   | JP930     |
| VOL       | TP960           | TP961                   | JP960     |
| LOW       | TP972           | TP973                   | JP972     |
| MID       | TP1002          | TP1003                  | JP1002    |
| HIGH      | TP1032          | TP1033                  | JP1032    |

### I/O and Processing split jumpers

Seven default-open 2.54 mm through-hole headers divide the analog
paths where the product boards mate. Fit the headers and leave the
shunt caps off for first power and stock smoke. Each pin has a separate
male probe post accessible with the shunt installed or removed. Use the
listed nearby AGND post for the instrument return and keep the board's
analog return connected. Change shunts with power removed.
[Proposed product signal domains](https://github.com/tahoma/t3k-diy-euro/pull/151)

| Control | Product contact | Split shunt | I/O probe (pin 1) | Processing probe (pin 2) | Nearby AGND |
| ------- | --------------- | ----------- | ----------------- | ------------------------ | ----------- |
| GAIN    | J2.9            | JP2701      | TP2711            | TP2721                   | TP2700      |
| THRSH   | J2.16           | JP2706      | TP2716            | TP2726                   | TP2700      |
| VOL     | J2.10           | JP2702      | TP2712            | TP2722                   | TP2708      |
| LOW     | J2.12           | JP2703      | TP2713            | TP2723                   | TP1107      |
| MID     | J2.13           | JP2704      | TP2714            | TP2724                   | TP1107      |
| HIGH    | J2.14           | JP2705      | TP2715            | TP2725                   | TP2709      |
| SEL.CV  | J2.17           | JP2707      | TP2717            | TP2727                   | TP117       |

The six parameter I/O probes connect after the 86.6 kΩ series and
20.0 kΩ ground legs. R2731–R2736 are the series resistors. R2741–R2746
are the ground resistors. Fit either one axial through-hole resistor or
one 1206 resistor of the specified value and tolerance per reference.
Both options use the same nets.

After completing source and return routing, compare the raw jack tip
and I/O probe with the split shunt open to verify pot normaling, jack
CV selection and divider ratio. The
divider's nominal unloaded output is 0.1876 times the selected voltage
with a 16.25 kΩ source impedance. A −5 V EQ input gives about −0.938 V
at the split. The Processing posts are wired to the through-hole receiver
inputs. Drive each post with the bounded equivalent voltage and source
impedance to check the Processing half independently.

JP2707 opens the signal after the low-impedance SEL.CV buffer and
before the Seed-side guard. Keep the 2.2 MΩ summing node inside the
guarded buffer area. Keep the A6 shunt JP1101 and D26 shunt JP1102
open for first power and stock firmware.

Keep the original ADC shunts open during the split tests. Their
Seed-side pins remain the entry points for bounded stock firmware
stimulus. Close each split shunt after both halves pass independently
to check transfer under the real receiver load. Validate the connector
and return path on the mated pair in [#128](https://github.com/tahoma/t3k-diy-euro/issues/128).

### Routing checkpoint

The integrated standalone schematic adds 175 footprints for the six
parameter receivers, shared supply supervision, buffered SEL.CV and
D26 normal-contact detection. The previous 22 airwires covered the earlier
schematic. See the [integrated board](dev-v1-placement.md#native-protected-cv-integration)
for the current placement and routing.

## Protected conditioning at the bench

Each parameter uses the buffered pot, normalled jack and attenuator.
The through-hole receiver uses AQW212EH input and output contacts,
a 2.8 V MCP6022 gain and offset stage, a 470 Ω/100 nF filter, a
1.50 kΩ limiter and a normally conducting J111 before the Seed shunt.
The shared comparator qualifies H21, 2.8 V and both protected analog
rails at nominal 3.0875 V, 2.625 V, +9.75 V and −11.0 V respectively.
A separate open-drain supervisor checks +5 V and holds off at startup.
The relay command sinks current only while qualified, and the clamp
driver pulls the J111 gates negative during the same interval.
[LM339](https://www.ti.com/lit/ds/symlink/lm339.pdf) ·
[MCP120](https://www.microchip.com/en-us/product/MCP120)

SEL.CV uses a separate 3.0 V buffer, low-leakage input clamps and output
isolation. D26 comes from a separate comparator on the switch contact
and isolated Seed-rail driver. Keep JP2900 (CV GUARD ARM), all seven
Seed ADC shunts and the D26 shunt open before first power. Use a
surrogate ADC load to measure fault, turn-off and rail sequencing before
enabling any Seed connections. Qualify ±15 V inputs, mixed power, plug
transitions, settling and patched 0 V separately in
[#106](https://github.com/tahoma/t3k-diy-euro/issues/106) and
[#109](https://github.com/tahoma/t3k-diy-euro/issues/109).

## Passive assembly choices on the bench

Every fixed resistor and capacitor on Dev v1 has through-hole and
hand-solderable SMT options on the front face, including DNP positions. Dev v2 offers
both options broadly. The assembler chooses one package per reference.
Confirm that both options can be soldered and reworked. The reusable
[bench alternate footprint library](../../hardware/eurorack/dev-v1-io/T3K_Dev_Tuning.pretty)
includes hand-solder lands with independent mask openings. The reference
designators below identify the bypass tuning sites on Dev v1 and Dev v2.
[Assembly policy](decisions/0010-dual-land-passives-and-four-layer-routing.md)
[Axial resistor footprint preview](figures/dev-v1-axial-or-1206.png) ·
[Native Dev v1 capacitor footprint review](figures/dev-v1-capacitor-lands.svg)

| Tuning function                  | Left   | Right    |
| -------------------------------- | ------ | -------- |
| Bypass comparator reference      | R26    | R56      |
| Bypass comparator hysteresis     | R27    | R57      |
| Bypass toggle and gate filtering | C7, C8 | C50, C51 |

Use the assigned alternate lands to tune gain, offset and filtering. Use
the specified protection values at fault-limiting sites. Check stray
capacitance and leakage on the guarded SEL.CV input on the built board.

At layout, route both lands for each pad number with continuous copper. The pad
numbers identify the shared net. Leave KiCad's duplicate-pad jumper setting off
so DRC checks those connections. Leave room for both tweezer tips and capture 1 ms high and low intervals
again after bypass tuning. Use the through-hole audio gain and stability parts from
the processor reference for the Dev v1 bench circuits.
[KiCad pad connectivity](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html#jumper-pads)

## Signal groups and isolation

Bring the conditioned signal from each section to a labeled removable header
or shunt bank. Default-open links isolate a section during first power-up.
Give each listed signal its own link within the bank so it can be measured,
removed or exercised independently. Keep the associated return connected
while probing a signal. The contact numbers below identify the product and Dev v2 signals at the
proposed J1/J2 split. Dev v1 carries these domain boundaries through its local
shunts. On each circuit, the Seed ADC is downstream of the protected receiver.

| Panel control | Proposed J2 attenuated net    | Seed3 / scan index | Reserved presence route |
| ------------- | ----------------------------- | ------------------ | ----------------------- |
| GAIN / CV     | CONTROL_INPUT_GAIN_ATT, J2.9  | H22 / D15 / A0 / 0 | J1.18, D0 / H1          |
| THRSH / CV    | CONTROL_NOISE_GATE_ATT, J2.16 | H27 / D20 / A5 / 5 | J1.23, D13 / H14        |
| VOL / CV      | CONTROL_OUTPUT_ATT, J2.10     | H23 / D16 / A1 / 1 | J1.19, D7 / H8          |
| LOW / CV      | CONTROL_BASS_ATT, J2.12       | H24 / D17 / A2 / 2 | J1.20, D8 / H9          |
| MID / CV      | CONTROL_MID_ATT, J2.13        | H25 / D18 / A3 / 3 | J1.21, D9 / H10         |
| HIGH / CV     | CONTROL_TREBLE_ATT, J2.14     | H26 / D19 / A4 / 4 | J1.22, D10 / H11        |

Group the six parameter ADC links together while retaining individual
disconnects and bench-probe access on the conditioner side. CV overrides its
pot when patched. Preserve the accepted signed EQ mapping and the shared
control set for both channels. Dev v1 senses insertion independently of analog
normaling. The six parameter-presence contacts are reserved on the product
interface. See the
[electrical contract](decisions/0002-electrical-interface-contract.md).

The [mated Dev selector sheet](figures/dev-v1-sel-encoder-draft.png) keeps all three
contact links independent. Apply the processor reference bias and optional edge
filtering locally on Dev v1. Verify the ACZ11 footprint from the drawing and measure
direction, detent tracking, switch bounce and startup behavior on the bench.

| Group            | Existing assignment                                      | Bench use and disconnected behavior                                                              |
| ---------------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| SEL encoder      | J1.9 A D3/H4, J1.10 B D4/H5, J1.11 push D5/H6, with DGND | JP31–JP33 isolate the contacts. Open for the stock rotary fixture. Qualify idle bias and events. |
| SEL.CV analog    | J2.17 feeds the guard ahead of A6/D21/H28 (index 6).     | JP2707 splits buffer/guard. JP1101 isolates A6. Qualify voltage, loading and settling first.     |
| SEL.CV presence  | J1.12, D26/H33, with DGND                                | JP1102 isolates D26. Prove patched 0 V differs from unplugged. Leave open for stock.             |
| BYP.L command    | J1.14, receiver → D23/H30, with DGND                     | Separate command group. Use JP6 open for default dry on the #18 draft.                           |
| BYP.R command    | I/O receiver → J1.15 → D24/H31, with DGND                | JP11 open for default dry. Leave open with stock firmware.                                       |
| BYP.L/R presence | Reserved J1.24 D29/H36 and J1.25 D30/H37, with DGND      | Dev v1 provides separate insertion flags. Each channel resolves its gate or toggle locally.      |
| FX.L / FX.R      | J1.16 D28/H35 and J1.17 D27/H34, with DGND               | Keep separate driver paths and probe access. Qualify loading and power-off isolation.            |
| PRESET display   | J1.6 SCL D11/H12 and J1.7 SDA D12/H13, with DGND         | Isolate both lines together for staged testing. Qualify one pull-up set and its power states.    |
| PROG USB-C       | Direct Seed3 USB-C path, with no J1/J2 USB assignment    | Use the Seed3 port for device communications. Qualify cable and dual-source behavior in #21.     |

[Optional TRS MIDI and Select Bus receivers](dev-v1-midi-select-bus.md) use an
isolated Seed-side RX connection and remain outside the shared pot/CV groups.

Condition the BYP gate before delivering its effective command. An unpatched
jack follows the maintained toggle. A patched HIGH requests dry and a
patched LOW, including a floating patched cable, requests processing. Apply
toggle debounce before source selection to preserve short external gates.
Qualify each channel independently. The optional Dev v1 analog selector
has its own command and source links and the Seed3 path supplies product acceptance
evidence.

Use AGND for rack audio, conditioned ADC signals and the ID divider return.
Use DGND for encoder, bypass logic, presence, FX and display. Keep the
reviewed ground bond and a controlled bench return path. The reserved D1/D2/D6/D25
expansion signals and D14 UART provision remain independent of these sections.
Give the ID divider its own sense net and quiet AGND return.

## Dev v1 plug-insertion sensing

Dev v1 uses the threaded Same Sky `SJ3-35053D`. Its body is 9 × 10.6 mm,
sits 17.5 mm above the PCB and has separate tip and ring normals. The tip
normal (pins 2–4) carries the pot or toggle. The detector senses the ring
normal (pins 3–5) independently of the tip voltage. Since the ring can carry
plug voltage during mating, the detector uses a current-limited bias and
input protection. The jack is rated 12 VDC. Sustained ±15 V remains a separate
qualification.
[Manufacturer drawing](https://www.sameskydevices.com/product/resource/sj3-3505x.pdf#page=2)

The screen below holds each socket axis at its current location on PCB
`84e7c4e` and adds 0.45 mm to each edge of the drawn body. At 0°, the
10.6 mm side runs along board X with the longer extent west. At 90°, that
extent points south. Clearances are projections to modeled neighboring
courtyards or hardware on the pre-change layout. The minimum between the
eight jack bodies is 25.30 mm with all eight in the listed orientations.
The new footprint uses five plated slots per jack with each socket center
held fixed.

| Input    | Ref   | Best rotation | Clearance | Nearest obstacle |
| -------- | ----- | ------------- | --------- | ---------------- |
| GAIN.CV  | J900  | 90°           | 0.68 mm   | TP2711           |
| THRSH.CV | J930  | 90°           | 1.52 mm   | TP255            |
| VOL.CV   | J960  | 0°            | 6.69 mm   | RV960            |
| LOW.CV   | J972  | 90°           | 1.28 mm   | R2734            |
| MID.CV   | J1002 | 90°           | 1.52 mm   | TP252            |
| HIGH.CV  | J1032 | 90°           | 1.08 mm   | TP2725           |
| BYP.L    | J21   | 90°           | 1.02 mm   | Q701/C8          |
| BYP.R    | J27   | 90°           | 1.02 mm   | C51/Q702         |

![Top-entry jack fit at the existing VOL.CV and BYP.L centers](figures/dev-v1-top-entry-jack-fit.png)

[Editable fit drawing](figures/dev-v1-top-entry-jack-fit.svg)

The closed ring normal biases an NPN detector on when the jack is empty.
Insertion opens that contact, releases the collector and reports an active-HIGH
3.3 V flag. A series diode isolates the bias feed, a second diode clamps base
reverse voltage and a BAT46 isolates the collector output. JP3000 connects
the Seed digital 3.3 V rail to detector rail `PRES_3V3`. D3000 clamps negative
excursion on `PRES_3V3`. Leave the individual JP3001–JP3008 output shunts
open until the corresponding detector has been qualified. Their order matches
J9.1–J9.8. Bypass command timing follows the separate tip path. Stock and
product v1 firmware leave the eight flags unused.
[Bring-up and pin assignments](dev-v1-bringup.md#plug-insertion-checks)

SEL.CV retains its Qingpu jack and independent protected receiver on
D26 through JP1102. The SEL encoder supplies the manual setting, so that
jack can dedicate its tip-normal contact to insertion detection.
[SEL.CV circuit and leakage checks](protected-cv-prototypes.md#bench-verification)

### Optional plug-insertion fit study

The through-hole Same Sky `SJ3-35063BG` has a normally closed tip normal on
pins 3–4 and a mechanically operated, electrically isolated normally open
switch on pins 5–6. The switch closes on insertion. Use sleeve pin 1 and leave
ring pin 2 unused for the TS bench circuit. [Manufacturer drawing](https://www.sameskydevices.com/product/resource/sj3-3506x.pdf#page=2) ·
[Quantity-one listing](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SJ3-35063BG/24627961) ·
[J9 bench breakout](dev-v1-bringup.md#seed3-bench-breakouts)

| Dev v1 input | Placement on PCB 84e7c4e                                                    | Projected minimum clearance                         |
| ------------ | --------------------------------------------------------------------------- | --------------------------------------------------- |
| GAIN.CV J900 | West-facing mouth at (26.50, 163.50) mm                                     | 2.84 mm to H3 courtyard, 2.29 mm to an Ø8 mm washer |
| BYP.L J21    | West-facing mouth at (26.50, 86.225) mm after moving Q1 and C9 7.50 mm east | 1.13 mm to the shifted Q1/C9 courtyards             |

![Dev v1 west-edge fit for the GAIN.CV and BYP.L plug-detect jacks](figures/dev-v1-plug-detect-fit.png)

[Editable fit drawing](figures/dev-v1-plug-detect-fit.svg)

The body has a 14 × 9 mm plan including the nose. The mouth is 3.5 mm outside
the west board edge so the 3 mm projecting nose clears the PCB. Its plug axis
is about 2.25 mm above the body seating plane. Check the actual TS plug jacket,
standoff and cable access at that height. The fit study used two west-facing
positions with a six-slot footprint and local routing.
The jack's published 12 VDC rating supports the normal bench signal range.
The sustained ±15 V fault requirement needs separate qualification.

The top-entry Kycon `STX-353K7A-6N-KTTR` has one switch. Its drawing shows
pin 5 touching the inserted plug tip, so treat detection isolation as
unverified even with an external signal selector.
The Amphenol `ACJS-MV35-5` provides tip and ring normals in a larger
15.8 × 15.8 mm vertical body. Its fit has not been checked.
[Kycon drawing](https://www.mouser.com/datasheet/2/222/Kycon_03072018_STX-353K7A-6N-KTTR-1310118.pdf) ·
[Amphenol drawing](https://www.amphenol-sine.com/pdf/datasheet/ACJS-MV35-5.pdf)

## Power-off and isolated checks

1. Turn off and disconnect USB and all bench or rack sources before moving a
   shunt, fitting an adapter or changing a harness. Verify the appropriate
   AGND/DGND return and link orientation before reconnecting power. Use the
   existing [power procedure](dev-v1-board-interface.md#dev-v1-bench-power-draft-14).
2. With the section still isolated, verify its local rails and safe
   disconnected behavior. Check rack-level and codec-level audio at their respective
   local nodes. The Seed3 receives codec-level audio, bounded ADC levels and qualified logic.
   Use a reviewed safe reference when a test needs a known disconnected ADC level. A disconnected section
   must not report a preset source, gate edge or supported profile.
3. Measure with all power off, Seed USB-only, analog bench supply only and both sources on.
   Check rail rise and injected current in the unpowered domain, including
   while a patch is present, during plug insertion and while either supply
   is removed. Keep an isolated line from falsely reporting presence,
   encoder motion or an active gate. A shunt or connector position does
   not establish exposure tolerance.
4. Connect one qualified group at a time and record the shunt and profile
   configuration. For the unchanged pedal build, follow the
   [first audio bench pass](left-audio-path.md#first-bench-pass). Keep the
   SEL phase links open for the pedal's D1–D4 rotary contacts. The pedal
   drives D24–D27 as LEDs, so isolate any I/O drivers and expansion loads
   on those contacts before boot. Treat unimplemented or unqualified Dev
   sections as unavailable in diagnostic firmware.
