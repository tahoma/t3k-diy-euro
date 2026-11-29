# Design decision records

Accepted user requirements live in [requirements](../requirements.md), including six shared
parameter pot/CV pairs, a shared push-encoder/PRESET-CV selector, true left/right stereo, and two
bypass paths. They do not require an invented architecture decision record to become valid product
requirements.

## Current records

| Record | Status | Binding scope |
| --- | --- | --- |
| [0001 — Stereo control and audio behavior contract](0001-stereo-ux-contract.md) | Accepted | Per-channel held-gate priority; LEFT/MONO input normaling; separate EQ/NAM/convolver histories with a linked noise gate across processing channels; parameter-independent dry bypass; six parameter CV replacement/current-pot returns; PRESET pot behavior superseded by ADR 0008; dry initial fallback, last-working-preset retention and coherent publication of the latest stable request; LEDs lit while processing and bounded temporary dry preparation/handoff with recovery. |
| [0002 — Electrical and control interface contract](0002-electrical-interface-contract.md) | Accepted design targets; downstream allocations identified | Mixed bipolar EQ/unipolar other CV, retained musical laws, 10/20 ms parameter settling, 1 ms bypass gates/2 ms onset, voltage/loading/fault and dry-audio quality targets, +/-12 V power without rack +5 V, and a 16-step/s preset-sequencing R&D objective. |
| [0003 — Front USB updates and service recovery](0003-front-usb-updates-and-service-recovery.md) | Accepted | Routine preset/software-triggered updates work while mounted; forced recovery may require module removal. Front REC/BOOT/RESET and a recovery role for PRESET push remain optional; ADR 0008 now requires push-encoder hardware. Bank maintenance uploads interrupt audio and remain distinct from live CV preset selection. |
| [0004 — Internal UART reservation for future MIDI](0004-midi-expansion-reservation.md) | Accepted reservation; MIDI operation deferred | First-carrier RX-only internal connection on USART1/PB7, digital power and connector/conditioning space; no v1 MIDI firmware, front TRS jack, TX or additional USB port. |
| [0005 — Seed3 resource allocation](0005-seed3-resource-allocation.md) | Frozen for v1 design in #5 | Complete before/after header map, six hardware-normalled parameters, PRESET CV and a startup-latched analog front-end ID with a [fixed sixteen-code map](../frontend-identification.md), display resources and timing/DMA budgets. ADR 0008 makes encoder A/B/push and PRESET presence required: 18 required, 9 reserved and 4 spare GPIOs, including A10/D25. The other eight presence inputs remain future reservations. Received-module and assembled-carrier verification are tracked in #80 and #81. |
| [0006 — Defer SD expansion beyond v1](0006-defer-sd-expansion.md) | Accepted v1 deferral; SD pins/routes released | V1 uses front USB/QSPI and excludes an SD socket/footprint, panel/card-access volume, media supply allowance, inter-board contacts/routes and SD filesystem/backend. Release D1–D6 and D25; a later SD version may require a processing-board/connector revision and fresh electrical qualification. Future SD work stays outside v1 acceptance. |
| [0007 — Encoder option and SPI pin preference](0007-encoder-option-and-spi-pin-preference.md) | Accepted internal GPIO exposure/SPI preference; conditional encoder scope superseded by ADR 0008 | ADR 0008 promotes D3/D4/D5 encoder A/B/push from reserved to required. D2/D1/D6/D25 remain functionally spare, preferred for SPI3 clock/MISO/MOSI/software CS, and require four `EXP_GPIO_*` contacts/routes plus nearby DGND on the internal processor-to-front-PCB connection. Optional local test pads or a default-DNP 2 x 3 R&D header carry four signals/two DGND and no power if fit/routing review permits. No SPI device/peripheral or power allocation; six parameter pot/CV paths and SD deferral remain in force. |
| [0008 — 61 presets, push encoder and semitone CV](0008-61-preset-push-encoder.md) | Accepted v1 hardware, catalog/CV map and manual behavior; engineering qualification pending | Stable logical 0–60/display 1–61, CV centers `i/12 V`, no rescaled holes/CV bank; required encoder D3/D4/D5 and zero-safe PRESET presence D26 retain all eight ADC paths. Turn one slot/detent to browse, clamp ends without acceleration; ordinary push confirms once, loading a candidate or remembering an already-active preset without reload. Unpatched startup restores the successful manual identity, or display 1 without a valid saved identity. Patched CV ignores encoder input without replay. Unplug keeps/seeds the committed active slot; with none active, remain dry, seed remembered manual/1 and await a fresh push. Only successful manual confirmations update memory. [#69](https://github.com/tahoma/t3k-diy-euro/issues/69)/[#70](https://github.com/tahoma/t3k-diy-euro/issues/70) own persistence; debounce/display/calibration/loading qualification remain open. No v1 double-click/long-press/hold-repeat; optional long-press-cancel [#71](https://github.com/tahoma/t3k-diy-euro/issues/71) and acceleration [#72](https://github.com/tahoma/t3k-diy-euro/issues/72) studies are blocked by #40 and do not gate v1. Slot count is not a payload-capacity or sequencing guarantee. |

ADRs 0001–0004 record accepted behavior, electrical design targets, service access and the future MIDI
hardware reservation. ADR 0006 defers SD beyond v1 and releases its pin/route reservations. ADR 0007
preserves four functionally spare GPIOs with required internal inter-board exposure and preferred
SPI roles. ADR 0008 adopts the push encoder and 61-slot semitone CV map, superseding the PRESET-pot,
conditional-encoder and all-presence-deferred portions of the earlier records. Six parameter pot/CV
paths remain unchanged. The [reference audit](../seed3-reference-audit.md) records the circuit evidence
used for ADR 0002.

Persistence guarantees and implementation, physical validation, component-dependent thresholds/calibration,
measured preset-handoff bounds, safe publication, payload capacity and processing profiles, display
technology, later SD implementation and final pin/power/panel design remain work in the
[roadmap](../roadmap.md).

## Record a decision

Use [the template](template.md) for a decision that changes an implementation contract. Create a
short `NNNN-descriptive-name.md` file, link its owning GitHub issue, and clearly mark it proposed,
accepted, superseded, or rejected. A proposal does not assign a pin or change product scope.

A useful record states the problem and constraints, alternatives, evidence/revisions and known
uncertainties, the decision and rationale, consequences/tradeoffs, and the acceptance/documents it
changes. Include measurable evidence for electrical or performance choices. Preserve superseded
records and link their replacements so later sessions can understand why the contract changed.

When a decision is accepted, update the affected requirements/interfaces/architecture and issue
acceptance criteria together. Keep moving execution order in the roadmap and native GitHub blocker
relationships, rather than encoding a schedule into every decision or work item.
