# Eurorack variant requirements

This fork is planning a Seed3-based Eurorack version of the TONE3000 IR/NAM pedal.
The requirements below distinguish the user's accepted product intent from decisions still to be
made. The [roadmap](roadmap.md) assigns bounded work and dependencies; its issue links own execution.
The current sources still implement the original pedal unless an implementation issue says otherwise.

## Accepted requirements

| ID | Requirement | Required outcome |
| --- | --- | --- |
| UX-01 | Shared parameter control | IN, GATE, OUT and LOW, MID, HIGH each have a pot and overriding CV jack, in the pedal's control order. GATE controls the noise-gate threshold. The six controls are shared across the stereo pair. Patched CV replaces its pot. Unplugging returns to the current pot value with smoothing and no pickup. OUT controls the processed level. Dry bypass has a fixed transfer. |
| UX-02 | Shared preset selection | Replace the four-position rotary selector with a shared PRESET push encoder and overriding PRESET CV input under [ADR 0008](decisions/0008-61-preset-push-encoder.md). Six parameter pot/CV pairs remain; PRESET has no pot. Unpatched turning only browses; a short push requests loading that candidate. Patched CV, including 0 V, owns selection. Unplugging retains the committed active preset without returning to an older manual selection. While CV is patched, ignore encoder turns/pushes and display the CV selection; do not queue gestures or update a hidden manual candidate. On unplug, seed the candidate from the committed active preset and discard the pre-CV candidate. With none active, stay dry, seed the candidate from the remembered manual selection (or display 1 without a valid saved identity), and wait for a fresh push. Clockwise advances one slot per detent, clamped at 1/61 without acceleration. Browsing does not change the authorized load request. A push on the already active preset cancels another pending load and confirms/remembers the active selection without reloading. V1 has one ordinary push action at most once per physical push, with no additional double/long/hold-repeat action. |
| UX-03 | True stereo audio | Expose two inputs and two outputs with separate mutable EQ/NAM/convolver histories. LEFT/MONO feeds both separate DSP channels only when RIGHT is unpatched; selected input sources are [silence, R] for RIGHT-only, [L, R] for both patched, and [silence, silence] for neither patched. These describe input excitation, not forced zero outputs or cleared tails. Do not substitute duplicated processed output for two channels. |
| UX-04 | Paired bypass control | Provide one maintained toggle, LED indication, and overriding gate input per audio channel. While patched, ignore the toggle: high requests BYPASS and low requests PROCESS. Unplugging restores the toggle's current physical position. See [ADR 0001](decisions/0001-stereo-ux-contract.md). |
| UX-05 | Front USB updates and service recovery | Extend the on-Seed USB-C connection for routine preset uploads and software-triggered firmware updates while the application responds, without removing the module. Forced recovery may require removal to reach the Seed's BOOT/RESET controls. No dedicated front REC control is required. The PRESET encoder push is a selector input under ADR 0008; no updater/recovery gesture is adopted. See [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). |
| UX-06 | Numeric preset indication | Replace the four preset LEDs with an indication suitable for the larger preset range. The proposed multi-digit segment display is a candidate, not a selected part or interface. |
| UX-07 | Larger preset library | Support 61 stable logical preset positions, indices 0–60 displayed as 1–61. Empty or incompatible positions keep their identity and do not rescale CV mapping. Payload/bank byte limits and supported processing profiles need independent qualification; this is not a guarantee that 61 worst-case payloads fit. Preserve the original pedal's four-slot compatibility. |
| UX-08 | SD deferred beyond v1 | Use front USB/QSPI for v1. Under [ADR 0006](decisions/0006-defer-sd-expansion.md), omit SD socket/pads, panel opening, card-access space, media-power allowance and backend. Release all seven SD GPIO and inter-board reservations. Later SD may require a processing-board/connector revision; #22/#33 follow v1 acceptance. |
| UX-09 | Eurorack power | Use rack +12 V, ground and -12 V with locally generated digital power and no rack +5 V requirement. Provide protection, regulation, grounding and a published current/thermal budget. |
| UX-10 | Seed3 product target | Final electrical/mechanical acceptance uses Seed3 on the new carrier. Qualified older Seed hardware may supply explicitly identified R&D evidence without changing the target. |
| UX-11 | Dry bypass independence | Dry bypass skips INPUT GAIN, noise gate, EQ, NAM, IR and the OUTPUT pot/CV. Processed OUTPUT at zero must not mute bypass. Fixed dry gain/quality targets are accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md); [#17](https://github.com/tahoma/t3k-diy-euro/issues/17) implements and measures the analog/converter calibration. |
| UX-12 | Preset startup and publication | Follow patched live PRESET CV after startup qualification. Unpatched startup requests the last successfully activated or explicitly confirmed manual preset; only a missing/invalid saved identity falls back to display 1. A valid saved identity whose payload is unavailable is still requested, with dry/error rather than a neighboring preset. The saved bookmark changes only from successful manual activation or explicit confirmation of the already active preset, never CV/browse/failed/superseded requests. Backend/save timing/bank-update policy remain implementation work in #69/#70. Route dry until the first valid preset is ready; later failures retain the last working preset and report an error. The latest stable request wins; superseded loads cannot publish, and returning to the active preset cancels pending work without unnecessary reload. Publish one shared preset coherently to both channels while retaining their bypass commands. |
| UX-13 | Processing indication | Each bypass LED is lit while its channel is processing and off while dry/bypassed, including the initial dry fallback. Silence from the noise gate or OUTPUT at zero is still processing. |
| UX-14 | Linked noise gate | Use a common gate decision/gain envelope across channels currently processing. Bypassed audio is ungated and bypassed channels are excluded from the linked detector. This shared control does not merge the channels' EQ/NAM/convolver histories. |
| UX-15 | Preset handoff | Keep the active preset committed and recoverable; prefer continuing its processing where safe. Required exclusive preparation or activation may use bounded temporary dry routing rather than intentional silence, using the parameter-independent dry path. Publish the latest candidate or restore the prior good preset on failure, without assuming memory for two engines. Safe synchronization and measured bounds belong to [#27](https://github.com/tahoma/t3k-diy-euro/issues/27); the pedal's fixed delay is not adopted as synchronization. |
| UX-16 | Electrical/control targets | Follow [ADR 0002](decisions/0002-electrical-interface-contract.md): EQ CV -5/+5 V with 0 V flat; other CV 0/+5 V; retained initial musical ranges; 10 Vpp nominal/clean 20 Vpp audio; specified dry quality/loading and +/-15 V input fault tolerance. These are circuit acceptance targets requiring validation. |
| UX-17 | Sequencer/control response | INPUT/OUTPUT 95% settling <=10 ms; EQ/noise-gate-threshold <=20 ms. Capture bypass high/low intervals >=1 ms; audible response starts <=2 ms when the requested route is available. Keep commands live during preset-induced dry fallback. Test preset sequencing at 16 stable steps/s (62.5 ms holds) as an R&D objective, publishing qualified rates/latency/dry/dwell per profile. |
| UX-18 | Compact panel preference | Continue the 6 HP mono and 8 HP stereo [working sketches](front-panel-sketch.md); keep other width studies as historical comparisons. #20 validates final width, the selected push encoder, component fit and ergonomics. A sketch width is provisional until those checks pass. |
| UX-19 | Future MIDI provision | MIDI need not ship in v1. Reserve an internal RX-only UART connection, connector/conditioning footprint and keepouts, and a 10 mA digital 3.3 V budget under [ADR 0004](decisions/0004-midi-expansion-reservation.md). Reserve USART1 RX on PB7 / D14 / physical Seed header 15; no TX, front MIDI jack or additional USB port. #55 implements/reviews the first-carrier provision before #34; #56 owns the later optional control contract. |
| UX-20 | Common mono/stereo firmware | Use one firmware image with a startup-latched analog front-end ID on A7/D22/PA5/header29, ADC index7. A resistor divider and guarded voltage windows identify mono/stereo and allow additional revision/capability profiles. Reserve open/short readings as invalid; no live mode switching or hot swapping. #14/#20/#34 define divider/connector details, #24 acquisition/decoding/profile handling. The [fixed 16-code map](frontend-identification.md) assigns Dev v1 to 0x0 for the initial development board, mono v1 to 0x1 and stereo v1 to 0x2, leaving 0x3–0xF unassigned. Dev v1's channel count/capabilities remain unspecified. Keep PRESET CV on A6/D21 at ADC index6 and required PRESET presence on D26. Eight ADC channels remain: six parameters, PRESET CV and front-end ID; no ADC is freed. See [resource allocation](decisions/0005-seed3-resource-allocation.md); physical qualification and measured DSP support remain separate. |
| UX-21 | Future source-sensing provision | Retain six parameter-CV-presence and two bypass-gate-presence Seed inputs plus dedicated inter-board contacts/routes for a possible MIDI-capable Rev 2 front end. V1 parameter normaling/gate priority remain independent and v1 firmware ignores these eight reserved lines. Proposed active-HIGH 3.3 V inputs default LOW on the core; #20/#34 define actual connector/circuit details and #56 must qualify patched-0 V detection and capability enablement before arbitration uses them. Required PRESET presence on D26 is separate under ADR 0008; its actual detector and hardware validation remain pending. No MIDI operation is implied. |
| UX-22 | Internal spare-GPIO expansion access | Under [ADR 0007](decisions/0007-encoder-option-and-spi-pin-preference.md), expose D1/D2/D6/D25 through four dedicated internal processing/front-PCB connector contacts/routes with nearby DGND. These GPIOs remain functionally spare; prefer SPI3 MISO/SCLK/MOSI/software-CS, with no peripheral/device/power assignment. Optional local test pads or a 4-signal/2-ground DNP header depend on fit; no power contact or external panel port is selected. |
| UX-23 | Preset encoder resources | Assign required A/B/PUSH to D3/PC9, D4/PC8 and D5/PD2 respectively, with required PRESET CV presence on D26/PD11. [ADR 0008](decisions/0008-61-preset-push-encoder.md) adopts the push encoder; #7/#28 settle remaining behavior and #20 verifies the selected part/fit. Qualified patched-0 V detection is required. The GPIO budget is 18 required, 9 reserved and 4 spare; PRESET ADC A6/D21/index6 remains assigned. |
| UX-24 | Semitone-spaced preset CV | PRESET CV centers are `V_i = i / 12 V` for logical index `i` = 0–60: 0 V selects display 1, 5 V selects display 61, and each semitone step advances one position. Keep identities stable across holes; no CV bank layer is required. Exact boundaries/hysteresis/dwell remain #7/#28 work. |
| UX-25 | Panel labels and order | Group the PRESET encoder, display, and front USB above the six primary pots. Align USB left, PRESET CV center, and the encoder right. Mono has IN/GATE/OUT down the left and LOW/MID/HIGH down the right. Stereo has IN/GATE/OUT above LOW/MID/HIGH. Below the pots, order bypass and FX, parameter CV, EQ CV, and audio. Give each Stereo bypass pair a clear channel label. Octagons identify bypass gate jacks. An A prefix and square outlines identify audio jacks. The working front-panel sketch records the current exact legends. Mono PRESET.CV sits between its audio jacks. Stereo PRESET.CV stays upper-center. Pot/CV legend changes preserve ADC/pin allocation. Exact positions, orientation, and physical access remain #20 validation. |
| UX-26 | Pedal artwork homage | Name the 6 HP Mono panel T3K and the 8 HP Stereo panel ST3K. Use light lettering on a black panel, solid pedal-face wordmarks with a small S/T join on Stereo, and regular Arial Narrow control labels from the upstream pedal artwork. Keep native vector sources and rendered lettering consistent without font substitution. Exact print finish, ink/engraving tolerances and readability remain #20 validation. |
| UX-27 | DIY front-panel assembly preference | Minimize hand-soldered flying wires in the final Mono and Stereo front assemblies. Mount the controls, jacks, indicators and connectors directly to a PCB wherever practical. Prefer through-hole parts suitable for hand soldering. Use preterminated plug-in assemblies where a cable is needed, such as the front USB extender. #20/#34 review exceptions and mechanical support. |
| UX-28 | Hobbyist parts sourcing | Select components that builders can obtain in small quantities from ordinary retail suppliers. Verify the exact orderable part and minimum quantity before committing a BOM choice. A quote-only, factory-tray minimum or remaining end-of-life listing alone is insufficient. |

Keep the shared upper FX/bypass zone nearest the knobs in both variants. Mono FX sits to the right
of BYP GATE on the same row, with its label above; stereo FX positions remain unchanged. Separating
this zone from the two parameter-CV rows and bottom audio aims to ease
finger access and reduce cable crowding; a fully patched 1:1 review remains required in #20.

LOW and HIGH are the product/UI aliases of internal BASS and TREBLE. The labels retain the accepted
EQ gain laws; GATE retains the noise-gate-threshold law. Visual order does not reorder firmware's
six original ADC indices or GPIO assignments; see [the signal mapping](interfaces.md#pin-namespaces-and-current-controls).

The accepted stereo control inventory is six shared pots, one PRESET push encoder, seven CV inputs, four audio jacks,
and two bypass gate jacks, plus two bypass toggles/LEDs, preset indication, and front USB.
That is thirteen signal-input/output jacks before optional recovery hardware. Panel width,
depth, hand/patch access, board stack, and connector placement are not yet selected. The user's
active sketches are 6 HP mono and 8 HP stereo; the selected encoder and full stack must fit before
either width can be accepted.

The MIDI reservation adds internal carrier resources, not a front-panel control or shipping MIDI
feature. The connector is DNP by default; pads/routing/keepouts remain on the first PCB. Its
provisional 10 × 8 mm PCB zone and 10 mm free Z allowance require #20 validation. Display allocation must respect the reserved USART1/PB7 resource; PB6/D13 TX is not claimed.

Routine preset-bank upload is maintenance: the current implementation resets into the Daisy
bootloader, writes the separate bank region and reboots, interrupting audio. This is distinct from
live PRESET encoder/CV selection among installed presets. Forced recovery is a service operation and
may use the Seed's controls after module removal. The required encoder push has no adopted service
or REC gesture.

## Decisions to settle

| Decision | Questions the issue must answer | Workstream key |
| --- | --- | --- |
| Control source transition implementation | Meet the accepted 10/20 ms settling targets; establish ADC headroom, calibration/noise/source-impedance budgets and insertion-transient behavior. Preserve replacement/current-pot return and the accepted transfer laws in [ADR 0002](decisions/0002-electrical-interface-contract.md). | `cv-cell`, `adc-controls` |
| Control transfer validation | Validate selected voltage families, linear electrical pot travel, musical laws, endpoint saturation and +/-15 V powered/unpowered input tolerance; publish component-dependent accuracy and current/rail-injection limits. | `cv-cell`, `adc-controls` |
| Preset selection specifications | Implement the accepted 61-position push-encoder/CV contract in [ADR 0008](decisions/0008-61-preset-push-encoder.md). Resolve quantization boundaries/hysteresis/dwell, empty-slot indication, measurable stability/load latency, requested-versus-active/error indication and persistence backend/save timing/bank-update policy. Preserve same-active confirmation without reload and one ordinary push action at most once per physical push, with no added double/long/hold-repeat action. V1 stepping is clamped at one slot per detent without acceleration. Preserve accepted unpatched browse/short-push loading, restore-last-successful-manual startup and active-preset retention on CV unplug. Initial/later failure routing and latest-stable-request publication remain accepted; patched CV owns selection even at 0 V. | `preset-contract` |
| Bypass and transition implementation | Derive actual trip points/hysteresis within LOW<=1 V/HIGH>=3 V bounds and meet the accepted 1 ms pulse/2 ms onset target. Specify valid-input qualification and measured dry-handoff bounds; implement safe publication rather than copying the pedal's fixed delay. | `bypass-io`, `bypass-state`, `preset-loader` |
| Audio electrical transfer | Validate the accepted 10 Vpp nominal/20 Vpp clean swing, fixed dry gain, loading and quality targets. Measure ADC/DAC calibration independently and record clipping, tolerances, rail and load conditions. | `audio` |
| Supported processing and sequencing | Measure stereo NAM/IR profiles, state placement, CPU/memory margins and transition costs. Test 16-step/s sequencing, distinguishing cold/warm/cached cases, actual activation/dry/dwell and skipped steps; validate linked gating. Record a product tradeoff if targets cannot fit. | `dsp-feasibility`, `preset-loader`, `preset-selector` |
| Display | Meaning of the suggested “eight-segment” display, digit count, readability, loading/error states, technology, interface, refresh/noise, pin and power cost. | `display-choice` |
| Physical and power envelope | HP/depth/stack, power connector, +/-12 V rail tolerances/local supply topology, current/inrush/thermal budgets, USB interactions, mounting and recovery access. No rack +5 V requirement is already accepted. | `panel`, `power` |

The initial target is a stereo pair with shared controls and selection. Dual-mono operation may be
considered as a later mode if it preserves the accepted interface and has a separate behavior and
resource contract; it is not a reason to add two full control sets to the first module.

The bypass source-priority table applies independently to each channel. While a gate cable is
patched, the panel toggle has no effect on the requested mode; removing the cable restores the
toggle's current position, including changes made while patched. A short pulse bypasses only
while high, without latching. A valid gate already high at startup or insertion requests bypass;
it does not need a new rising edge. A patched low gate must remain distinguishable from an
unpatched jack. The accepted behavior does not choose the jack-detection/normaling circuit,
electrical thresholds or pre-valid-input fallback.

LEFT/MONO normaling shares an input signal only in the accepted unpatched-RIGHT case; the two
DSP channels retain separate state and their own bypass paths. This is different from processing
one mono channel and copying its output. Silence in the source table does not require output
samples to be zero or processing histories/tails to be cleared. Dry bypass uses the selected input source
and ignores every user-controlled INPUT/OUTPUT gain and gate/EQ/NAM/IR stage; its fixed analog and
calibration transfer remains part of the electrical contract.

All six parameter pot/CV pairs use replacement: a patched CV owns the control while the pot is ignored.
Removing the cable resumes the pot's **current** value with smoothing, including any movement
made while patched. No pickup/soft-takeover or retained previous-pot value is used.
Accepted response bounds and electrical ranges are in [ADR 0002](decisions/0002-electrical-interface-contract.md);
component conditioning/calibration and discrete preset quantization remain downstream work.
For PRESET, patched CV owns selection even at 0 V, requiring a qualified presence detector rather
than voltage-only inference. Its centers are `V_i = i / 12 V` for logical index `i` from 0 through 60;
0 V requests display 1 and 5 V requests display 61. Missing positions are not compacted or rescaled,
and no CV bank layer is required. Unpatched encoder turns change only the browsed candidate; a
short push requests its load. Browsing alone does not change the sounding preset. At unpatched
startup, request the last successfully activated or explicitly confirmed manual preset. If the saved
identity is missing or invalid, request display 1 (logical ID 0). A valid saved ID whose payload is now missing, invalid or
incompatible remains the requested ID: use dry/error until a valid preset is ready, without silently
selecting a neighboring slot. Startup with patched CV follows that source after qualification.

CV unplugging keeps the committed active preset and does not automatically restore an older manual
selection. Invalidate pending requests from the former CV owner so they cannot publish after unplug.
Seed the browsed candidate from that committed active preset and discard the pre-CV manual candidate.
If no preset is active, remain dry and seed the candidate from the remembered manual selection, or
display 1 only when no valid saved identity exists; wait for a fresh short push before requesting a
load. While CV is patched, ignore encoder turns and pushes, keep the display following CV selection,
and do not queue gestures or update a hidden manual candidate.

Each clockwise detent advances one slot and each counterclockwise detent retreats one; clamp at
displays 1 and 61, with no wrapping or acceleration. Browsing alone never changes the authorized
load request. If a pushed request B is loading while the user browses C, B continues; only a later
push requesting C supersedes it. A push whose candidate is already committed active cancels any
other pending load, confirms/remembers that preset as the manual selection, and does not reload it.
V1 uses one ordinary push action at most once per physical push; add no separate double/long/hold-repeat
action and no REC role. [Long-press cancel #71](https://github.com/tahoma/t3k-diy-euro/issues/71)
and [acceleration #72](https://github.com/tahoma/t3k-diy-euro/issues/72) are post-v1 investigations
blocked by #40; they do not gate v1 work.

The persistent manual bookmark represents successful manual activations or explicit confirmations
of the already active preset. CV activity,
browsing, failed loads and superseded requests do not update it. The current pedal has no such
persistent manual bookmark. Backend/location, safe writes while firmware executes from QSPI,
wear/power-failure handling, save timing and bank-update policy require design; no storage IC, power
allocation or location is selected by this UX decision.
[Backend decision #69](https://github.com/tahoma/t3k-diy-euro/issues/69) must be resolved before
schematic/PCB freeze #34; [implementation #70](https://github.com/tahoma/t3k-diy-euro/issues/70)
blocks selector implementation #28. These decisions must preserve the saved-identity/missing-payload
distinction above.

If A is active, B is loading and C becomes the latest authorized request (a stable CV address or
a pushed manual candidate), B cannot publish: retain A as committed and recoverable while C is prepared, allowing bounded dry during required
exclusive preparation or activation. An authorized request returning to A cancels B without
unnecessary reload; browsing A alone does not cancel a pending request. Before any valid preset, use dry; a later failure keeps the last
working preset and reports the error. Preserve both channels' bypass commands during loading and
publish the shared preset coherently. See [ADR 0001](decisions/0001-stereo-ux-contract.md).

The linked noise gate considers only channels currently processing. A bypassed channel neither
contributes to that detector nor receives gating in its dry path. The LED follows the actual route:
lit for processing, off for dry/bypassed, including initial fallback and temporary dry handoff.
The temporary-dry policy does not promise uninterrupted processing or memory for two complete
engines. It permits no intentional silent handoff, and does not adopt the pedal's
fixed-delay synchronization; [#27](https://github.com/tahoma/t3k-diy-euro/issues/27) must provide safe
publication and measured transition bounds.

## Evidence and acceptance boundaries

- Use qualified development hardware and report its revision, carrier, codec, bootloader, actual clock,
  sample rate, and block size. No Seed is currently on hand; identify the available legacy hardware
  before assuming a new board must be purchased. See [hardware compatibility](hardware-compatibility.md).
- Define measurable electrical limits separately from nominal musical mappings. Rack voltages do
  not directly enter raw Seed ADC/GPIO, and a codec's supported channel count does not prove the
  complete stereo DSP chain fits its deadline.
- Validate control math and format compatibility with deterministic fixtures; validate routing with
  left-only/right-only and independent-state cases. Storage/control traffic must not break audio timing.
- Validate panel access, power, protection, calibration, noise, and thermal behavior on representative
  final hardware before treating the physical module as accepted.
- V1 uses USB/QSPI without SD hardware or firmware. Keep #22/#33 after v1 acceptance and do not
  restore SD pin, connector, power or panel reservations without a new recorded decision.
- Preserve and disposition the inherited [baseline findings](baseline.md); new work must not hide
  metadata disagreements, ERC exclusions, or schematic/PCB inconsistencies.

## Reference scope

Reference material informs the interface decisions; it does not select this module's ranges or parts.
The [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
contains raw-I/O limits and application examples.

The official [Seed3 Eurorack Dev Kit product page](https://daisy.audio/products/seed-3-eurorack-dev-kit)
and [documentation/assets](https://docs.daisy.audio/product/Seed3-Euro-Dev-Kit/) are hardware
references for interfacing Seed3 with Eurorack. The documentation links schematics, a BOM, pinouts,
and [KiCad design releases](https://github.com/daisyaudio/Seed3-DevKit-Eurorack/releases/tag/Rev3),
and identifies the hardware as MIT-licensed. Use these as starting points for reviewing stereo audio
conditioning, CV/gate interfaces, rack power, and optional front SD. The dev kit's microSD reader is
on its carrier, not on Seed3. Record the source revision and verify each reused circuit against this
module's accepted UX, electrical ranges, and pin budget; the reference does not select our carrier
or require its complete feature set. Product/docs and the linked Rev3 release were checked on
2026-11-28.

The [reference audit](seed3-reference-audit.md) records verified circuit values and transfer
calculations used in #6. The dev kit is also a candidate [R&D carrier](hardware-compatibility.md).

The official [Daisy Patch documentation](https://docs.daisy.audio/product/Daisy-Patch/) adds
audio I/O, CV/gate conditioning and rack-power circuit examples in its
[Rev8 schematic](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/patch/ES_Daisy_Patch_Rev8.pdf).
Its assets also include a BOM, [EAGLE design files](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/patch/Patch-Design-Files-EAGLE.zip),
and front-panel design files. The documentation and linked Rev8 schematic were checked on 2026-11-28.

[Doepfer's A-100 technical details](https://www.doepfer.de/a100_man/a100t_e.htm)
describe its rack power and differing audio/CV/trigger conventions, rather than one universal CV range.
Sources were checked during planning on 2026-11-28; record the exact revision used for circuit decisions.
