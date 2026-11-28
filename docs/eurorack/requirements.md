# Eurorack variant requirements

This fork is planning a Seed3-based Eurorack version of the TONE3000 IR/NAM pedal.
The requirements below distinguish the user's accepted product intent from decisions still to be
made. The [roadmap](roadmap.md) assigns bounded work and dependencies; its issue links own execution.
The current sources still implement the original pedal unless an implementation issue says otherwise.

## Accepted requirements

| ID | Requirement | Required outcome |
| --- | --- | --- |
| UX-01 | Shared parameter control | INPUT GAIN, OUTPUT, BASS, MID, TREBLE, and GATE each have a pot and overriding CV jack. The six controls are shared across the stereo pair. |
| UX-02 | Shared preset selection | Replace the four-position rotary selector with one shared pot/CV pair. There are seven shared pot/CV pairs in total; independent per-channel control sets are outside the initial scope. |
| UX-03 | True stereo audio | Expose two inputs and two outputs carrying real left/right signals. Maintain independent mutable channel state; do not silently downmix or duplicate the left input to satisfy a processing budget. |
| UX-04 | Paired bypass control | Provide one toggle, LED indication, and overriding trigger input path for each audio channel. Resolve event/priority semantics before implementation. |
| UX-05 | Front USB and recovery | Extend the on-Seed USB-C connection to the front panel for preset access. Firmware update/recovery must not require disassembling the rack. |
| UX-06 | Numeric preset indication | Replace the four preset LEDs with an indication suitable for the larger preset range. The proposed multi-digit segment display is a candidate, not a selected part or interface. |
| UX-07 | Larger preset library | Support more than the pedal's four user-selectable slots, with a finite supported count `N` justified by selection stability, indication, storage, and processing profiles. |
| UX-08 | Optional front SD | Investigate a front-accessible SD loading path. This requires a new carrier/socket interface; the Seed3's controller capability is not an existing on-Seed socket. The core module must have a defined USB/QSPI path without optional SD. |
| UX-09 | Eurorack power | Replace the pedal power interface with an appropriate rack connector, protection, regulation, grounding, and published current/thermal budget. |
| UX-10 | Seed3 product target | Final electrical/mechanical acceptance uses Seed3 on the new carrier. Qualified older Seed hardware may supply explicitly identified R&D evidence without changing the target. |

The minimum accepted control inventory is seven shared pots, seven CV inputs, four audio jacks,
and two bypass trigger jacks, plus two bypass toggles/LEDs, preset indication, and front USB.
That is thirteen signal-input/output jacks before optional SD and recovery hardware. Panel width,
depth, hand/patch access, board stack, and connector placement are not yet selected.

## Decisions to settle

| Decision | Questions the issue must answer | Workstream key |
| --- | --- | --- |
| Pot/CV override contract | Define unpatched/patched behavior and pot role. Replacement is the requested behavior; any proposed sum/offset/attenuator mode needs an explicit decision, not a silent reinterpretation. | `ux-contract` |
| Control transfer functions | Nominal and accepted CV range/polarity, physical pot range/taper, scaling, bandwidth, clipping/saturation, calibration, and unpowered/fault behavior for each pair. | `electrical-contract` |
| Preset selection | Supported `N`, slot numbering, quantization/hysteresis/dwell, empty slots, endpoints, fast CV movement, request coalescing, and requested-versus-active indication. | `ux-contract`, `preset-contract` |
| Bypass truth table | Trigger edge versus sustained gate, switch and jack priority, insertion/removal, power-up, simultaneous changes, per-channel behavior, and transition policy. | `ux-contract` |
| Stereo audio behavior | Left/right jack normaling, unplugged behavior, shared-control application, bypass routing, and calibration/headroom. | `ux-contract`, `electrical-contract` |
| Supported processing | Measure allowed stereo NAM/IR combinations, state placement, timing/memory margins, and transition costs. Change product scope only through a recorded decision if a desired combination does not fit. | `dsp-feasibility` |
| Display | Meaning of the suggested “eight-segment” display, digit count, readability, loading/error states, technology, interface, refresh/noise, pin and power cost. | `display-choice` |
| Optional SD | Include, reserve for, or defer SD; select socket/front access, bus/mode, card/filesystem policy, removal/error behavior, and its relationship to the preset catalog. | `sd-choice` |
| Physical and power envelope | HP/depth/stack, power connector and rails, whether rack +5 V is required, current/inrush/thermal budgets, mounting and recovery access. | `panel`, `power` |

The initial target is a stereo pair with shared controls and selection. Dual-mono operation may be
considered as a later mode if it preserves the accepted interface and has a separate behavior and
resource contract; it is not a reason to add two full control sets to the first module.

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
- Keep optional SD implementation out of the core critical path after its pin/connector implications
  have been decided. USB/QSPI acceptance must not depend on a card being present.
- Preserve and disposition the inherited [baseline findings](baseline.md); new work must not hide
  metadata disagreements, ERC exclusions, or schematic/PCB inconsistencies.

## Reference scope

Reference material informs the interface decisions; it does not select this module's ranges or parts.
The [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
contains raw-I/O limits and application examples. The official
[Seed3 Eurorack Dev Kit](https://docs.daisy.audio/product/Seed3-Euro-Dev-Kit/) provides a carrier-design
reference with conditioned stereo/control interfaces and an onboard microSD reader; it is not the
carrier being designed here. [Doepfer's A-100 technical details](https://www.doepfer.de/a100_man/a100t_e.htm)
describe its rack power and differing audio/CV/trigger conventions, rather than one universal CV range.
Sources were checked during planning on 2026-11-28; record the exact revision used for circuit decisions.
