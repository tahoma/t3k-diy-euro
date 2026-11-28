# Eurorack architecture planning

This document records the inherited architecture and the boundaries the issue plan must establish.
It does not claim the proposed module is implemented or choose an unmeasured stereo processing
profile. [Requirements](requirements.md) own product intent; [interfaces](interfaces.md) own approved
physical/logical contracts; [decisions](decisions/README.md) record accepted technical choices.

## Current pedal and intended module

| Concern | Current implementation | Required or proposed module work |
| --- | --- | --- |
| Audio routing | `AudioCallback` reads the left input and writes the processed/bypass result to both outputs. One gate/EQ chain and one convolver are shared globally. | True left/right paths with separate NAM/EQ/convolver histories and a deliberate linked noise-gate envelope across currently processing channels. LEFT/MONO feeds both inputs only when RIGHT is unpatched. See [ADR 0001](decisions/0001-stereo-ux-contract.md). |
| NAM resources | Two A2-Lite instances support two serial blocks in one mono chain. | A stereo profile needs measured instance/state/weight and memory-placement budgets; two complete dual-NAM chains would need four instances. |
| Controls | Six ADC channels, A0–A5, feed gain/volume/EQ/gate mappings. Four digital inputs read the rotary selector. | Seven replacement pairs with bipolar EQ and unipolar other CV. Retained musical laws and 10/20 ms response targets are accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md); protected/calibrated implementation remains downstream. |
| Bypass | One footswitch toggles one `effect_active` state. Bypass still applies output volume and duplicates left input. | Two toggle/LED/gate paths. Patched high requests bypass; patched low requests processing; unplugging restores the current toggle. Dry bypass skips all parameter gain, including OUTPUT. Each LED is lit for processing and off for dry/fallback. |
| Preset bank | Format v2 has a variable entry count, while the app builds four slots and the physical selector chooses four. | A finite catalog count `N`, capability/version negotiation, consumer bounds validation, and expanded app/CLI/sync behavior. |
| Preset transport | QSPI bank at `0x90600000`; the current bootloader-writable region gives `0x1c0000` bytes (1.75 MiB). Serial directory output caps entries at 16. | Catalog/storage policy must fit the qualified flash layout or explicitly migrate it; remove unrelated UI/protocol caps deliberately. |
| Preset loading | `SwitchToPreset` clears `model_loaded`, delays 3 ms, loads/prewarms, and reenables processing. | Retain the last committed/recoverable preset while preparing; permit bounded dry-through where exclusive work requires it. Latest stable request wins; stale candidates cannot publish. Failures retain/resume the last valid preset; if none is active, use dry fallback. Publication/lifetime and measured transition bounds remain downstream. |
| Indication | Four preset LEDs plus one status LED. | Distinguish requested/preparing/active/failed states without reporting early activation. Display technology, exact presentation, and GPIO/power budget remain open. |
| Connectivity | On-Seed USB-C is used for presets/firmware; the running app can request Daisy DFU over serial. No carrier SD interface exists. | Front USB for routine updates; forced BOOT/RESET recovery may require module removal under [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). Front recovery controls are optional; SD is deferred beyond v1 under [ADR 0006](decisions/0006-defer-sd-expansion.md). |
| Power/mechanics | Pedal supply, enclosure, board, jacks, pots, and off-board wiring. | Rack +/-12 V without rack +5 V, local digital power, and a jointly designed panel/carrier. ADR 0002 sets 10 Vpp nominal/20 Vpp clean audio, loading, dry quality and +/-15 V input protection targets. |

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

## Common firmware and front-end profile

The user accepted a single firmware image with a startup-latched analog resistor-divider ID for
mono, stereo and potential future front-end revisions. Assign `FRONTEND_ID_ADC` to A7/D22/PA5/header
29 at ADC-array index 7; move reserved `CV_PRESET_PRESENT` to D26/PD11/header33. Keep the seven control
indices 0–6 unchanged. Eight channels may remain in the ADC scan, but profile identity is latched
before audio startup rather than changed live. Front-board exchange is power-off only.

The core/reference-side resistor and front-end coding resistor produce ratiometric voltage bands.
The [permanent 16-code map](frontend-identification.md) defines fixed guarded windows: `0x0` is
Dev v1 for the initial development board, `0x1` is mono v1, `0x2` is stereo v1, and `0x3`–`0xF` remain
unassigned. Dev v1's operational capabilities remain unspecified; both module profiles lack
qualified presence sensing.
Reject rail-zone, ambiguous or unsupported readings. #14/#20/#34 choose rail, parts and connector/return
details; #24 qualifies acquisition and implements startup identification, thresholds and invalid-ID behavior.
The code can identify channel count and revision/capabilities, but future sensing is usable only
when that exact profile and its detector implementation have been qualified.

The mono profile processes the left path with the shared seven controls; stereo retains independent
left/right state and the accepted linked-gate behavior. Do not allocate a second active DSP chain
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

For a possible Rev 2 front end, reserve nine qualified source-presence inputs (seven CV and two
bypass gates) on their Seed pads and on the inter-board connector/processor routing, alongside the
A7/D22 analog front-end ID. These flags would let a future MIDI resolver distinguish patched 0 V from an
unpatched pot/toggle source. They do not select the analog source: v1 hardware normaling and gate
priority work without them, and v1 firmware ignores them. See the
[reserved signal contract](interfaces.md#reserved-source-presence-interface-for-future-midi).

The proposed sense lines are active-HIGH 3.3 V digital inputs with core-side inactive LOW bias;
actual sensing circuits are deferred. #20/#34 include the contacts, routes, safe defaults and space
in the first processing-board design. #56 must define both zero-safe detection and a capability/enable
mechanism through the qualified front-end profile table; a biased LOW on a v1 front end cannot
establish that no CV is patched. Reserving the interfaces permits later evaluation without adopting MIDI or
Rev 2 detector implementation now. With the later encoder-option reservation, 27 GPIO pads are held
and four are spare: D1/D2/D6/D25, including ADC-capable A10/D25.

## V1 storage boundary

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD beyond v1 and releases D1–D6/D25 plus all
SD inter-board contacts/routes. V1 has no SD socket/pads, panel cutout/card keepouts, media supply
allocation, driver or filesystem/backend. Front USB/QSPI remains the loading path. The released
pads were released without a replacement assignment by that decision. The later ADR 0007 reserves
D3/D4/D5 for the encoder option and exposes the other four as generic internal spare connections.
Later SD hardware/backend work follows #40 through #22/#33; SD-over-SPI needs a backend and native
SDMMC would need pin reallocation alongside the encoder option.
Archive capacity and convenient offline bank exchange do not remove selector or activation limits.

## Encoder option and internal expansion access

[ADR 0007](decisions/0007-encoder-option-and-spi-pin-preference.md) reserves encoder-option A/B/push
on D3/D4/D5. It preserves SPI3-capable spares D2=SCLK, D1=MISO, D6=MOSI and D25=software CS.
The user favors general SPI flexibility over native SDMMC; the latter needs D4/D5/D6 and conflicts
with this encoder placement. SD in SPI mode remains a later possibility, not an implemented backend.

Expose the four spare pads as EXP_GPIO_D1/D2/D6/D25 through dedicated internal processing/front-PCB
contacts and routes, with nearby DGND returns. #20/#34 assign actual contact numbers and validate
connector/routing fit. These are internal 3.3 V logic connections; no external panel port, SPI
peripheral/driver/device or add-on power is selected. Local test pads or a small DNP header with four
signals/two grounds/no power are optional if they fit; later signal integrity and unpowered behavior
still need review. Extra CS, IRQ, reset or power-enable needs may consume additional resources.

The current seven pot/CV ADC paths and D26's unqualified future presence status remain unchanged.
#7 must explicitly accept the selector/source-ownership/startup behavior before enabling encoder
operation. Browse-and-confirm is a candidate; #20 verifies a real encoder footprint/push support.
No phase of this pin plan frees PRESET CV's ADC or accepts a speculative detection circuit.

## Feasibility before promising processing combinations

The upstream [performance table](../../README-pedal.md#performance) reports mono callback usage near
42% for A2-Lite, 54% for NAM plus 4,096-tap IR, and 83% for two serial A2-Lite models at
48 frames/48 kHz and 480 MHz. These were not remeasured on a physical device in the initial baseline.
Naively doubling those percentages is only a warning about feasibility, not a stereo measurement.

The `dsp-feasibility` issue must produce a supported-profile matrix with worst-case callback cycles,
actual clock/deadline, memory-region usage, audio/control/storage load, and transition behavior.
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

| Boundary | Owns | Must not acquire implicitly |
| --- | --- | --- |
| Board/electrical adapter | Seed/carrier initialization, ADC/GPIO/codec mapping, calibration constants, protected inputs, display/USB/SD effects. | Portable parameter math, preset-format policy, or shared DSP channel state. |
| Control model | Shared normalized values/units, parameter transfer functions, filtering, preset quantization, bypass event/priority state. | Blocking I/O or storage/device ownership. |
| Audio engine | Independent channel audio/model/filter/convolver state, explicit linked noise-gate control, routing, supported chain execution, deadline accounting and safe state consumption. | Filesystem access, allocation, display refresh, or unbounded work in the callback. |
| Preset catalog and loader | Validated catalog/asset bounds, format/version checks, lookup, staging, preparation, request coalescing, and published-state lifetime. | A delay-based assumption that no callback still references mutable state. |
| Transport/capabilities | Device-supported counts/profiles/versions and checked USB/serial/optional-SD transfers and status. | A browser-only fixed slot count or assumptions that incompatible firmware will accept a bank. |
| Authoring tools | Model/IR conversion, metadata policy, bank construction, browser editing, and shared test fixtures. | Consumer-specific corrections hiding producer metadata errors. |

These are proposed ownership seams, not an adopted folder hierarchy or a request to refactor the
entire codebase in one issue. Introduce only the seams needed by the assigned work, with tests at
observable contracts. Keep hardware-specific effects thin and portable logic independently testable.

## Preset and control state flow

The intended contract is **sample → normalize/filter → resolve shared controls and bypass events →
request a bounded preset selection → prepare outside the audio callback → publish a valid state →
report requested/active/loading/error status**. [ADR 0001](decisions/0001-stereo-ux-contract.md)
accepts live selection at startup, dry fallback before a preset is ready, retention of the last valid
preset on failure, and skipping superseded requests. Publication uses a coherent stereo transaction;
if exclusive preparation/activation is needed, use bounded dry-through following the pedal's audible
policy. Exact ownership/publication and transition conditioning/duration require measured design in
#4/#27. The existing volatile flag and fixed delay are not a completed solution.

[ADR 0002](decisions/0002-electrical-interface-contract.md) supplies accepted voltage families,
musical transfer functions, parameter timing and gate/load/fault/quality targets. Implement these
through a carrier-specific adapter and calibrated control model. The Seed3 Eurorack Dev Kit's
[audited circuit blocks](seed3-reference-audit.md) and its R&D carrier profile can support these
experiments; use the actual conditioned interfaces, mux/pin map and independently measured ADC/DAC
calibration. Signal names and units are defined in [interfaces](interfaces.md); exact pins remain #5.

The [initial selector/capacity study](preset-capacity-and-selection.md) compares pot/encoder usability,
current software limits, example flash capacity and per-GiB SD estimates. Its 64-slot storage target
and encoder/banking alternatives are proposals; the accepted pot/CV interface has not changed.

Choose `N` together with CV resolution/noise, quantization stability, display capacity, storage space,
load latency and supported stereo profiles. More SD capacity alone does not make more slots usable.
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
