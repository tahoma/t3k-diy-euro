# euT3K and euT3Ks Eurorack

A Seed3-based Eurorack adaptation of the TONE3000 IR/NAM pedal, developed in
[tahoma/t3k-diy-euro](https://github.com/tahoma/t3k-diy-euro).

[Shared project overview](README.md) · [Original pedal documentation](README-pedal.md)

## Project status

The Eurorack variant is in planning and R&D. The firmware, companion app and pedal hardware
sources currently implement the original pedal; the Eurorack interface and carrier are being
designed through [roadmap issue #1](https://github.com/tahoma/t3k-diy-euro/issues/1).
Build results and design sketches do not establish a working or electrically qualified module.

Seed3 is the product target. Qualified older Daisy boards may support specific experiments under
the [hardware compatibility guide](docs/eurorack/hardware-compatibility.md), with final acceptance
on the actual Seed3/carrier assembly. The
[baseline](docs/eurorack/baseline.md) records what has been verified and what remains untested.

## Intended module

The [requirements](docs/eurorack/requirements.md) and
[decision records](docs/eurorack/decisions/README.md) distinguish accepted behavior from proposals.
The main interface goals are:

- Six shared parameter pot/CV pairs in the pedal's order. The Eurorack labels are
  **GAIN, THLD, VOL** and **LOW, MID, HIGH**. THLD controls the noise-gate threshold.
  Patched parameter CV replaces the pot and unplugging returns to its current position with smoothing.
- One shared `SEL` push encoder and overriding `SEL.CV` input, with **61 supported positions**.
  Logical indices 0–60 display as 1–61; CV centers are `i / 12 V`, from 0 V = preset 1 to
  5 V = preset 61. Unpatched, turn to browse and short-push to request loading; startup restores the
  last successfully activated or explicitly confirmed manual selection. Patched CV owns selection
  even at 0 V and encoder gestures are ignored. CV unplugging keeps the committed active preset.
- True left/right processing in the stereo front end, with separate mutable DSP state, shared
  parameters/preset and linked noise gating across processing channels. LEFT/MONO normaling and
  per-channel bypass behavior have explicit contracts.
- One maintained bypass toggle, overriding gate input and **FX** indicator per audio channel.
  Patched gate HIGH requests dry bypass; LOW requests processing. Dry routing ignores the user
  parameter stages, including `VOL`. FX is lit for processing and off for dry/bypassed audio.
- Front USB-C access through the port labeled `PROG` for routine preset uploads and
  software-triggered firmware updates. Forced
  recovery may require removing the module to reach the Seed's BOOT/RESET buttons.
- Eurorack ±12 V power with locally generated digital supplies and no rack +5 V requirement.
- One firmware image for mono and stereo front-end profiles, identified at startup through the
  [analog front-end ID contract](docs/eurorack/frontend-identification.md). Standalone Dev v1
  provides both audio paths and all 16 ID settings for bench tests of the assigned profiles.

Design work advances in parallel. Build standalone Dev v1 first and check stock four-slot pedal
audio and the Seed's onboard USB-C. Follow it with Dev v2 and Processor v1, then Mono v1 and
Stereo v1. Keep the passive J1/J2/J3 mating coupon as a separate check.
[Fabrication waves](docs/eurorack/fabrication-waves.md) · [Board and stack views](docs/eurorack/board-mockups.md)

Develop one v1 each for the shared Processing PCB, Mono I/O and Stereo I/O.
These routed boards use one SMT face per PCB and through-hole mechanical
parts. [Product sourcing and fit](docs/eurorack/retail-sourcing-audit.md)
must be verified before ordering Dev v1. The display and bottom PROG assembly
remain open.
[Product layout decision](docs/eurorack/decisions/0011-single-product-v1-layouts.md)

The active panel art uses a joined lowercase cursive `eu` prefix, the pedal's solid T3K
letter faces, and Arial Narrow labels in light ink on a black field. See the [artwork reference](docs/eurorack/front-panel-sketch.md#pedal-artwork-reference).

**euT3K (8 HP Mono target)** is the initial MVP and follows the pedal's single-channel DSP
architecture. First bring up Mono audio and USB preset loading with the existing
[pedal firmware and four-slot companion app](docs/eurorack/dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware).
Then test the push encoder with the same four presets in
[#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
**euT3Ks (10 HP Stereo target)** follows after
[#4](https://github.com/tahoma/t3k-diy-euro/issues/4) qualifies its processing
profiles and any required DSP changes are complete.
Panel widths, parts, board stack, connector clearances and ergonomics still need
physical validation. [Current front-panel sketches with screw-mounted PROG](docs/eurorack/front-panel-sketch.md)
Both sketches put horizontal `PROG` at the bottom. The top row holds the
`PRESET` display and `SEL` encoder, plus `SEL.CV` on Stereo. Both layouts
put GAIN/THLD/VOL above LOW/MID/HIGH.

Below the pots, both variants place parameter CV, EQ CV, audio, and bypass in that order.
The bypass row sits immediately above PROG. `BYP` labels the Mono switch-and-gate pair.
`BYP.L` and `BYP.R` label the Stereo pairs. Octagons identify the bypass gate jacks.
Squares identify the audio jacks. The Mono audio row has `IN`, `SEL.CV`, and `OUT`.
Stereo has `IN.L`, `IN.R`, `OUT.L`, and `OUT.R`.
The labels preserve the pedal's parameter order and the existing ADC and pin assignments.
#20 validates component positions, access, and fit with the shared processing board.
Supported processing combinations and preset-switching rates also require target measurements.

## Presets and future options

[ADR 0008](docs/eurorack/decisions/0008-61-preset-push-encoder.md) accepts the 61-position push-encoder/CV
selector. Slot identities and CV centers stay fixed when slots are empty or incompatible; no CV bank
layer is required. The [selection/capacity study](docs/eurorack/preset-capacity-and-selection.md)
retains historical pot/encoder comparisons and source-backed storage examples. Supporting 61 positions
does not guarantee that every worst-case set of 61 payloads fits the inherited flash window, or that
all presets activate at the R&D sequencing rate. The current app and pedal selector still expose
four presets; their compatibility is retained.

While CV is patched, the display follows CV; no encoder gestures are queued or hidden manual
candidate updated. On unplug, seed browsing from the active preset and discard the pre-CV candidate.
With none active, stay dry with the remembered manual candidate (or display 1 without a valid saved
identity) and wait for a fresh short push. Clockwise advances one slot per detent and counterclockwise
retreats one, clamped at display 1/61 without wrapping or acceleration. Browsing never changes an
authorized request: a pushed load continues while another candidate is browsed. Pushing the already
active preset cancels any other pending load and confirms/remembers it without reloading. V1 uses
one ordinary push action at most once per physical push, with no added double/long/hold-repeat action.

The saved manual bookmark changes only after successful manual activation or explicit confirmation
of the already active preset, never from CV selection, browsing or failed/superseded requests.
Unpatched startup requests display 1 only without a valid saved identity. A valid saved identity whose
payload is unavailable is still requested, with dry fallback/error rather than a neighboring preset. Persistent storage is new work:
the pedal has no such bookmark, safe QSPI writes during execute-in-place operation remain unresolved,
and no storage location, extra IC or power allocation is selected.
[Backend decision #69](https://github.com/tahoma/t3k-diy-euro/issues/69) precedes PCB freeze #34;
[persistence implementation #70](https://github.com/tahoma/t3k-diy-euro/issues/70) blocks selector
implementation #28. Save timing and bank-update policy remain implementation work.
[Long-press cancel #71](https://github.com/tahoma/t3k-diy-euro/issues/71) and
[acceleration #72](https://github.com/tahoma/t3k-diy-euro/issues/72) are investigations blocked by
v1 acceptance #40; they do not gate v1 work.

SD expansion is [deferred beyond v1](docs/eurorack/decisions/0006-defer-sd-expansion.md). V1 uses front
USB and onboard QSPI; it has no SD socket, panel opening or SD reservation. The later
[encoder/SPI pin plan](docs/eurorack/decisions/0007-encoder-option-and-spi-pin-preference.md), as updated
by ADR 0008, assigns D3/D4/D5 to required encoder A/B/PUSH and exposes four remaining spare GPIOs to
the internal front-PCB connector. D2/D1/D6/D25 favor SPI3 clock/MISO/MOSI/software-CS without
selecting a SPI device, peripheral or power supply. Optional local R&D access is unpopulated header/test pads if space permits.
Later SD-over-SPI needs its own backend and qualification; native SDMMC would need pin reallocation.

MIDI need not ship in v1. The accepted provision reserves an internal RX-only UART connection for
later development, plus six parameter-CV and two bypass-gate presence inputs/inter-board connections
for possible future front ends. Those eight flags remain reserved and ignored in v1. PRESET CV
presence on D26 is separately required for encoder/CV ownership, including patched 0 V; its detector
and hardware qualification remain to be implemented. Receiver circuitry, the other sensing circuits,
MIDI arbitration and MIDI firmware remain future work.
See the [MIDI evaluation](docs/eurorack/midi-evaluation.md) and
[interface contract](docs/eurorack/interfaces.md).

## Documentation map

| Document                                                                  | Purpose                                                                                                                |
| ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| [Requirements](docs/eurorack/requirements.md)                             | Accepted product intent and remaining decisions.                                                                       |
| [Architecture](docs/eurorack/architecture.md)                             | Inherited behavior, subsystem boundaries and feasibility gates.                                                        |
| [Interfaces](docs/eurorack/interfaces.md)                                 | Electrical/control contracts and frozen v1 resource allocation.                                                        |
| [Inter-board interface draft](docs/eurorack/dev-v1-board-interface.md)    | Shared processor, I/O board responsibilities, pinout and trial connector spacing.                                      |
| [KiCad projects](hardware/eurorack/README.md)                             | Standalone Dev v1, processor-mated Dev v2, shared Processor, Mono v1 and Stereo v1.                                    |
| [Dev v1 layout and fabrication review](docs/eurorack/dev-v1-placement.md) | Current standalone board, assembly and routing views, fab checks, BOM and bring-up links.                              |
| [Sourcing audit](docs/eurorack/retail-sourcing-audit.md)                  | Fitted parts, alternatives and purchasing holds across all five boards.                                                |
| [V1 design BOM and cost model](docs/eurorack/v1-design-bom.md)            | Fitted counts, selected unit prices and bare PCB quote inputs.                                                         |
| [Decisions](docs/eurorack/decisions/README.md)                            | Accepted choices, proposals, evidence and consequences.                                                                |
| [Roadmap](docs/eurorack/roadmap.md)                                       | Issue scopes, status snapshots and dependencies; coordinated in [#1](https://github.com/tahoma/t3k-diy-euro/issues/1). |
| [Front-panel studies](docs/eurorack/front-panel-sketch.md)                | Editable concepts, assumed envelopes and unresolved fit/access questions.                                              |
| [Component datasheets](docs/eurorack/component-datasheets.md)             | Datasheets and mechanical drawings for finalized and candidate parts.                                                  |
| [Front-end identification](docs/eurorack/frontend-identification.md)      | Fixed analog ID bands and profile assignments.                                                                         |
| [Selector/capacity study](docs/eurorack/preset-capacity-and-selection.md) | Accepted 61-position selector, historical comparisons and source-backed storage calculations.                          |
| [Hardware compatibility](docs/eurorack/hardware-compatibility.md)         | Qualified R&D boards and limits of legacy-hardware evidence.                                                           |
| [Development procedures](docs/development.md)                             | Component build/verification procedures and upstream sync workflow.                                                    |
| [Baseline](docs/eurorack/baseline.md)                                     | Recorded build/tool checks and inherited findings.                                                                     |

## Working on this variant

Read [AGENTS.md](AGENTS.md), the assigned issue and its blockers before making changes. Keep accepted
contracts separate from proposals, update the owning documentation with interface changes, and
report the source/hardware revision and checks actually performed.

We also use these designs to develop [reusable Eurorack design skills](docs/eurorack/agent-skills.md).
Start with front-panel fit, jack behavior, parts sourcing and BOM review,
[KiCad layout verification](docs/eurorack/agent-skills.md#kicad-layout-and-verification),
[DIY assembly and serviceability](docs/eurorack/agent-skills.md#diy-assembly-and-serviceability),
[power architecture and protection](docs/eurorack/agent-skills.md#power-architecture-and-protection)
or [analog audio interfaces](docs/eurorack/agent-skills.md#analog-audio-interfaces). The guide pairs
each T3K example with a different design to test the method.

Use the [development procedures](docs/development.md) for builds. Existing build/flash instructions
in the [pedal README](README-pedal.md) describe that implementation; they do not turn the original
pedal PCB or firmware into a Eurorack-compatible design. Hardware source changes belong in KiCad
and other native design assets, with derived outputs regenerated through the documented tools.

This variant builds on the original TONE3000 × Daisy DIY Pedal. Shared source, dependency and
license information is in the [project overview](README.md); see [LICENSE](LICENSE).
