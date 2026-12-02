# Eurorack architecture planning

This document records the inherited architecture and the boundaries the issue plan must establish.
It does not claim the proposed module is implemented or choose an unmeasured stereo processing
profile. [Requirements](requirements.md) own product intent; [interfaces](interfaces.md) own approved
physical/logical contracts; [decisions](decisions/README.md) record accepted technical choices.

## Current pedal and intended module

| Concern          | Current implementation                                                                                                                                | Required or proposed module work                                                                                                                                                                                                                                                                                                                                        |
| ---              | ---                                                                                                                                                   | ---                                                                                                                                                                                                                                                                                                                                                                     |
| Audio routing    | `AudioCallback` reads the left input and writes the processed/bypass result to both outputs. One gate/EQ chain and one convolver are shared globally. | True left/right paths with separate NAM/EQ/convolver histories and a deliberate linked noise-gate envelope across currently processing channels. LEFT/MONO feeds both inputs only when RIGHT is unpatched. See [ADR 0001](decisions/0001-stereo-ux-contract.md).                                                                                                        |
| NAM resources    | Two A2-Lite instances support two serial blocks in one mono chain.                                                                                    | A stereo profile needs measured instance/state/weight and memory-placement budgets; two complete dual-NAM chains would need four instances.                                                                                                                                                                                                                             |
| Controls         | Six ADC channels, A0–A5, feed gain/volume/EQ/gate mappings. Four digital inputs read the rotary selector.                                             | Six parameter pot/CV replacement pairs, plus PRESET push encoder and overriding PRESET CV. Retained musical laws and 10/20 ms parameter response targets are accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md); [ADR 0008](decisions/0008-61-preset-push-encoder.md) adopts the selector. Protected/calibrated implementation remains downstream. |
| Bypass           | One footswitch toggles one `effect_active` state. Bypass still applies output volume and duplicates left input.                                       | Two toggle/LED/gate paths. Patched high requests bypass; patched low requests processing; unplugging restores the current toggle. Dry bypass skips all parameter gain, including OUTPUT. Each LED is lit for processing and off for dry/fallback.                                                                                                                       |
| Preset bank      | Format v2 has a variable entry count, while the app builds four slots and the physical selector chooses four.                                         | 61 stable logical positions, capability/version negotiation, consumer bounds validation, and expanded module app/CLI/sync behavior while retaining the four-slot pedal. Payload byte limits and qualified processing profiles remain separate.                                                                                                                          |
| Preset transport | QSPI bank at `0x90600000`; the current bootloader-writable region gives `0x1c0000` bytes (1.75 MiB). Serial directory output caps entries at 16.      | Catalog/storage policy must fit the qualified flash layout or explicitly migrate it; remove unrelated UI/protocol caps deliberately.                                                                                                                                                                                                                                    |
| Preset loading   | `SwitchToPreset` clears `model_loaded`, delays 3 ms, loads/prewarms, and reenables processing.                                                        | Retain the last committed/recoverable preset while preparing; permit bounded dry-through where exclusive work requires it. Latest stable request wins; stale candidates cannot publish. Failures retain/resume the last valid preset; if none is active, use dry fallback. Publication/lifetime and measured transition bounds remain downstream.                       |
| Indication       | Four preset LEDs plus one status LED.                                                                                                                 | Distinguish requested/preparing/active/failed states without reporting early activation. Display technology, exact presentation, and GPIO/power budget remain open.                                                                                                                                                                                                     |
| Connectivity     | On-Seed USB-C is used for presets/firmware; the running app can request Daisy DFU over serial. No carrier SD interface exists.                        | Front USB for routine updates; forced BOOT/RESET recovery may require module removal under [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). Front recovery controls are optional; SD is deferred beyond v1 under [ADR 0006](decisions/0006-defer-sd-expansion.md).                                                                                 |
| Power/mechanics  | Pedal supply, enclosure, board, jacks, pots, and off-board wiring.                                                                                    | Rack +/-12 V without rack +5 V, local digital power, and a jointly designed panel/carrier. ADR 0002 sets 10 Vpp nominal/20 Vpp clean audio, loading, dry quality and +/-15 V input protection targets.                                                                                                                                                                  |

Current source entry points are [`t3k_pedal.cpp`](../../t3k_pedal.cpp),
[`t3k_pedal.h`](../../t3k_pedal.h), [`eq3band.h`](../../eq3band.h),
[`bank.ts`](../../app/src/lib/bank.ts), and [`pack_models.py`](../../pack_models.py).
The current bank region is an inherited layout constraint, not permission to allocate all physical
QSPI flash or overwrite bootloader/application data.

Preset-bank upload and application-firmware update use the same Daisy DFU bootloader but distinct
flash regions. They reset/re-enumerate the device and interrupt audio. Installing or recovering the
Daisy bootloader uses STM32 ROM DFU instead. [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md)
records the code evidence and permits module removal for that exceptional service operation;
live CV preset selection remains the separate transaction path below.

## Panel labels and signal identity

The Eurorack legends follow the pedal's control order with **GAIN, THRSH, VOL** and **LOW, MID, HIGH**.
THRSH controls the noise-gate threshold. LOW and HIGH map to the internal BASS and TREBLE
parameters. Both variants place the `PRESET` display on the left and a vertical USB-C
inlet labeled `PROG` near the right edge. Mono centers the `SEL` encoder below them. Stereo
centers the `SEL.CV` jack and `SEL` encoder as a pair.

| Active sketch | Control arrangement                                                                                                                  |
| ---           | ---                                                                                                                                  |
| 6 HP Mono     | Centered `SEL` above GAIN/THRSH/VOL down the left and LOW/MID/HIGH down the right. `IN`, `SEL.CV`, and `OUT` across the bottom.      |
| 8 HP Stereo   | Centered `SEL.CV` and `SEL` above GAIN/THRSH/VOL, then LOW/MID/HIGH. `IN.L`, `IN.R`, `OUT.L`, and `OUT.R` across the bottom.         |

Below the pots, both variants put bypass and FX first, followed by parameter CV, EQ CV, and audio.
Mono labels the switch-and-gate pair BYP and puts FX to its right. Stereo labels the pairs BYP.L
and BYP.R, with each FX indicator centered above its pair. Octagons mark bypass gate jacks.
#20 verifies the components, access, cable routing, and processing-board fit.

This physical order does not reorder the ADC scan, GPIO allocation or firmware enums. Retain the
original ADC indices 0–5 for INPUT, OUTPUT, BASS, MID, TREBLE and GATE respectively, preserving pedal
pin overlap. `SEL.CV` carries the PRESET CV signal at index 6 and front-end ID remains
at index 7. The board adapter associates each
panel control with its existing signal identity. See [requirements](requirements.md) and
[the control mapping](interfaces.md#pin-namespaces-and-current-controls); #20 validates physical fit.

## Shared processing and I/O boards

The shared Seed3 processor mates directly to Mono v1 and Stereo v1 I/O boards. The
[Dev v2 fixture draft](dev-v2-mated-fixture.md) uses the same processor and direct-mate
interface with additional probe and isolation access.
The processor carries rack power and local regulation, the left audio gain/protection/driver stage,
the left bypass receiver, both Seed-side bypass pull-ups and the encoder's 3.3 V bias
and filtering. The Dev v2 and Stereo I/O boards carry the right audio stage and bypass receiver.
The product processor hardwires the protected rack-derived supply to Seed3 VIN and the Seed3
left codec output to its driver stage. Standalone Dev v1 carries the bench source selector, VIN
isolation and left codec output bridge so those experiments do not add parts to the product.
Mated I/O boards carry the jacks, normaling, gate qualification, controls and their
variant ID. J1 carries panel power, the left PROCESS command and the right open-drain
bypass signal. J2 carries left rack-level audio, right codec-level audio, the six attenuated CV links
and buffered SEL.CV into their Processing receivers, and panel ID. Seed3
pin assignments are unchanged.
The [v1 inter-board draft](dev-v1-board-interface.md) defines board ownership, common
mating geometry and optional bench breakout use. A separate passive coupon checks mating,
orientation, continuity and access before committing to the mated Dev v2 fixture.
The [control placement screen](dev-v1-board-interface.md#common-control-circuitry-on-the-processor)
records the #16 trial for common CV conditioning and the area recovered by moving
right-channel circuitry to the mated Stereo I/O board.
Develop Dev v2, Processor, Mono and Stereo in parallel with Dev v1. Follow the
[fabrication waves](fabrication-waves.md) for physical builds and feedback between them.
Develop one Processing v1, one Mono v1 I/O board and one Stereo v1 I/O
board under [ADR 0011](decisions/0011-single-product-v1-layouts.md).
The shared Processing layout trial uses SMT on both faces. Each product
I/O trial uses one SMT face. Use 0603 or larger passives and keep
mechanically loaded connectors and controls through-hole. Dev v2 and the
product drafts carry corresponding 1.27 mm-pitch SOIC audio and bypass
packages for evaluation. Review the actual fit, routing, costs and kit
assembly before package freeze.
[Two-board placement and service clearances](two-board-cv-feasibility.md)

## Single-board Dev v1

Dev v1 puts the Seed3, bench power, two-digit display and full Mono/Stereo I/O
inventory on one PCB. Use default-open jumper disconnects and probe posts
for each stage of bring-up. The optional 3.3 V I²C accessory port can connect
to Qwiic through a stock PH-to-SH cable.

Keep a through-hole stuffing option for all Dev v1 circuitry, including
optional sections. Its ICs use through-hole packages.
On both Dev v1 and Dev v2, give the assembler a choice of through-hole
or hand-solderable SMT at accessible resistor and capacitor sites,
including fixed values. Keep product resistor alternates where the layout
can support them. Use single-land SMT at constrained sites and one footprint
per product capacitor. Fit one package per reference.
Preserve the product circuit functions, voltage domains and
Seed3 pin map with local nets between sheets. A passive, selectable divider
provides all 16 ID codes.
The staged bench plan starts with isolated power, stock left-channel audio and the Seed3 USB port,
then adds the four-slot encoder test in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
Build right audio and bypass, parameter and preset CV, and the optional serial-input tests as
individually isolatable sections. Dev v1 results cover the individual circuits and the bench
assembly. The coupon and Dev v2 cover the product mating interface. Start from the
[KiCad project index](../../hardware/eurorack/README.md) and the
[bench inventory](dev-v1-control-sections.md).

## Common firmware and front-end profile

The user accepted a single firmware image with a startup-latched analog resistor-divider ID for
mono, stereo and potential future front-end revisions. Assign `FRONTEND_ID_ADC` to A7/D22/PA5/header
29 at ADC-array index 7; assign required `CV_PRESET_PRESENT` to D26/PD11/header33 under ADR 0008.
Keep the six parameter indices 0–5 and PRESET CV A6/D21 at index 6 unchanged. Eight channels remain
in the ADC scan; the encoder frees no ADC. Profile identity is latched before audio startup rather than changed live. Front-board exchange is power-off only.

The core/reference-side resistor and front-end coding resistor produce ratiometric voltage bands.
The [permanent 16-code map](frontend-identification.md) defines fixed guarded windows: `0x0` is
Dev v1, `0x1` is Mono v1, `0x2` is Stereo v1 and `0x5` is fixed Dev v2.
The retired product study bands `0x3` and `0x4` and unassigned bands `0x6`–`0xF` are unsupported.
The two Dev identities have unspecified operational capabilities. Mono and Stereo require
qualified PRESET presence sensing. #56 owns future qualification of the other eight
reserved source-presence inputs.
Reject rail-zone, ambiguous or unsupported readings. #14/#20/#34 choose rail, parts and connector/return
details; #24 qualifies acquisition and implements startup identification, thresholds and invalid-ID behavior.
The code can identify channel count and revision/capabilities, but future sensing is usable only
when that exact profile and its detector implementation have been qualified.

The mono profile processes the left path with the shared six parameter controls and preset selector;
stereo retains independent left/right state and the accepted linked-gate behavior. Do not allocate a second active DSP chain
merely to keep the firmware binary common. Supported profiles still require measured resource and
timing budgets. This decision does not freeze the proposed two-board construction, panel widths,
release order or unused-channel analog termination. See
[interfaces](interfaces.md#analog-front-end-identification) and
[ADR 0005](decisions/0005-seed3-resource-allocation.md).

## Future MIDI expansion boundary

[ADR 0004](decisions/0004-midi-expansion-reservation.md) reserves an RX-only internal UART connection
for a later add-on, not v1 MIDI operation. #55 provides the connector/conditioning/routing/keepouts
before schematic integration, using the pin/power/space contract in [interfaces](interfaces.md).
The future receiver owns external TRS/current-loop isolation and protection. No MIDI parser,
control-source latch, extra front jack, TX or new USB class is enabled by this decision.

[#56](https://github.com/tahoma/t3k-diy-euro/issues/56) defines the optional later control contract
after v1 acceptance. Before implementation it must resolve ownership, manual return/indication,
catalog addressing, bounded event/overflow handling and receiver requirements. Existing CV/gate,
dry, startup and latest-request rules remain authoritative. An eventual MIDI transport feeds that
same control/preset boundary outside the callback; it cannot bypass it. See the
[MIDI comparison](midi-evaluation.md) for pinned-library evidence and untested USB alternatives.

For a possible Rev 2 front end, reserve eight source-presence inputs (six parameter CV and two
bypass gates) on their Seed pads and on the inter-board connector/processor routing, alongside the
A7/D22 analog front-end ID. These flags would let a future MIDI resolver distinguish patched 0 V from an
unpatched pot/toggle source. V1 parameter normaling and gate priority work without these eight
reserved flags, and v1 firmware ignores them. PRESET presence on D26 is required separately for
encoder/CV ownership, including patched 0 V, under ADR 0008. See the
[reserved signal contract](interfaces.md#reserved-source-presence-interface-for-future-midi).

The eight future sense lines are proposed active-HIGH 3.3 V digital inputs with core-side inactive
LOW bias; their sensing circuits remain deferred. #20/#34 include their contacts, routes, safe defaults
and space in the first processing-board design. #56 must define both zero-safe detection and a
capability/enable mechanism through the qualified front-end profile table; a biased LOW cannot
establish that no CV is patched. Required PRESET presence needs its own real detector and hardware
qualification before firmware can arbitrate encoder/CV ownership. The current budget is 18 required,
9 reserved and 4 spare GPIO: D1/D2/D6/D25, including ADC-capable A10/D25. MIDI and the other eight
detectors remain future work.

## V1 storage boundary

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1 and releases D1–D6/D25 plus all
SD inter-board contacts/routes. V1 has no SD socket/pads, panel cutout/card keepouts, media supply
allocation, driver or filesystem/backend. Front USB/QSPI remains the loading path. The released
pads were released without a replacement assignment by that decision. ADR 0007 reserved the encoder
option and exposed four generic internal spare connections; ADR 0008 now requires D3/D4/D5 for
encoder A/B/PUSH while retaining those four spares.
Later SD hardware/backend work follows #40 through #22/#33; SD-over-SPI needs a backend and native
SDMMC would need pin reallocation alongside the required encoder.
Archive capacity and convenient offline bank exchange do not remove selector or activation limits.

## Accepted preset encoder and internal expansion access

[ADR 0008](decisions/0008-61-preset-push-encoder.md) adopts required encoder A/B/PUSH on D3/D4/D5 and
required PRESET CV presence on D26. [ADR 0007](decisions/0007-encoder-option-and-spi-pin-preference.md)
preserves SPI3-capable spares D2=SCLK, D1=MISO, D6=MOSI and D25=software CS.
The user favors general SPI flexibility over native SDMMC; the latter needs D4/D5/D6 and conflicts
with this encoder placement. SD in SPI mode remains a later possibility, not an implemented backend.

Expose the four spare pads as EXP_GPIO_D1/D2/D6/D25 through dedicated internal processing/front-PCB
contacts and routes, with nearby DGND returns. #20/#34 assign actual contact numbers and validate
connector/routing fit. These are internal 3.3 V logic connections; no external panel port, SPI
peripheral/driver/device or add-on power is selected. Local test pads or a small DNP header with four
signals/two grounds/no power are optional if they fit; later signal integrity and unpowered behavior
still need review. Extra CS, IRQ, reset or power-enable needs may consume additional resources.

[ADR 0009](decisions/0009-processor-id-on-spi-select.md) provides a
Processor-local bias and coding resistor on D25/A10 from the first
layout. The baseline is Processor ID `0x0` with the coding resistor
unstuffed and the bias fitted. A later boot-only ADC acquisition can
latch Processor identity before the pin takes its runtime CS role.
Keep the A0–A7 continuous scan and separate A7 front-end identity.

Six parameter pot/CV pairs remain; PRESET uses the encoder plus A6/D21/index6 CV and required D26
presence. Patched CV, including 0 V, owns preset selection. A real detector and measured qualification
are still required. The selector supports 61 stable logical indices 0–60, displayed as 1–61, with
CV centers `V_i = i / 12 V`: 0 V is preset 1 and 5 V is preset 61. Missing slots do not rescale the
map and no CV bank layer is required. Unpatched, encoder turns browse without loading; a short push
requests the candidate. Unpatched startup restores the last successfully activated or explicitly
confirmed manual preset, using display 1 only when the saved identity is missing/invalid. A valid saved ID with an unavailable
payload is still requested with dry/error, not remapped to a neighboring preset. CV unplugging keeps
the committed active preset rather than restoring an older manual choice; invalidate pending requests
from the prior CV owner so they cannot publish afterward. While CV is patched, ignore encoder turns
and pushes, keep the display following CV selection, and do not queue gestures or update a hidden
manual candidate. On unplug, seed the candidate from the committed active preset and discard the
pre-CV manual candidate. With no active preset, stay dry and seed from the remembered manual selection
(or display 1 without a valid saved identity), requiring a fresh short push to load. Each clockwise
detent advances one slot; counterclockwise retreats one. Clamp at display 1/61 without wrapping or
acceleration. Pushing the already active candidate cancels another pending load and confirms/remembers
that preset without reloading. V1 uses one ordinary push action at most once per physical push, with
no added double/long/hold-repeat action. #20 verifies a real push-encoder part and its mechanical
fit; no REC gesture is adopted. PRESET CV's ADC remains assigned.

A persistent manual bookmark is new module work; the current pedal does not implement it. Update
its saved identity only from successful manual activation or explicit confirmation of the already
active preset, never CV selection, browsing, failure or superseded work. The persistence owner must
define storage location/backend, save timing, wear/power-failure behavior and bank-update policy. Safe write/erase while code executes from QSPI
is unresolved; selecting this UX does not select a flash region, extra storage IC or power budget.
[Backend decision #69](https://github.com/tahoma/t3k-diy-euro/issues/69) precedes schematic/PCB freeze
#34; [persistent-state implementation #70](https://github.com/tahoma/t3k-diy-euro/issues/70) blocks
selector implementation #28. Keep persistence effects outside the audio callback and preserve the
accepted dry/failure policy. [Long-press cancel #71](https://github.com/tahoma/t3k-diy-euro/issues/71)
and [acceleration #72](https://github.com/tahoma/t3k-diy-euro/issues/72) are post-v1 studies blocked by
#40; they do not gate v1 work.

## Feasibility before promising processing combinations

The upstream [performance table](../../README-pedal.md#performance) reports mono callback usage near
42% for A2-Lite, 54% for NAM plus 4,096-tap IR, and 83% for two serial A2-Lite models at
48 frames/48 kHz and 480 MHz. These were not remeasured on a physical device in the initial baseline.
Naively doubling those percentages is only a warning about feasibility, not a stereo measurement.

The 6 HP T3K Mono is the initial MVP. It follows the pedal's single-channel DSP
architecture while the 8 HP ST3K Stereo qualifies independent processing paths.
Start [#4](https://github.com/tahoma/t3k-diy-euro/issues/4) with one A2-Lite NAM
per channel and no IR. Then run the same cab IR on both channels with independent
convolution histories at trial lengths of 256, 512, 1,024, 2,048 and 4,096 taps. Record a supported-profile matrix with worst-case callback
cycles, remaining deadline margin, overruns, memory-region usage, audio/control
load and preset transitions.
Include the 16-step/s preset-sequencing R&D objective from ADR 0002: measure qualification,
request-to-active time, temporary dry intervals, processed dwell and skipped steps under cold/warm
and cache-hit/miss cases. Treat warm-state caching as an option to evaluate with explicit memory
and state identity, rather than an assumed implementation or a guaranteed full-catalog switch rate.
Keep 1 ms bypass capture/live command resolution responsive during that work; measure <=2 ms
audible onset when the requested route is available, with preset-induced dry occupancy separate.
Independent channel audio/model/filter/convolution state is mandatory even if channels use the same
preset and share immutable weights. The accepted linked noise-gate detector/envelope is an explicit
shared control; bypassed channels do not contribute and their dry audio remains ungated.
No silent mono sum, channel duplication, or omitted processing stage is an acceptable
substitute for a recorded scope decision. Older hardware can provide qualified R&D evidence under
[the compatibility guide](hardware-compatibility.md); final Seed3/carrier acceptance remains separate.

## Ownership boundaries to establish through issues

| Boundary                  | Owns                                                                                                                                                                            | Must not acquire implicitly                                                                   |
| ---                       | ---                                                                                                                                                                             | ---                                                                                           |
| Board/electrical adapter  | Seed/carrier initialization, ADC/GPIO/codec mapping, calibration constants, protected inputs, display/USB/SD effects.                                                           | Portable parameter math, preset-format policy, or shared DSP channel state.                   |
| Control model             | Shared normalized values/units, parameter transfer functions, filtering, preset quantization, bypass event/priority state.                                                      | Blocking I/O or storage/device ownership.                                                     |
| Audio engine              | Independent channel audio/model/filter/convolver state, explicit linked noise-gate control, routing, supported chain execution, deadline accounting and safe state consumption. | Filesystem access, allocation, display refresh, or unbounded work in the callback.            |
| Preset catalog and loader | Validated catalog/asset bounds, format/version checks, lookup, staging, preparation, request coalescing, and published-state lifetime.                                          | A delay-based assumption that no callback still references mutable state.                     |
| Transport/capabilities    | Device-supported counts/profiles/versions and checked USB/serial/optional-SD transfers and status.                                                                              | A browser-only fixed slot count or assumptions that incompatible firmware will accept a bank. |
| Authoring tools           | Model/IR conversion, metadata policy, bank construction, browser editing, and shared test fixtures.                                                                             | Consumer-specific corrections hiding producer metadata errors.                                |

These are proposed ownership seams, not an adopted folder hierarchy or a request to refactor the
entire codebase in one issue. Introduce only the seams needed by the assigned work, with tests at
observable contracts. Keep hardware-specific effects thin and portable logic independently testable.

## Preset and control state flow

The intended contract is **sample → normalize/filter → resolve shared controls and bypass events →
request a bounded preset selection → prepare outside the audio callback → publish a valid state →
report requested/active/loading/error status**. [ADR 0001](decisions/0001-stereo-ux-contract.md)
accepts dry fallback before a preset is ready, retention of the last valid
preset on failure, and skipping superseded requests. ADR 0008 preserves live patched-CV startup
after qualification. Unpatched startup requests the last successful manual bookmark, with display 1
only for a missing/invalid saved identity; CV unplug retains the committed active preset. Manual
pushes and stable CV addresses authorize requests to the same loader/publication boundary. Browsing
changes only a candidate: if pushed request B is loading while C is browsed, B continues until a later
push actually requests C. Publication
uses a coherent stereo transaction; if exclusive preparation/activation is needed, use bounded dry-through following the pedal's audible
policy. Exact ownership/publication and transition conditioning/duration require measured design in
#4/#27. The existing volatile flag and fixed delay are not a completed solution.

[ADR 0002](decisions/0002-electrical-interface-contract.md) supplies accepted voltage families,
musical transfer functions, parameter timing and gate/load/fault/quality targets. Implement these
through a carrier-specific adapter and calibrated control model. The Seed3 Eurorack Dev Kit's
[audited circuit blocks](seed3-reference-audit.md) and its R&D carrier profile can support these
experiments; use the actual conditioned interfaces, mux/pin map and independently measured ADC/DAC
calibration. Signal names, units and the Seed pin allocation are defined in [interfaces](interfaces.md);
carrier connector/routing details remain #20/#34.

The [selector/capacity study](preset-capacity-and-selection.md) records the accepted 61-position
push-encoder/CV selector alongside historical pot comparisons, 64/75-slot storage examples and
per-GiB SD estimates. The [catalog contract](preset-catalog-contract.md#admit-payloads-against-a-bounded-profile)
records the accepted caps of 8 KiB per canonically packed NAM, 4,096 mono IR taps at 48 kHz
and 1.75 MiB per V2 bank. ST3K Stereo runtime limits are pending #4. The variable-count
bank format supports 61 rows.

Qualify the accepted 61 positions against CV accuracy/noise, quantization stability, display
presentation, storage space, load latency and supported processing profiles. More SD capacity alone
does not make more slots usable.
Handle malformed banks, missing assets, incompatible versions, empty slots, and interrupted loads
without out-of-bounds reads or uncontrolled callback work. Preset switching stress must include
continuous CV movement and channel-specific bypass changes.

V1 has no SD dependency. A later SD revision must decide whether it imports banks, exposes a catalog
or supplies another backend, then qualify source precedence and missing/invalid-card behavior before
adding filesystems or front-panel hardware.
Any format/protocol migration must update firmware, Python, browser editing/flash/sync, and fixtures
as one coordinated contract; do not require a new format version merely to remove a UI limit.

## Planning gates

The [roadmap](roadmap.md) is the executable dependency plan. Behavior, electrical interfaces,
resource allocation, display and optional-SD decisions should leave concrete contracts for parallel
implementation. Schematic integration/layout require reconciled pins and panel geometry; final
acceptance requires the actual Seed3 carrier. Build success and host reference tests are evidence
for software integrity, not a substitute for target timing or electrical measurements.
