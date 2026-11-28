# Interface contract scaffold

The accepted product inventory is in [requirements](requirements.md). This scaffold separates verified
pedal assignments from **unassigned future interfaces**. `TBD` means the corresponding decision issue
must provide a value and evidence before dependent design work treats it as fixed. Pin/resource
allocation is not complete; no peripheral group below is reserved merely by appearing in this document.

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
| Bypass L/R | One current switch and LED. | Two conditioned trigger inputs, two toggles/LEDs, event priority, polarity, thresholds and any expansion: TBD. |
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
| Six parameter CVs and pots | TBD per parameter: polarity, volts→normalized→gain/dB/threshold, pot role while patched. | TBD: input impedance, accuracy, filter/bandwidth, ADC settling, clamp margins. | TBD: over/undervoltage, cable insertion, saturation and no back-powering. |
| Preset CV/pot | TBD: finite `N`, human slot numbering, endpoints, quantization, hysteresis/dwell. | TBD: noise/stability, request rate/coalescing, load/status latency. | TBD: invalid/empty slot, rapid CV, missing storage and failed load. |
| Audio L/R | TBD: nominal Vpp/Vrms, normaling, gain and dBu↔dBFS calibration. | TBD: maximum input/output, impedance, clipping, noise, bandwidth and channel isolation. | TBD: unplugged input/output load, overload and power transitions. |
| Bypass L/R | TBD: edge trigger or maintained gate; switch/jack priority truth table. | TBD: threshold/hysteresis, pulse width, latency/debounce and pop/click bounds. | TBD: cable insert/remove, startup, simultaneous events, invalid signal and loss of power. |
| Rack and USB power | Rack convention informs connector design; exact rail use TBD. | TBD: rail tolerances, worst-case/idle current, inrush, regulation noise and thermal limits. | TBD: reversal, missing rails, USB-only/rack-only/both and safe recovery. |

Raw Seed ADC signals use the board's 0–3.3 V domain; rack-level signals require a designed interface.
Nominal examples such as bipolar audio, unipolar envelopes, and gates are not one universal “Eurorack
CV standard.” Use [Doepfer's signal/power conventions](https://www.doepfer.de/a100_man/a100t_e.htm)
and the [Seed3 datasheet v2.1.0](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
as evidence, then record this module's chosen limits. Sources were checked on 2026-11-28; recheck
revisions and relevant errata before committing component values or board routing.
