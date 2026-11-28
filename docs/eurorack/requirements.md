# Eurorack variant requirements

This fork is planning a Seed3-based Eurorack version of the TONE3000 IR/NAM pedal.
The requirements below distinguish the user's accepted product intent from decisions still to be
made. The [roadmap](roadmap.md) assigns bounded work and dependencies; its issue links own execution.
The current sources still implement the original pedal unless an implementation issue says otherwise.

## Accepted requirements

| ID | Requirement | Required outcome |
| --- | --- | --- |
| UX-01 | Shared parameter control | INPUT GAIN, OUTPUT, BASS, MID, TREBLE, and GATE each have a pot and overriding CV jack. The six controls are shared across the stereo pair. Patched CV replaces its pot; unplugging returns to the current pot value with smoothing and no pickup. OUTPUT affects the processed path, not dry bypass. |
| UX-02 | Shared preset selection | Replace the four-position rotary selector with one shared pot/CV pair, following the same replacement/current-pot-return behavior. There are seven shared pot/CV pairs in total; independent per-channel control sets are outside the initial scope. |
| UX-03 | True stereo audio | Expose two inputs and two outputs with separate mutable EQ/NAM/convolver histories. LEFT/MONO feeds both separate DSP channels only when RIGHT is unpatched; selected input sources are [silence, R] for RIGHT-only, [L, R] for both patched, and [silence, silence] for neither patched. These describe input excitation, not forced zero outputs or cleared tails. Do not substitute duplicated processed output for two channels. |
| UX-04 | Paired bypass control | Provide one maintained toggle, LED indication, and overriding gate input per audio channel. While patched, ignore the toggle: high requests BYPASS and low requests PROCESS. Unplugging restores the toggle's current physical position. See [ADR 0001](decisions/0001-stereo-ux-contract.md). |
| UX-05 | Front USB updates and service recovery | Extend the on-Seed USB-C connection for routine preset uploads and software-triggered firmware updates while the application responds, without removing the module. Forced recovery may require removal to reach the Seed's BOOT/RESET controls. No dedicated front REC control or push pot is required. See [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md). |
| UX-06 | Numeric preset indication | Replace the four preset LEDs with an indication suitable for the larger preset range. The proposed multi-digit segment display is a candidate, not a selected part or interface. |
| UX-07 | Larger preset library | Support more than the pedal's four user-selectable slots, with a finite supported count `N` justified by selection stability, indication, storage, and processing profiles. |
| UX-08 | SD deferred beyond v1 | Use front USB/QSPI for v1. Under [ADR 0006](decisions/0006-defer-sd-expansion.md), omit SD socket/pads, panel opening, card-access space, media-power allowance and backend. Release all seven SD GPIO and inter-board reservations. Later SD may require a processing-board/connector revision; #22/#33 follow v1 acceptance. |
| UX-09 | Eurorack power | Use rack +12 V, ground and -12 V with locally generated digital power and no rack +5 V requirement. Provide protection, regulation, grounding and a published current/thermal budget. |
| UX-10 | Seed3 product target | Final electrical/mechanical acceptance uses Seed3 on the new carrier. Qualified older Seed hardware may supply explicitly identified R&D evidence without changing the target. |
| UX-11 | Dry bypass independence | Dry bypass skips INPUT GAIN, noise gate, EQ, NAM, IR and the OUTPUT pot/CV. Processed OUTPUT at zero must not mute bypass. Fixed dry gain/quality targets are accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md); [#17](https://github.com/tahoma/t3k-diy-euro/issues/17) implements and measures the analog/converter calibration. |
| UX-12 | Preset startup and publication | Follow the live preset pot/CV after startup settling. Route dry until the first valid preset is ready; later failures retain the last working preset and report an error. The latest stable request wins; superseded loads cannot publish, and returning to the active preset cancels pending work without unnecessary reload. Publish one shared preset coherently to both channels while retaining their bypass commands. |
| UX-13 | Processing indication | Each bypass LED is lit while its channel is processing and off while dry/bypassed, including the initial dry fallback. Silence from the noise gate or OUTPUT at zero is still processing. |
| UX-14 | Linked noise gate | Use a common gate decision/gain envelope across channels currently processing. Bypassed audio is ungated and bypassed channels are excluded from the linked detector. This shared control does not merge the channels' EQ/NAM/convolver histories. |
| UX-15 | Preset handoff | Keep the active preset committed and recoverable; prefer continuing its processing where safe. Required exclusive preparation or activation may use bounded temporary dry routing rather than intentional silence, using the parameter-independent dry path. Publish the latest candidate or restore the prior good preset on failure, without assuming memory for two engines. Safe synchronization and measured bounds belong to [#27](https://github.com/tahoma/t3k-diy-euro/issues/27); the pedal's fixed delay is not adopted as synchronization. |
| UX-16 | Electrical/control targets | Follow [ADR 0002](decisions/0002-electrical-interface-contract.md): EQ CV -5/+5 V with 0 V flat; other CV 0/+5 V; retained initial musical ranges; 10 Vpp nominal/clean 20 Vpp audio; specified dry quality/loading and +/-15 V input fault tolerance. These are circuit acceptance targets requiring validation. |
| UX-17 | Sequencer/control response | INPUT/OUTPUT 95% settling <=10 ms; EQ/noise-gate-threshold <=20 ms. Capture bypass high/low intervals >=1 ms; audible response starts <=2 ms when the requested route is available. Keep commands live during preset-induced dry fallback. Test preset sequencing at 16 stable steps/s (62.5 ms holds) as an R&D objective, publishing qualified rates/latency/dry/dwell per profile. |
| UX-18 | Compact panel preference | Aim for 4-6 HP and investigate an 8 HP fallback while preserving the full control inventory. Start with an evolving [working sketch](front-panel-sketch.md) in #44; #20 validates final width, component fit and ergonomics. A sketch width is provisional until those checks pass. |
| UX-19 | Future MIDI provision | MIDI need not ship in v1. Reserve an internal RX-only UART connection, connector/conditioning footprint and keepouts, and a 10 mA digital 3.3 V budget under [ADR 0004](decisions/0004-midi-expansion-reservation.md). Reserve USART1 RX on PB7 / D14 / physical Seed header 15; no TX, front MIDI jack or additional USB port. #55 implements/reviews the first-carrier provision before #34; #56 owns the later optional control contract. |
| UX-20 | Common mono/stereo firmware | Use one firmware image with a startup-latched analog front-end ID on A7/D22/PA5/header29, ADC index7. A resistor divider and guarded voltage windows identify mono/stereo and allow additional revision/capability profiles. Reserve open/short readings as invalid; no live mode switching or hot swapping. #14/#20/#34 define divider/connector details, #24 acquisition/decoding/profile handling. The [fixed 16-code map](frontend-identification.md) assigns Dev v1 to 0x0 for the initial development board, mono v1 to 0x1 and stereo v1 to 0x2, leaving 0x3–0xF unassigned. Dev v1's channel count/capabilities remain unspecified. Move reserved PRESET presence to D26. See [resource allocation](decisions/0005-seed3-resource-allocation.md); physical qualification and measured DSP support remain separate. |
| UX-21 | Future source-sensing provision | Retain seven CV-presence and two bypass-gate-presence Seed inputs plus dedicated inter-board contacts/routes for a possible MIDI-capable Rev 2 front end. V1 analog normaling remains independent and v1 firmware ignores these lines. Proposed active-HIGH 3.3 V inputs default LOW on the core; #20/#34 define actual connector/circuit details and #56 must qualify patched-0 V detection and capability enablement before arbitration uses them. No v1 sensing circuitry or MIDI operation is implied. |
| UX-22 | Internal spare-GPIO expansion access | Under [ADR 0007](decisions/0007-encoder-option-and-spi-pin-preference.md), expose D1/D2/D6/D25 through four dedicated internal processing/front-PCB connector contacts/routes with nearby DGND. These GPIOs remain functionally spare; prefer SPI3 MISO/SCLK/MOSI/software-CS, with no peripheral/device/power assignment. Optional local test pads or a 4-signal/2-ground DNP header depend on fit; no power contact or external panel port is selected. |
| UX-23 | Encoder-option pin reservation | Reserve D3/PC9, D4/PC8 and D5/PD2 for A/B/push respectively. This pin plan does not adopt an encoder, part or new preset UX: #7/#20 must settle behavior/fit, and encoder/CV arbitration needs qualified detection of patched 0 V. Current pot/CV behavior and ADC indices remain unchanged. |

The accepted stereo control inventory is seven shared pots, seven CV inputs, four audio jacks,
and two bypass gate jacks, plus two bypass toggles/LEDs, preset indication, and front USB.
That is thirteen signal-input/output jacks before optional recovery hardware. Panel width,
depth, hand/patch access, board stack, and connector placement are not yet selected. The user's
preferred width target is 4-6 HP, with an 8 HP fallback to investigate before proposing a wider module.

The MIDI reservation adds internal carrier resources, not a front-panel control or shipping MIDI
feature. The connector is DNP by default; pads/routing/keepouts remain on the first PCB. Its
provisional 10 × 8 mm PCB zone and 10 mm free Z allowance require #20 validation. Display allocation must respect the reserved USART1/PB7 resource; PB6/D13 TX is not claimed.

Routine preset-bank upload is maintenance: the current implementation resets into the Daisy
bootloader, writes the separate bank region and reboots, interrupting audio. This is distinct from
live PRESET pot/CV selection among installed presets. Forced recovery is a service operation and
may use the Seed's controls after module removal; a PRESET push function remains optional.

## Decisions to settle

| Decision | Questions the issue must answer | Workstream key |
| --- | --- | --- |
| Control source transition implementation | Meet the accepted 10/20 ms settling targets; establish ADC headroom, calibration/noise/source-impedance budgets and insertion-transient behavior. Preserve replacement/current-pot return and the accepted transfer laws in [ADR 0002](decisions/0002-electrical-interface-contract.md). | `cv-cell`, `adc-controls` |
| Control transfer validation | Validate selected voltage families, linear electrical pot travel, musical laws, endpoint saturation and +/-15 V powered/unpowered input tolerance; publish component-dependent accuracy and current/rail-injection limits. | `cv-cell`, `adc-controls` |
| Preset selection specifications | Evaluate pot versus encoder and library versus performance-bank capacity using the [initial study](preset-capacity-and-selection.md), preserving the current pot/CV contract until an explicit revision. Supported `N`, slot numbering, quantization/hysteresis/dwell, empty-slot identification, endpoints, measurable stability/load latency and requested-versus-active/error indication. Live startup selection, initial/later failure routing and latest-stable-request publication are accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md). | `preset-contract` |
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

All seven pot/CV pairs use replacement: a patched CV owns the control while the pot is ignored.
Removing the cable resumes the pot's **current** value with smoothing, including any movement
made while patched. No pickup/soft-takeover or retained previous-pot value is used.
Accepted response bounds and electrical ranges are in [ADR 0002](decisions/0002-electrical-interface-contract.md);
component conditioning/calibration and discrete preset quantization remain downstream work.
Startup selection follows that live source after settling; it does not give a stored/default slot
priority. If A is active, B is loading and C becomes the latest stable selection, B cannot publish:
retain A as committed and recoverable while C is prepared, allowing bounded dry during required
exclusive preparation or activation. Returning to A cancels
B without unnecessary reload. Before any valid preset, use dry; a later failure keeps the last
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
