# Interface contract scaffold

The accepted product inventory is in [requirements](requirements.md). This scaffold separates verified
pedal assignments from **unassigned future interfaces**. `TBD` means the corresponding decision issue
must provide a value and evidence before dependent design work treats it as fixed. Pin/resource
allocation is not complete; no peripheral group below is reserved merely by appearing in this document.

## Accepted source behavior

The following behavior is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md), independently
of the eventual pin assignments and electrical implementation.

| LEFT/MONO jack | RIGHT jack | Left channel input source | Right channel input source |
| --- | --- | --- | --- |
| Unpatched | Unpatched | Silence | Silence |
| Patched | Unpatched | LEFT/MONO | LEFT/MONO |
| Unpatched | Patched | Silence | RIGHT |
| Patched | Patched | LEFT/MONO | RIGHT |

LEFT/MONO normaling supplies two separate DSP channels. It does not permit copying one processed
output in place of maintaining independent left/right state and bypass paths. The jack-detection
or normaling circuit is not selected by this table. Silence describes input excitation only;
the table does not require zero output samples or clearing processing histories/tails.

For all seven pot/CV pairs, a patched CV replaces the pot and the pot is ignored. Unplugging
returns to the current pot value with smoothing, including movement while patched. No pickup,
soft-takeover or retained-pot latch is used. Electrical transfer functions and smoothing
timing remain specification work.

Dry bypass takes the corresponding selected input source and skips INPUT GAIN, noise gate,
EQ, NAM, IR and OUTPUT pot/CV processing. Processed OUTPUT at zero must not mute bypass.
Fixed analog/calibration unity and headroom remain work in
[#6](https://github.com/tahoma/t3k-diy-pedal/issues/6). Each channel's LED is lit while processing
and off while dry/bypassed, including initial fallback and temporary dry handoff. Silence from
the noise gate or OUTPUT at zero does not turn a processing LED off.

The noise gate uses a common decision/gain envelope across channels currently processing.
Exclude bypassed channels from the detector and leave their dry audio ungated. The linked
detector/gain control is an explicit
shared-control exception; EQ/NAM/convolver histories remain separate. Its detector/gain law and
timing still need implementation specifications and verification.

## Accepted preset lifecycle

- Startup follows the live preset pot/CV after settling. Until the first valid preset is ready,
  route the parameter-independent dry path; a later failed load retains the last working preset
  and reports an error.
- The latest stable request wins. With A active, B loading and C newly selected, B cannot publish;
  keep A committed and recoverable while preparing C. Returning to A cancels B without unnecessary
  reload. Required exclusive preparation may temporarily route dry.
- Keep each channel's bypass commands effective during loading. Publish the shared preset
  coherently to both channels without merging their mutable DSP histories.
- Prefer continuing the active preset's processing where safe. Required exclusive preparation or
  activation may use bounded temporary dry routing rather than intentional silence, then publish
  the latest candidate or restore the prior good preset on failure. Apply the same dry path and
  failure/latest-request rules; do not assume memory for two engines. Safe synchronization and
  measured handoff bounds belong to
  [#27](https://github.com/tahoma/t3k-diy-pedal/issues/27); copying the pedal's fixed delay is not
  an accepted synchronization mechanism.

Numeric settling/stability and transition bounds, storage validation and safe publication mechanics
remain implementation/specification work. The lifecycle and routing choices above are accepted
in [ADR 0001](decisions/0001-stereo-ux-contract.md).

## Pin namespaces and current controls

`T3kPedal::Knob` is an ADC-array index; `seed::A*` is an analog alias; `seed::D*` is a logical Daisy
GPIO; a Seed header number is a physical connector position. They are different namespaces.
The following mapping is verified in current [`t3k_pedal.h`](../../t3k_pedal.h),
[`kKnobPins`](../../t3k_pedal.cpp), and pinned [`daisy_seed.h`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/daisy_seed.h).

| Parameter | Current ADC index | Analog / logical pin | Physical header | Current net | Future assignment |
| --- | --- | --- | --- | --- | --- |
| INPUT GAIN | 0 | A0 / D15 | 22 | `/INPUT_VOL` | TBD: shared pot/CV pair |
| OUTPUT | 1 | A1 / D16 | 23 | `/OUTPUT_VOL` | TBD: shared pot/CV pair |
| BASS | 2 | A2 / D17 | 24 | `/BASS` | TBD: shared pot/CV pair |
| MID | 3 | A3 / D18 | 25 | `/MID` | TBD: shared pot/CV pair |
| TREBLE | 4 | A4 / D19 | 26 | `/TREBLE` | TBD: shared pot/CV pair |
| GATE | 5 | A5 / D20 | 27 | `/NOISE_GATE` | TBD: shared pot/CV pair |
| PRESET | None: digital rotary today | None assigned | None assigned | Four rotary nets | TBD: seventh shared pot/CV pair; do not infer a physical pin from this ordinal |

| Current function | Logical pins | Physical header positions | Planning consequence |
| --- | --- | --- | --- |
| Rotary positions 1–4 | D1, D2, D3, D4 | 2, 3, 4, 5 | Removed selector may release these pins; current net order is mirrored in firmware. |
| Footswitch | D23 | 30 | Replaced by two bypass paths; future pin assignments TBD. |
| Preset LEDs 1–4 | D24, D25, D26, D27 | 31, 32, 33, 34 | Replacement display can release pins, but has its own power/interface needs. |
| Status LED | D28 | 35 | Two channel indications required; exact reuse TBD. |
| Codec audio | Dedicated audio IN1/IN2 and OUT1/OUT2 | 16/17 and 18/19 | These are audio pins, not ADC-array channels; final carrier paths/calibration TBD. |

Seed3 has twelve direct ADC inputs. Seven normalized, normalled override paths could use seven ADC
channels. Independently sampling all seven pots and all seven CVs would require fourteen channels,
exceeding that direct-input pool and needing an explicitly budgeted alternative. This is a resource
comparison, not adoption of a particular switched-jack, multiplexer, or detector circuit.
See [Seed3 specifications](https://docs.daisy.audio/hardware/Seed3/) and the `pin-budget` workstream.

## Peripheral and physical resource ledger

| Interface | Verified starting point | Required decision / future assignment |
| --- | --- | --- |
| Shared analog control | Six current A0–A5 reads; ADC/GPIO share pins. | Seven channel assignments, input/settling bandwidth, calibration, filtering, and any jack-detect resources: TBD. |
| Optional SDMMC | Pinned libDaisy uses logical D1–D6; only D1–D4 overlap the old rotary. D5 is PD2 and D6 is PC12. | SD inclusion, width/clock/socket, pin conflicts and signal integrity: TBD. Reconcile exact signal-to-pin mapping with board schematic before layout. |
| Preset display | Current indicator is four LEDs. | Technology, digits, bus, addressing/chip-select, scan/refresh timing, GPIO and current budget: TBD. |
| Bypass L/R | One current switch and LED. | Two conditioned gate inputs and two toggles/LEDs. Held-gate source priority is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md); pins, polarity, thresholds, timing and source-detection/normaling resources: TBD. |
| Front USB-C | Extend the existing on-Seed device port. | Cable/connector mounting, data continuity, shield/ground, VBUS power interaction, and accessible recovery: TBD. Do not reserve unrelated GPIO/USB peripheral pins without a reason. |
| Front SD | The Seed3 provides an SD interface, not the proposed front socket. | New carrier socket/access, power/protection, detection policy and routing: TBD if included. |
| Rack power | New carrier must replace the pedal input. | Connector/polarity, rails, rack +5 V dependency, regulation/protection/current/inrush/heat and USB interaction: TBD. |
| Panel | Seven shared pots, thirteen signal jacks, two toggles/LEDs, indication and USB; SD optional. | HP, depth, component/plug clearance, stack, mounting, cable paths and recovery access: TBD. |

**Source discrepancy to resolve:** in Seed3 datasheet v2.1.0 printed page 33, the SDMMC trace-length
table reverses the DATA0–DATA3 physical-pin associations relative to Figure 5.1 on that same page.
Figure 5.1 and pinned [`sdmmc.h`](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/per/sdmmc.h) agree on PC8/9/10/11 as
DATA0/1/2/3 (logical D4/3/2/1, physical 5/4/3/2). Do not copy the conflicting table into a netlist;
check the actual Seed3 schematic/pinout and record the resolved mapping and trace-length evidence.

## Signal and behavior budgets to complete

| Interface | Nominal musical range / mapping | Allowed design envelope and performance | Fault / unplugged / unpowered behavior |
| --- | --- | --- | --- |
| Six parameter CVs and pots | Accepted CV replacement with the pot ignored while patched. TBD per parameter: polarity and volts→normalized→gain/dB/threshold mapping. | TBD: input impedance, accuracy, smoothing/filter bandwidth, ADC settling and clamp margins. | Unplugging returns to the current pot with smoothing and no pickup. TBD: over/undervoltage, insertion transients, saturation and no back-powering. |
| Preset CV/pot | Accepted replacement/current-pot-return and live-source startup after settling. TBD: finite `N`, human slot numbering, endpoints, quantization and hysteresis/dwell. | Latest stable request wins; superseded loads cannot publish. Avoid redundant reload when returning to a still-ready active preset; allow necessary rollback/restoration. TBD: smoothing/stability, load/status latency and safe coherent publication. | Initial no-valid-preset route is dry; later failure keeps/restores the last working preset and reports error. Define validation/detection for invalid/empty slots and missing storage. |
| Audio L/R | Input source normaling is accepted above. TBD: nominal Vpp/Vrms, gain and dBu↔dBFS calibration. | TBD: maximum input/output, impedance, clipping, noise, bandwidth and channel isolation. | Unpatched source cases are accepted above. TBD: output load, overload and power transitions. |
| Dry bypass | Accepted: skip INPUT GAIN, noise gate, EQ, NAM, IR and OUTPUT pot/CV; use the selected input source for that channel. | TBD in #6: fixed analog/calibration transfer, unity and headroom. Temporary dry handoff is allowed; #27 must define safe synchronization and measured bounds. | Use dry before the first valid preset; preserve the prior good preset on later failure. LED is off for any dry route; OUTPUT at zero must not mute bypass. |
| Bypass L/R | Accepted maintained-gate override: unpatched follows the toggle; patched high requests BYPASS and patched low requests PROCESS. The toggle is ignored while patched; removal restores its current position. | TBD: electrical thresholds/hysteresis, minimum useful high/low duration, latency/debounce and pop/click bounds. | Accepted priority applies to valid source/level changes, including already-high startup/insertion. Electrical insertion transients, pre-valid-input fallback, invalid signals and loss of power: TBD. |
| Rack and USB power | Rack convention informs connector design; exact rail use TBD. | TBD: rail tolerances, worst-case/idle current, inrush, regulation noise and thermal limits. | TBD: reversal, missing rails, USB-only/rack-only/both and safe recovery. |

Bypass gate behavior is a level-controlled source selection, not an edge-latched toggle. A short
pulse bypasses only while high. Left and right resolve their gate/toggle inputs independently.
In particular, a patched 0 V/low input is an external PROCESS command; it cannot be treated as
an unplugged jack merely because the voltage is low. The circuit must realize that precedence
through an explicitly selected source-detection or normaling design. See
[ADR 0001](decisions/0001-stereo-ux-contract.md) for the accepted table; electrical limits and timing
remain work in [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) and
[#18](https://github.com/tahoma/t3k-diy-pedal/issues/18).

Raw Seed ADC signals use the board's 0–3.3 V domain; rack-level signals require a designed interface.
Nominal examples such as bipolar audio, unipolar envelopes, and gates are not one universal “Eurorack
CV standard.” Use [Doepfer's signal/power conventions](https://www.doepfer.de/a100_man/a100t_e.htm)
and the [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
as evidence, then record this module's chosen limits. Sources were checked on 2026-11-28; recheck
revisions and relevant errata before committing component values or board routing.
