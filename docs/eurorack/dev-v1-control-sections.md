# Dev v1 controls and section isolation

Use the Stereo inventory as the bench superset. Single-board Dev v1 has room to expose both
audio channels and bypass pairs, the six shared parameter controls, and the
shared preset controls so each section can be tested on its own. The front-end
identity selects a diagnostic or firmware profile. It does not supply missing
I/O circuitry or establish support for a product profile. Use the J1/J2 and reference
designator columns below to cross-check the earlier mated schematic and eventual Dev v2.
Dev v1 implements the same signal domains as local nets and uses its own reference designators.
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
The Qingpu switched jack selects the buffered wiper with the jack empty and
the external CV when patched. A 2.20 kΩ series resistor limits current during
contact overlap. Use AGND for the references, pots and jack sleeves.
[Parameter bank overview](figures/dev-v1-parameter-controls-draft.png) ·
[Unipolar and bipolar pair](figures/dev-v1-parameter-pair-draft.png)

JP2600 and JP2601 select the two pot references together. Use 1–2 for the
onboard ±5.11 V reference trial or 2–3 for an isolated J950 bench supply.
The three unipolar pots use AGND at their low end. The EQ pots use the
negative reference at their low end. The buffers run from protected analog rails.
[Pot references](figures/dev-v1-pot-references-draft.png)

Each channel exposes a raw send and a separate bounded return through keyed
headers. Start with each ADC link open. A 47 kΩ pull-down on the
Seed side defines the disconnected ADC input. The raw send can carry the full
jack voltage. Close an ADC link only after verifying the protected return in the
powered, power-off and partial-power cases. Use the [#15 ordinary-cell fixture and
test limits](protected-cv-prototypes.md#bench-verification) for those checks.

| Parameter | Raw send and probe | Conditioned return and probe | ADC link |
| --------- | ------------------ | ---------------------------- | -------- |
| GAIN      | J901 / TP900       | J902 / TP901                 | JP900    |
| THRSH     | J931 / TP930       | J932 / TP931                 | JP930    |
| VOL       | J961 / TP960       | J962 / TP961                 | JP960    |
| LOW       | J973 / TP972       | J974 / TP973                 | JP972    |
| MID       | J1003 / TP1002     | J1004 / TP1003               | JP1002   |
| HIGH      | J1033 / TP1032     | J1034 / TP1033               | JP1032   |

Pin 1 carries the signal and pin 2 is AGND at both headers. Pin 3 is
unconnected on the return. The four-pin J950 uses pin 1 for +5.11 V, pin 2 for
AGND and pin 3 for −5.11 V. Pin 4 is unconnected.

## Onboard conditioning trial

Use both route selectors at 1–2 for the local conditioner or both at 2–3 for
the bench send/return. Move them only with all sources off and start with the
final ADC link open. The local conditioner retains the #15 attenuation, offset,
and clipping topology with a shared rail-valid circuit. Each pair uses a
Seed-powered isolation switch. One unipolar and one bipolar channel can be
fitted and qualified first.

| Parameter | Raw route | Bounded route | Final ADC link |
| --------- | --------- | ------------- | -------------- |
| GAIN      | JP2700    | JP2701        | JP900          |
| THRSH     | JP2730    | JP2731        | JP930          |
| VOL       | JP2760    | JP2761        | JP960          |
| LOW       | JP2702    | JP2703        | JP972          |
| MID       | JP2732    | JP2733        | JP1002         |
| HIGH      | JP2762    | JP2763        | JP1032         |

The #15 nominal model gives about 0.192–2.563 V for a unipolar input
from a 1 kΩ source, and 0.217/1.416/2.616 V at −5/0/+5 V for a bipolar one.
Use #109 to measure those transfer points, loading and settling, along with
±15 V faults, rail loss, selector overlap and the ADC clamp margin. The model
does not exercise actual power-off or partial-power behavior. The separate
SEL.CV circuit keeps its own high-impedance buffer and D26 detector.
[Unipolar conditioning](figures/dev-v1-cv-unipolar-draft.png) ·
[Bipolar conditioning](figures/dev-v1-cv-bipolar-draft.png) ·
[Routing and Seed isolation](figures/dev-v1-cv-routing-draft.png) ·
[Rail-valid circuit](figures/dev-v1-cv-rails-draft.png)

Each unipolar/bipolar pair shares one ADG5412F package, with independent
signal pins and common supplies and rail qualification. The two spare
channels are disabled. A package fault flag can report either fitted
channel. Qualification should fault each input in turn and verify that the
other channel retains a valid output and recovers within its timing budget.
The three packages are a provisional fine-pitch bench implementation.
Check solderable alternatives and cost before layout freeze.

For stock firmware, arrange defined, usable levels for all six ADCs during
the [first audio bench pass](dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware).

## Passive tuning on the bench

Use dual through-hole and 1206 hand-solder footprints on Dev v1 where the bench
tests may call for repeated value swaps. Use the through-hole part for the first
build or fit the 1206 part for easier swaps with soldering tweezers. Fit just one
part per reference designator. The nominal values in the schematic apply to either
package. The reusable [bench tuning footprint library](../../hardware/eurorack/dev-v1-io/T3K_Dev_Tuning.pretty)
uses top-side SMT lands with no stencil openings. Reference designators below are from the mated
draft.
[Axial resistor footprint preview](figures/dev-v1-axial-or-1206.png) ·
[Radial capacitor footprint preview](figures/dev-v1-radial-or-1206.png)

| Tuning function                  | Left   | Right    |
| -------------------------------- | ------ | -------- |
| Bypass comparator reference      | R26    | R56      |
| Bypass comparator hysteresis     | R27    | R57      |
| Bypass toggle and gate filtering | C7, C8 | C50, C51 |

When #16 brings the CV conditioners onto Dev v1, select tuning positions for
gain, offset or filtering as needed. Keep fault-limiting parts fixed and review
stray capacitance and leakage on the high-impedance SEL.CV node before adding lands.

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
while probing a signal. The contact numbers below identify equivalent signals in
the product and Dev v2 J1/J2 contract. Dev v1 runs these signals locally through
its shunts.

| Panel control | Conditioned ADC net and group contact | Seed3 / scan index | Reserved presence route |
| ------------- | ------------------------------------- | ------------------ | ----------------------- |
| GAIN / CV     | CONTROL_INPUT_GAIN_ADC, J2.9          | H22 / D15 / A0 / 0 | J1.18, D0 / H1          |
| THRSH / CV    | CONTROL_NOISE_GATE_ADC, J2.16         | H27 / D20 / A5 / 5 | J1.23, D13 / H14        |
| VOL / CV      | CONTROL_OUTPUT_ADC, J2.10             | H23 / D16 / A1 / 1 | J1.19, D7 / H8          |
| LOW / CV      | CONTROL_BASS_ADC, J2.12               | H24 / D17 / A2 / 2 | J1.20, D8 / H9          |
| MID / CV      | CONTROL_MID_ADC, J2.13                | H25 / D18 / A3 / 3 | J1.21, D9 / H10         |
| HIGH / CV     | CONTROL_TREBLE_ADC, J2.14             | H26 / D19 / A4 / 4 | J1.22, D10 / H11        |

Group the six parameter ADC links together while retaining individual
disconnects and bench-probe access on the conditioner side. CV overrides its
pot when patched. Preserve the accepted signed EQ mapping and the shared
control set for both channels. The six parameter-presence contacts are
reserved independently of analog normaling. See the
[electrical contract](decisions/0002-electrical-interface-contract.md).

The [mated Dev selector sheet](figures/dev-v1-sel-encoder-draft.png) keeps all three
contact links independent. Apply the processor reference bias and optional edge
filtering locally on Dev v1. Verify the ACZ11 footprint from the drawing and measure
direction, detent tracking, switch bounce and startup behavior on the bench.

| Group            | Existing assignment                                      | Bench use and disconnected behavior                                                              |
| ---------------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| SEL encoder      | J1.9 A D3/H4, J1.10 B D4/H5, J1.11 push D5/H6, with DGND | JP31–JP33 isolate the contacts. Open for the stock rotary fixture. Qualify idle bias and events. |
| SEL.CV analog    | J2.17, A6/D21/H28, index 6, with AGND on J2.18           | Independent link and conditioner-side probe. Qualify voltage, loading and settling first.        |
| SEL.CV presence  | J1.12, D26/H33, with DGND                                | Independent link. Prove patched 0 V differs from unplugged. Leave open with stock firmware.      |
| BYP.L command    | J1.14, receiver → D23/H30, with DGND                     | Separate command group. Use JP6 open for default dry on the #18 draft.                           |
| BYP.R command    | I/O receiver → J1.15 → D24/H31, with DGND                | JP11 open for default dry. Leave open with stock firmware.                                       |
| BYP.L/R presence | Reserved J1.24 D29/H36 and J1.25 D30/H37, with DGND      | Preserve the routes for later sensing. Each channel already resolves its gate or toggle locally. |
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
