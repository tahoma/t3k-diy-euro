# Eurorack roadmap

The [roadmap issue](https://github.com/tahoma/t3k-diy-euro/issues/1) tracks **81 bounded work items** across the Eurorack projects. Each is a native sub-issue of that roadmap; prerequisites are stored as native GitHub **blocked by / blocking** relationships and mirrored below. Native issue status and state are authoritative for progress. Every new issue must also be added to the roadmap issue's description and this index; native relationships do not replace the description entry. Keep this index and the native links consistent when dependencies change.

Read [requirements](requirements.md), [architecture](architecture.md), [interfaces](interfaces.md), [hardware compatibility](hardware-compatibility.md), [development procedures](../development.md), and [AGENTS.md](../../AGENTS.md) before starting related work. The original pedal remains the implemented baseline; planning does not claim the Eurorack hardware exists.

## Status maintenance

Each Status cell links to its issue and mirrors that issue's
[native GitHub status](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses).
The link opens the current issue; the displayed table text is a snapshot, not a live embedded field.
Use these seven values: **Backlog / Todo / In progress / In review / Done / Not planned / Duplicate**.

- Backlog is unselected work; Todo is deliberately queued. Blockers remain in their own column and
  do not automatically promote an issue to Todo. Use In progress when work starts and In review
  when the corresponding PR is ready for review.
- Done requires satisfied acceptance criteria and closure as completed. Use Not planned for work
  deliberately declined, and Duplicate only with the original issue identified through GitHub's
  duplicate relationship. A merged partial change does not make the whole issue Done.
- Immediately update the affected rows in **both #1's description and this file** when creating,
  starting, opening/readying a PR, handing off, completing/merging, reopening, deferring or marking an
  issue duplicate. Fetch current native values first, including automatic changes caused by
  assignment or linked PRs; preserve other contributors' changes and verify published edits.
  Hardware-blocked acceptance remains open even if preliminary work has been committed.

If a connector omits native status, use the raw REST API. Replace `NUMBER` with the issue number:

```sh
gh api -H 'X-GitHub-Api-Version: 2026-03-10' \
  repos/tahoma/t3k-diy-euro/issues/NUMBER \
  --jq '{state, state_reason, status}'

gh api --method PATCH -H 'X-GitHub-Api-Version: 2026-03-10' \
  repos/tahoma/t3k-diy-euro/issues/NUMBER -f status='In progress'
```

Read the issue back after a status write. GitHub statuses are currently a public preview, and
unsupported repositories can ignore the REST `status` parameter. If a native status is absent or
unavailable, report that explicitly and use documented work, PR and closure evidence for any manual
snapshot; do not guess In progress or In review from open/closed state. See the
[update API](https://docs.github.com/en/rest/issues/issues#update-an-issue) for status/state consistency
and the required `duplicate_issue_id` when choosing Duplicate.

## Starting work

The initial UX contract from [#2](https://github.com/tahoma/t3k-diy-euro/issues/2) is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md). It defines shared pot/CV replacement, LEFT/MONO input normaling, paired gate-controlled bypass, parameter-independent dry routing, processing-lit LEDs, linked noise gating, and live/latest-stable preset selection with dry fallback and retained-active failure behavior. The record assigns remaining electrical, catalog, display, and measured transition decisions to their owners.

The electrical contract from [#6](https://github.com/tahoma/t3k-diy-euro/issues/6) is accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md). It sets voltage/musical ranges, 10/20 ms control response, fast sequencer-driven bypass gates, audio/load/fault/quality targets and +/-12 V power without rack +5 V. Preset sequencing at 16 steps/s is an R&D objective for #4/#27/#28; supported rates and dry/dwell budgets need measurements. The [reference audit](seed3-reference-audit.md) records the Dev Kit circuit evidence, and the kit is a candidate R&D carrier in #3.

[ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) requires routine front-USB
updates while mounted and permits module removal for forced recovery. Front REC/service gestures are optional; the PRESET push is required for selection under ADR 0008
and has no REC role. #21/#20 implement and verify that service boundary.

The independent starting points also include [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) Qualify an available Daisy board and carrier for R&D; [#10](https://github.com/tahoma/t3k-diy-euro/issues/10) Make the verified component builds reproducible from a clean checkout; [#11](https://github.com/tahoma/t3k-diy-euro/issues/11) Align native NAM conversion with the documented container metadata policy; [#12](https://github.com/tahoma/t3k-diy-euro/issues/12) Resolve the companion app's recorded dependency advisories; [#13](https://github.com/tahoma/t3k-diy-euro/issues/13) Make firmware releases and app delivery explicitly target the Eurorack fork. An existing Daisy Patch is available for early prototypes once #3 qualifies its board and carrier. `dfu-util` 0.11 is installed.

Each issue has one coherent outcome, scoped acceptance criteria, source entry points and explicit boundaries. If its implementation grows beyond that outcome, create linked sub-issues and retain the original contract rather than expanding it into an unrelated refactor.

## Development fixtures

Dev v1 combines the Seed3 processor and the Mono/Stereo I/O circuits on a single bench PCB. Use the
Seed's USB-C port for the stock four-slot baseline before adding encoder firmware in [#95](https://github.com/tahoma/t3k-diy-euro/issues/95).
Develop one v1 each for shared Processing, euT3K Mono and euT3Ks Stereo in parallel.
Under [#35](https://github.com/tahoma/t3k-diy-euro/issues/35), review the wider layouts with one SMT assembly face per PCB for fit,
routing and hand assembly. Product BOM changes require owner review.
[Product layout decision](decisions/0011-single-product-v1-layouts.md)

The J1/J2/J3 coupon gives the product stack its own early connector check. Dev v2 is the later
processor-mated bench fixture. Use its existing mated I/O draft as the starting point.

| Issue                                                     | Status                                                           | Issue title and outcome                                                                                                                                                                                       | Blocked by                                                                                                                                                                                                                               |
| --------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [#108](https://github.com/tahoma/t3k-diy-euro/issues/108) | [In review](https://github.com/tahoma/t3k-diy-euro/issues/108)   | [Design the standalone Dev v1 bench board](https://github.com/tahoma/t3k-diy-euro/issues/108). Capture, place and route a single-board Dev v1 with staged bench isolation and a reviewed fabrication package. | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                                                                                             |
| [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/109)     | [Assemble and bring up the standalone Dev v1 bench board](https://github.com/tahoma/t3k-diy-euro/issues/109). Assemble Dev v1 and capture staged first-power, stock audio/USB and subsystem bench evidence.   | [#108](https://github.com/tahoma/t3k-diy-euro/issues/108)                                                                                                                                                                                |
| [#110](https://github.com/tahoma/t3k-diy-euro/issues/110) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/110)     | [Design an early J1/J2 mating coupon](https://github.com/tahoma/t3k-diy-euro/issues/110). Design a simple two-board coupon for the candidate through-hole J1/J2 hardware, mounting datums and mating checks.  | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                                                                                                                                                    |
| [#111](https://github.com/tahoma/t3k-diy-euro/issues/111) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/111)     | [Build and check the J1/J2 mating coupon](https://github.com/tahoma/t3k-diy-euro/issues/111). Verify mating, pin mapping, mounting clearance and power-contact behavior on the assembled coupon.              | [#110](https://github.com/tahoma/t3k-diy-euro/issues/110)                                                                                                                                                                                |
| [#112](https://github.com/tahoma/t3k-diy-euro/issues/112) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/112) | [Design the processor-mated Dev v2 bench fixture](https://github.com/tahoma/t3k-diy-euro/issues/112). Review a two-board Dev v2 and shared Processing package from the approved stack and coupon drawings.    | [#35](https://github.com/tahoma/t3k-diy-euro/issues/35), [#110](https://github.com/tahoma/t3k-diy-euro/issues/110)                                                                                                                       |
| [#128](https://github.com/tahoma/t3k-diy-euro/issues/128) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/128)     | [Build and qualify the Dev v2 and Processor v1 bench pair](https://github.com/tahoma/t3k-diy-euro/issues/128). Assemble and measure the first mated Processing and bench I/O hardware.                        | [#80](https://github.com/tahoma/t3k-diy-euro/issues/80), [#109](https://github.com/tahoma/t3k-diy-euro/issues/109), [#111](https://github.com/tahoma/t3k-diy-euro/issues/111), [#112](https://github.com/tahoma/t3k-diy-euro/issues/112) |

## Fabrication waves

1. Complete standalone Dev v1 assembly and bench evidence in [#109](https://github.com/tahoma/t3k-diy-euro/issues/109).
2. Build and qualify the Dev v2 + Processor v1 pair in [#128](https://github.com/tahoma/t3k-diy-euro/issues/128) from the two-board package in [#112](https://github.com/tahoma/t3k-diy-euro/issues/112). Check the received Seed3 and the physical J1/J2 coupon before ordering. [Seed3 pin check](https://github.com/tahoma/t3k-diy-euro/issues/80) · [Coupon validation](https://github.com/tahoma/t3k-diy-euro/issues/111)
3. Assemble 8 HP euT3K Mono in [#38](https://github.com/tahoma/t3k-diy-euro/issues/38) using the qualified Processing revision. Complete the powered smoke test and feed back changes in [#129](https://github.com/tahoma/t3k-diy-euro/issues/129).
4. Fabricate and assemble 10 HP euT3Ks Stereo in [#130](https://github.com/tahoma/t3k-diy-euro/issues/130) after the Mono checkpoint and [Stereo DSP benchmark](https://github.com/tahoma/t3k-diy-euro/issues/4). Use the reviewed Stereo package from [#37](https://github.com/tahoma/t3k-diy-euro/issues/37).

The wave gates apply to physical builds. Circuit design, placement, routing, and preparation of later package slices can proceed in parallel. The passive J1/J2 coupon remains an independent fixture.

## Integration gates

Close first-board design work on reviewed schematics, dimensions and tolerance checks, ERC/DRC, and a test plan. Use [#109](https://github.com/tahoma/t3k-diy-euro/issues/109) for standalone Dev v1 bench validation and [#111](https://github.com/tahoma/t3k-diy-euro/issues/111) for coupon validation. Use #129 for the bounded powered Mono checkpoint. The assembled power/audio, controls and panel/PROG checks in #105–#107 can start with available Mono hardware. #39 consumes those results and #81 for final bring-up, with the assembled Stereo stack from #130. The standalone Seed3 pin check #80 remains a package-approval dependency and does not prevent schematic, placement or routing work.

- [ ] Accept behavior/electrical contracts, qualify R&D hardware, measure supported stereo profiles, and reconcile pin/peripheral/preset budgets.
- [ ] Design and review subsystem circuits. Implement independent L/R state, bounded control/preset loading, capability-aware tools and host/target checks.
- [ ] Review panel/schematic/placement/routing, publish the checked fabrication package, and assemble an identified prototype.
- [ ] Complete measured Seed3-carrier bring-up and end-to-end acceptance, with baseline findings resolved or explicitly dispositioned.

```mermaid
flowchart TD
  A[Accepted UX and electrical contracts] --> C[Circuits and panel design]
  A --> D[Firmware and preset tools]
  A --> S[Standalone Dev v1 design]
  S --> W[Dev v1 assembly and bench checks]
  A --> P[J1/J2/J3 coupon design]
  P --> Q[Coupon build and checks]
  C --> M[Processor-mated Dev v2 design]
  P --> M
  B[R&D hardware and measured Stereo profiles] --> D
  C --> E[Product design reviews and packages]
  M --> X[Dev v2 and Processing qualification]
  W --> X
  Q --> X
  X --> Y[Mono assembly]
  E --> Y
  Y --> N[Powered Mono smoke]
  N --> Z[Stereo fabrication and assembly]
  B --> Z
  Y --> V[Assembled subsystem qualification]
  V --> F[Electrical bring-up and calibration]
  Z --> F
  D --> F
  F --> G[End-to-end module acceptance]
```

This is a grouped overview, not an additional set of prerequisites. The issue tables and native links give the exact graph.

## SD deferred beyond v1

[ADR 0006](decisions/0006-defer-sd-expansion.md), decided in [#9](https://github.com/tahoma/t3k-diy-euro/issues/9),
defers SD beyond v1. Use front USB/QSPI for presets and updates. Release all seven SD Seed pads
(D1–D6/D25), inter-board contacts/routes and socket/panel/card-access/power reservations. Later SD
may require a processing-board/connector revision; no upgrade-compatible provision is promised.

[#22](https://github.com/tahoma/t3k-diy-euro/issues/22) and [#33](https://github.com/tahoma/t3k-diy-euro/issues/33)
remain open Backlog work for a later version. #22 is natively blocked by v1 acceptance #40; #33
follows through #22. Neither is a v1 integration/acceptance gate. Before promoting SD into v1,
remove #22's incoming #40 edge before activating conditional #34/#40 SD blockers, avoiding a cycle.
The old SD pinout audit remains reference evidence, not v1 wiring or a passing physical test.

## Seed3 pin freeze and hardware verification

[#5](https://github.com/tahoma/t3k-diy-euro/issues/5) freezes the v1 Seed3 header and resource
allocation for design. The published pinout, pinned libDaisy and Rev3 reference carrier agree on the
selected assignments. Seed3 modules are on backorder for a few weeks per the project owner.

- [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) checks a received Seed3 and gates approval of
  the fabrication package in [#37](https://github.com/tahoma/t3k-diy-euro/issues/37). Schematic,
  placement and routing work can use the frozen map in the meantime.
- [#81](https://github.com/tahoma/t3k-diy-euro/issues/81) checks the assembled carrier and both
  front ends, including wiring, electrical behavior and timing during concurrent load. Its evidence
  gates completion of prototype bring-up in [#39](https://github.com/tahoma/t3k-diy-euro/issues/39).
  Existing subsystem and end-to-end tests retain their acceptance criteria.

## Accepted 61-preset encoder/CV selector and spare-GPIO exposure

[ADR 0008](decisions/0008-61-preset-push-encoder.md), under [#7](https://github.com/tahoma/t3k-diy-euro/issues/7),
selects 61 stable logical slots 0–60/display numbers 1–61 and a required push encoder. PRESET CV
uses one semitone per slot over 0–5 V: center `V=(display_index-1)/12`. No CV performance-bank
indirection or renumbering of holes is introduced. Manual turn browses/short push loads; unpatched
startup restores the last successful manual selection (default 1 only without a valid saved identity).
CV removal keeps the committed active preset; while patched, ignore turns/pushes with no queued
manual actions. Unplug seeds browsing from active; without active, remain dry with manual/1 candidate
and wait for a fresh push. Browse one slot/detent, clamp/no acceleration; same-active push confirms/
remembers without reload. Ordinary pushes act at most once, with no extra long/double/hold-repeat.
#69 selects persistence storage/hardware before #34 freeze, and #70 implements it before #28 completion.
#71/#72 investigate cancel/acceleration only after v1 #40. Remaining #7 work is payload/format and
numerical tolerance/qualification policy, rather than unsettled manual UX.

[#5](https://github.com/tahoma/t3k-diy-euro/issues/5) promotes encoder D3/D4/D5 and PRESET presence D26
to required. PRESET CV keeps A6/D21/index6; ID keeps A7/D22/index7. There are still eight active ADC
paths, 28 held GPIOs (**18 required + 10 reserved**) and three spares. #15/#16/#24 qualify PRESET cable
detection including patched 0 V; the other eight presence flags remain reserved for future MIDI.
#20 verifies the encoder and stack fit on 8 HP Mono and 10 HP Stereo.

Use the existing J1.6/J1.7 I²C bus for platform expansion. J1.28/D2 and J1.30/D25
remain generic GPIO. D1 is spare on Processing. No bus CV/Gate, Select Bus, GPIO
expander, SPI bus or SD provision is adopted.

## Manual-preset persistence and later encoder studies

[#69](https://github.com/tahoma/t3k-diy-euro/issues/69) selects persistent-settings storage and its
hardware/update/erase ownership; it follows #7 and blocks schematic integration #34 before freeze.
[#70](https://github.com/tahoma/t3k-diy-euro/issues/70) implements the selected service after #69/#25/#27
and blocks #28. The inherited QSPI application has no safe settings service to reuse unchanged;
no memory chip, flash region, extra pins or power allowance is selected by these issues.

[#71](https://github.com/tahoma/t3k-diy-euro/issues/71) evaluates long-press cancel and
[#72](https://github.com/tahoma/t3k-diy-euro/issues/72) compares acceleration models. Both are optional
post-v1 studies blocked by #40, with no outgoing v1 gate; v1 retains its ordinary-push-only,
one-slot-per-detent, clamped/no-acceleration contract.

## MIDI hardware decision before freeze

[#52](https://github.com/tahoma/t3k-diy-euro/issues/52) records the accepted
[ADR 0004](decisions/0004-midi-expansion-reservation.md) reservation for future MIDI.
Logical J1.27 (physical J3.11) carries conditioned RX to D14/H15 and logical J1.29 (physical J3.13) carries plug detect to D6/H7. All nine
CV/bypass presence contacts stay dedicated. A future panel supplies the isolated receiver
using existing switched CTRL_5V and DGND. MIDI need not ship in v1.

The first-PCB provision [#55](https://github.com/tahoma/t3k-diy-euro/issues/55)
follows #5/#14/#20 and blocks schematic integration #34. It verifies routing and
conditioning and hands continuity, rail, idle and backfeed measurements to #39.

The optional control/receiver requirements decision [#56](https://github.com/tahoma/t3k-diy-euro/issues/56) follows v1 acceptance #40 and #55, with no outgoing v1 gate. If deliberately promoted into v1, remove its incoming #40 edge before adding a MIDI implementation/test chain as a blocker of #40. Any accepted later MIDI feature requires its own bounded implementation/test follow-ups.

## Initial decisions and R&D qualification

| Issue                                                   | Status                                                         | Outcome                                                             | Blocked by                                                                                                                                                          |
| ------------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [#2](https://github.com/tahoma/t3k-diy-euro/issues/2)   | [Done](https://github.com/tahoma/t3k-diy-euro/issues/2)        | Define stereo control, CV override and bypass behavior contracts    | None                                                                                                                                                                |
| [#3](https://github.com/tahoma/t3k-diy-euro/issues/3)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/3)     | Qualify an available Daisy board and carrier for R&D                | None                                                                                                                                                                |
| [#4](https://github.com/tahoma/t3k-diy-euro/issues/4)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/4)     | Measure feasible stereo DSP profiles on qualified Daisy hardware    | [#2](https://github.com/tahoma/t3k-diy-euro/issues/2), [#3](https://github.com/tahoma/t3k-diy-euro/issues/3), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6) |
| [#52](https://github.com/tahoma/t3k-diy-euro/issues/52) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/52)       | Evaluate MIDI support and decide TRS/USB hardware before PCB freeze | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                                                                               |
| [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)   | [Done](https://github.com/tahoma/t3k-diy-euro/issues/5)        | Allocate Seed3 pins, ADC channels and interface resources           | [#2](https://github.com/tahoma/t3k-diy-euro/issues/2), [#52](https://github.com/tahoma/t3k-diy-euro/issues/52)                                                      |
| [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/80)    | Verify the frozen pin map on a received Seed3                       | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                                                                               |
| [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)   | [Done](https://github.com/tahoma/t3k-diy-euro/issues/6)        | Define the Eurorack electrical and control interface contract       | [#2](https://github.com/tahoma/t3k-diy-euro/issues/2)                                                                                                               |
| [#7](https://github.com/tahoma/t3k-diy-euro/issues/7)   | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/7) | Specify the expanded preset catalog and compatibility contract      | [#4](https://github.com/tahoma/t3k-diy-euro/issues/4), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                        |
| [#69](https://github.com/tahoma/t3k-diy-euro/issues/69) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/69)    | Choose persistent-settings storage and its hardware requirements    | None                                                                                                                                                                |
| [#8](https://github.com/tahoma/t3k-diy-euro/issues/8)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/8)     | Choose the preset indicator UX and display architecture             | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                                                                               |
| [#9](https://github.com/tahoma/t3k-diy-euro/issues/9)   | [Done](https://github.com/tahoma/t3k-diy-euro/issues/9)        | Decide whether and how to include optional front-panel microSD      | [#7](https://github.com/tahoma/t3k-diy-euro/issues/7), [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                        |

## Build, compatibility and delivery foundations

| Issue                                                   | Status                                                      | Outcome                                                                     | Blocked by |
| ---                                                     | ---                                                         | ---                                                                         | ---        |
| [#10](https://github.com/tahoma/t3k-diy-euro/issues/10) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/10) | Make the verified component builds reproducible from a clean checkout       | None       |
| [#11](https://github.com/tahoma/t3k-diy-euro/issues/11) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/11) | Align native NAM conversion with the documented container metadata policy   | None       |
| [#12](https://github.com/tahoma/t3k-diy-euro/issues/12) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/12) | Resolve the companion app's recorded dependency advisories                  | None       |
| [#13](https://github.com/tahoma/t3k-diy-euro/issues/13) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/13) | Make firmware releases and app delivery explicitly target the Eurorack fork | None       |

## Electrical blocks and front-panel packaging

[#44](https://github.com/tahoma/t3k-diy-euro/issues/44) creates an evolving front-panel sketch now,
using the completed UX/electrical contracts. The product targets are 8 HP euT3K Mono and
10 HP euT3Ks Stereo with one SMT assembly face per board. Review the
[working bottom-PROG panels](front-panel-sketch.md#working-bottom-prog-layout) and
[shared stack](usb-c-adapter.md#shared-mechanical-placement-and-seating) before
transferring the mechanical datums to #35. Exact cable and connector fit, routing,
the 39.8 mm installed depth and the product BOM remain open. SD stays deferred.

| Issue                                                   | Status                                                          | Outcome                                                                                                                | Blocked by                                                                                                                                                                                                                                                                                                                                                                                                |
| ------------------------------------------------------- | --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [#44](https://github.com/tahoma/t3k-diy-euro/issues/44) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/44)        | Create the first evolving compact front-panel sketch                                                                   | [#2](https://github.com/tahoma/t3k-diy-euro/issues/2), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                                                                                                                                                                                                                                                              |
| [#14](https://github.com/tahoma/t3k-diy-euro/issues/14) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/14) | Design the Eurorack power subsystem                                                                                    | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#8](https://github.com/tahoma/t3k-diy-euro/issues/8)                                                                                                                                                                                                                                       |
| [#15](https://github.com/tahoma/t3k-diy-euro/issues/15) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/15) | Design protected parameter and PRESET CV cells                                                                         | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14)                                                                                                                                                                                                                                     |
| [#16](https://github.com/tahoma/t3k-diy-euro/issues/16) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/16) | Integrate the six parameter pairs, PRESET CV and encoder                                                               | [#15](https://github.com/tahoma/t3k-diy-euro/issues/15)                                                                                                                                                                                                                                                                                                                                                   |
| [#17](https://github.com/tahoma/t3k-diy-euro/issues/17) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/17) | Design two independent Eurorack audio input and output paths                                                           | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14)                                                                                                                                                                                                                                                                                            |
| [#18](https://github.com/tahoma/t3k-diy-euro/issues/18) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/18) | Design the two bypass toggle, LED and gate interfaces                                                                  | [#6](https://github.com/tahoma/t3k-diy-euro/issues/6), [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14)                                                                                                                                                                                                                                     |
| [#19](https://github.com/tahoma/t3k-diy-euro/issues/19) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/19)     | Implement the selected preset display hardware interface                                                               | [#8](https://github.com/tahoma/t3k-diy-euro/issues/8), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14)                                                                                                                                                                                                                                                                                            |
| [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) | [In review](https://github.com/tahoma/t3k-diy-euro/issues/20)   | Design the Eurorack front panel and board packaging                                                                    | [#8](https://github.com/tahoma/t3k-diy-euro/issues/8), [#9](https://github.com/tahoma/t3k-diy-euro/issues/9), [#15](https://github.com/tahoma/t3k-diy-euro/issues/15), [#17](https://github.com/tahoma/t3k-diy-euro/issues/17), [#18](https://github.com/tahoma/t3k-diy-euro/issues/18), [#19](https://github.com/tahoma/t3k-diy-euro/issues/19), [#44](https://github.com/tahoma/t3k-diy-euro/issues/44) |
| [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/21) | Expose front USB-C for routine updates and document service recovery                                                   | [#14](https://github.com/tahoma/t3k-diy-euro/issues/14), [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#20](https://github.com/tahoma/t3k-diy-euro/issues/20)                                                                                                                                                                                                                                   |
| [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/55) | Route dedicated MIDI receive and plug detect through J1                                                                | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14), [#20](https://github.com/tahoma/t3k-diy-euro/issues/20)                                                                                                                                                                                                                                   |

## Stereo firmware and preset tooling

| Issue                                                   | Status                                                      | Outcome                                                                    | Blocked by                                                                                                                                                                                                                         |
| ------------------------------------------------------- | ----------------------------------------------------------- | -------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [#23](https://github.com/tahoma/t3k-diy-euro/issues/23) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/23) | Implement independent left and right audio processing                      | [#4](https://github.com/tahoma/t3k-diy-euro/issues/4), [#6](https://github.com/tahoma/t3k-diy-euro/issues/6)                                                                                                                       |
| [#24](https://github.com/tahoma/t3k-diy-euro/issues/24) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/24) | Implement the Eurorack ADC control mapping and parameter conditioning      | [#15](https://github.com/tahoma/t3k-diy-euro/issues/15), [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                                                                                     |
| [#25](https://github.com/tahoma/t3k-diy-euro/issues/25) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/25) | Validate preset-bank bounds and compatibility before dereferencing data    | [#7](https://github.com/tahoma/t3k-diy-euro/issues/7)                                                                                                                                                                              |
| [#26](https://github.com/tahoma/t3k-diy-euro/issues/26) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/26) | Extend CLI preset generation and validation to the approved catalog format | [#7](https://github.com/tahoma/t3k-diy-euro/issues/7), [#11](https://github.com/tahoma/t3k-diy-euro/issues/11)                                                                                                                     |
| [#27](https://github.com/tahoma/t3k-diy-euro/issues/27) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/27) | Make preset loading a bounded transaction with explicit audio ownership    | [#25](https://github.com/tahoma/t3k-diy-euro/issues/25), [#23](https://github.com/tahoma/t3k-diy-euro/issues/23)                                                                                                                   |
| [#95](https://github.com/tahoma/t3k-diy-euro/issues/95) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/95) | Bring up the Mono push encoder with the four-slot pedal bank               | [#5](https://github.com/tahoma/t3k-diy-euro/issues/5)                                                                                                                                                                              |
| [#28](https://github.com/tahoma/t3k-diy-euro/issues/28) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/28) | Select 61 presets from the push encoder and semitone CV input              | [#24](https://github.com/tahoma/t3k-diy-euro/issues/24), [#27](https://github.com/tahoma/t3k-diy-euro/issues/27), [#70](https://github.com/tahoma/t3k-diy-euro/issues/70), [#95](https://github.com/tahoma/t3k-diy-euro/issues/95) |
| [#70](https://github.com/tahoma/t3k-diy-euro/issues/70) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/70) | Implement safe persistence and restoration of manual preset selection      | [#69](https://github.com/tahoma/t3k-diy-euro/issues/69), [#25](https://github.com/tahoma/t3k-diy-euro/issues/25), [#27](https://github.com/tahoma/t3k-diy-euro/issues/27)                                                          |
| [#29](https://github.com/tahoma/t3k-diy-euro/issues/29) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/29) | Implement paired bypass switches, override inputs and state indicators     | [#18](https://github.com/tahoma/t3k-diy-euro/issues/18), [#23](https://github.com/tahoma/t3k-diy-euro/issues/23)                                                                                                                   |
| [#30](https://github.com/tahoma/t3k-diy-euro/issues/30) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/30) | Drive the selected preset indicator without disturbing audio               | [#19](https://github.com/tahoma/t3k-diy-euro/issues/19), [#28](https://github.com/tahoma/t3k-diy-euro/issues/28)                                                                                                                   |
| [#31](https://github.com/tahoma/t3k-diy-euro/issues/31) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/31) | Report complete preset catalogs and device capabilities over USB serial    | [#7](https://github.com/tahoma/t3k-diy-euro/issues/7), [#27](https://github.com/tahoma/t3k-diy-euro/issues/27)                                                                                                                     |
| [#32](https://github.com/tahoma/t3k-diy-euro/issues/32) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/32) | Support the Eurorack catalog and processing profiles in the companion app  | [#31](https://github.com/tahoma/t3k-diy-euro/issues/31), [#26](https://github.com/tahoma/t3k-diy-euro/issues/26)                                                                                                                   |

## Integration, fabrication and validation

| Issue                                                     | Status                                                          | Outcome                                                                                                                                                                                               | Blocked by                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| --------------------------------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [#34](https://github.com/tahoma/t3k-diy-euro/issues/34)   | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/34) | Integrate the Eurorack circuit blocks and review the full schematic                                                                                                                                   | [#16](https://github.com/tahoma/t3k-diy-euro/issues/16), [#17](https://github.com/tahoma/t3k-diy-euro/issues/17), [#18](https://github.com/tahoma/t3k-diy-euro/issues/18), [#19](https://github.com/tahoma/t3k-diy-euro/issues/19), [#21](https://github.com/tahoma/t3k-diy-euro/issues/21), [#20](https://github.com/tahoma/t3k-diy-euro/issues/20), [#55](https://github.com/tahoma/t3k-diy-euro/issues/55), [#69](https://github.com/tahoma/t3k-diy-euro/issues/69)                                                                                                                           |
| [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)   | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/35) | Review PCB placement against panel, electrical and service constraints                                                                                                                                | [#34](https://github.com/tahoma/t3k-diy-euro/issues/34), [#20](https://github.com/tahoma/t3k-diy-euro/issues/20)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [#36](https://github.com/tahoma/t3k-diy-euro/issues/36)   | [In progress](https://github.com/tahoma/t3k-diy-euro/issues/36) | Route and electrically verify the Eurorack PCB                                                                                                                                                        | [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [#37](https://github.com/tahoma/t3k-diy-euro/issues/37)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/37)     | [Prepare and review the Eurorack fabrication and assembly package](https://github.com/tahoma/t3k-diy-euro/issues/37). Review separate Mono and Stereo product package slices.                         | [#36](https://github.com/tahoma/t3k-diy-euro/issues/36), [#80](https://github.com/tahoma/t3k-diy-euro/issues/80)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [#38](https://github.com/tahoma/t3k-diy-euro/issues/38)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/38)     | [Procure and assemble the first reviewed prototype revision](https://github.com/tahoma/t3k-diy-euro/issues/38). Assemble 8 HP euT3K Mono v1 on the qualified shared Processing revision.              | [#37](https://github.com/tahoma/t3k-diy-euro/issues/37), [#128](https://github.com/tahoma/t3k-diy-euro/issues/128)                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| [#129](https://github.com/tahoma/t3k-diy-euro/issues/129) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/129)    | [Run the powered euT3K Mono v1 smoke test and feed back findings](https://github.com/tahoma/t3k-diy-euro/issues/129). Record first power, stock mono audio, mounted PROG and effects on the next lot. | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [#130](https://github.com/tahoma/t3k-diy-euro/issues/130) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/130)    | [Fabricate and assemble the first euT3Ks Stereo v1 stack](https://github.com/tahoma/t3k-diy-euro/issues/130). Build the first 10 HP stack after Mono evidence and measured Stereo DSP feasibility.    | [#129](https://github.com/tahoma/t3k-diy-euro/issues/129), [#4](https://github.com/tahoma/t3k-diy-euro/issues/4)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| [#81](https://github.com/tahoma/t3k-diy-euro/issues/81)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/81)     | Verify Seed3 resource wiring and timing on the assembled carrier                                                                                                                                      | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38), [#24](https://github.com/tahoma/t3k-diy-euro/issues/24), [#29](https://github.com/tahoma/t3k-diy-euro/issues/29), [#30](https://github.com/tahoma/t3k-diy-euro/issues/30)                                                                                                                                                                                                                                                                                                                                                               |
| [#105](https://github.com/tahoma/t3k-diy-euro/issues/105) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/105)    | Measure prototype power, USB coexistence and audio performance after assembly.                                                                                                                        | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [#106](https://github.com/tahoma/t3k-diy-euro/issues/106) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/106)    | Measure the six CV pairs, SEL, bypass controls and display after assembly.                                                                                                                            | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [#107](https://github.com/tahoma/t3k-diy-euro/issues/107) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/107)    | Measure the populated panel stack and verify mounted PROG and recovery.                                                                                                                               | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| [#39](https://github.com/tahoma/t3k-diy-euro/issues/39)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/39)     | Bring up and calibrate the Eurorack hardware prototype                                                                                                                                                | [#38](https://github.com/tahoma/t3k-diy-euro/issues/38), [#23](https://github.com/tahoma/t3k-diy-euro/issues/23), [#24](https://github.com/tahoma/t3k-diy-euro/issues/24), [#29](https://github.com/tahoma/t3k-diy-euro/issues/29), [#30](https://github.com/tahoma/t3k-diy-euro/issues/30), [#81](https://github.com/tahoma/t3k-diy-euro/issues/81), [#105](https://github.com/tahoma/t3k-diy-euro/issues/105), [#106](https://github.com/tahoma/t3k-diy-euro/issues/106), [#107](https://github.com/tahoma/t3k-diy-euro/issues/107), [#130](https://github.com/tahoma/t3k-diy-euro/issues/130) |
| [#40](https://github.com/tahoma/t3k-diy-euro/issues/40)   | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/40)     | Validate the complete stereo module against its UX and performance contracts                                                                                                                          | [#39](https://github.com/tahoma/t3k-diy-euro/issues/39), [#28](https://github.com/tahoma/t3k-diy-euro/issues/28), [#31](https://github.com/tahoma/t3k-diy-euro/issues/31), [#32](https://github.com/tahoma/t3k-diy-euro/issues/32), [#13](https://github.com/tahoma/t3k-diy-euro/issues/13), [#11](https://github.com/tahoma/t3k-diy-euro/issues/11), [#12](https://github.com/tahoma/t3k-diy-euro/issues/12), [#10](https://github.com/tahoma/t3k-diy-euro/issues/10)                                                                                                                           |

## Reusable Eurorack design skills

Each skill can proceed independently of the board builds. Keep module choices and test cases in the project.

| Issue                                                     | Status                                                           | Outcome                                                                                                                                                                                           | Blocked by                                                |
| --------------------------------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- |
| [#182](https://github.com/tahoma/t3k-diy-euro/issues/182) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/182)        | [Add rack geometry and case depth references to the panel fit skill](https://github.com/tahoma/t3k-diy-euro/issues/182). Compare 3U, both 1U formats and usable depth by case region.             | None                                                      |
| [#183](https://github.com/tahoma/t3k-diy-euro/issues/183) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/183)        | [Exercise jack normaling and control handover in the jack behavior skill](https://github.com/tahoma/t3k-diy-euro/issues/183). Test contact states and handover across different routing policies. | None                                                      |
| [#184](https://github.com/tahoma/t3k-diy-euro/issues/184) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/184)        | [Develop a parts sourcing and BOM review skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/184). Audit purchasable parts, quantities, costs and substitution evidence.            | None                                                      |
| [#185](https://github.com/tahoma/t3k-diy-euro/issues/185) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/185)        | [Develop a KiCad layout and verification skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/185). Reconcile schematics, placement and fabrication outputs.                         | None                                                      |
| [#186](https://github.com/tahoma/t3k-diy-euro/issues/186) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/186)        | [Develop a DIY assembly and serviceability skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/186). Check assembly order, tool access and removal without damage.                  | None                                                      |
| [#193](https://github.com/tahoma/t3k-diy-euro/issues/193) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/193)        | [Develop a power architecture and protection skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/193). Trace rack and auxiliary power, rail budgets and faults.                     | None                                                      |
| [#194](https://github.com/tahoma/t3k-diy-euro/issues/194) | [Done](https://github.com/tahoma/t3k-diy-euro/issues/194)        | [Develop an analog audio interfacing skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/194). Budget levels, loading, headroom and dry-path performance.                           | None                                                      |
| [#195](https://github.com/tahoma/t3k-diy-euro/issues/195) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/195)     | [Develop a CV, gate and trigger conditioning skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/195). Check scaling, protection, thresholds and pulse capture.                     | None                                                      |
| [#196](https://github.com/tahoma/t3k-diy-euro/issues/196) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/196)     | [Develop a mixed-signal layout and grounding skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/196). Inspect supply planes, return paths and noise coupling.                      | None                                                      |
| [#197](https://github.com/tahoma/t3k-diy-euro/issues/197) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/197)     | [Develop a hardware and firmware resource allocation skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/197). Cross-check pins, peripherals and reservations.                      | None                                                      |
| [#198](https://github.com/tahoma/t3k-diy-euro/issues/198) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/198)     | [Develop a prototype-to-product equivalence skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/198). Decide which bench results transfer across revisions.                         | None                                                      |
| [#199](https://github.com/tahoma/t3k-diy-euro/issues/199) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/199)     | [Develop a bring-up, calibration and qualification skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/199). Plan staged tests with limits, uncertainty and records.                | None                                                      |
| [#200](https://github.com/tahoma/t3k-diy-euro/issues/200) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/200)     | [Develop a fabrication release and revision management skill for Eurorack](https://github.com/tahoma/t3k-diy-euro/issues/200). Verify release bundles and revision compatibility.                 | None                                                      |
| [#201](https://github.com/tahoma/t3k-diy-euro/issues/201) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/201)     | [Extend panel fit to production artwork and legibility](https://github.com/tahoma/t3k-diy-euro/issues/201). Check printed glyphs and populated-panel hierarchy.                                   | [#182](https://github.com/tahoma/t3k-diy-euro/issues/182) |
| [#202](https://github.com/tahoma/t3k-diy-euro/issues/202) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/202)     | [Extend jack behavior with end-to-end timing budgets](https://github.com/tahoma/t3k-diy-euro/issues/202). Bound detection, sampling, handover and response.                                       | [#183](https://github.com/tahoma/t3k-diy-euro/issues/183) |
| [#203](https://github.com/tahoma/t3k-diy-euro/issues/203) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/203)     | [Extend parts sourcing with early design feasibility checks](https://github.com/tahoma/t3k-diy-euro/issues/203). Verify supply before fixing circuits and footprints.                             | [#184](https://github.com/tahoma/t3k-diy-euro/issues/184) |
| [#204](https://github.com/tahoma/t3k-diy-euro/issues/204) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/204)     | [Extend KiCad verification to schematic readability and stencil freshness](https://github.com/tahoma/t3k-diy-euro/issues/204). Inspect hierarchy, title blocks and exported paste.                | [#185](https://github.com/tahoma/t3k-diy-euro/issues/185) |
| [#205](https://github.com/tahoma/t3k-diy-euro/issues/205) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/205)     | [Extend DIY assembly with builder documentation and troubleshooting](https://github.com/tahoma/t3k-diy-euro/issues/205). Verify build instructions, photos and fault isolation.                   | [#186](https://github.com/tahoma/t3k-diy-euro/issues/186) |

## Late follow-up investigations

Investigate audio-rate parameter modulation, optional MIDI expansion and later SD after the validated
v1 baseline. These decisions add no outgoing v1 acceptance gate and preserve the accepted
pot/CV, preset and bypass contracts until a separately accepted change says otherwise.

| Issue                                                              | Status                                                      | Outcome                                                                                                                                    | Blocked by                                                                                                                                                                |
| ------------------------------------------------------------------ | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [#47](https://github.com/tahoma/t3k-diy-euro/issues/47)            | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/47) | Investigate audio-rate CV modulation of continuous parameters                                                                              | [#40](https://github.com/tahoma/t3k-diy-euro/issues/40)                                                                                                                   |
| [#71](https://github.com/tahoma/t3k-diy-euro/issues/71)            | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/71) | Explore long-press cancel for manual preset browsing after v1                                                                              | [#40](https://github.com/tahoma/t3k-diy-euro/issues/40)                                                                                                                   |
| [#72](https://github.com/tahoma/t3k-diy-euro/issues/72)            | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/72) | Compare encoder acceleration models after v1                                                                                               | [#40](https://github.com/tahoma/t3k-diy-euro/issues/40)                                                                                                                   |
| [#56](https://github.com/tahoma/t3k-diy-euro/issues/56) (optional) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/56) | Define the optional UART MIDI expansion control contract after v1; bound UX/protocol/receiver requirements before any later implementation | [#40](https://github.com/tahoma/t3k-diy-euro/issues/40), [#55](https://github.com/tahoma/t3k-diy-euro/issues/55)                                                          |
| [#22](https://github.com/tahoma/t3k-diy-euro/issues/22) (optional) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/22) | Implement the selected optional front-panel microSD hardware                                                                               | [#9](https://github.com/tahoma/t3k-diy-euro/issues/9), [#14](https://github.com/tahoma/t3k-diy-euro/issues/14), [#40](https://github.com/tahoma/t3k-diy-euro/issues/40)   |
| [#33](https://github.com/tahoma/t3k-diy-euro/issues/33) (optional) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/33) | Load preset catalogs from the optional front-panel SD interface                                                                            | [#22](https://github.com/tahoma/t3k-diy-euro/issues/22), [#27](https://github.com/tahoma/t3k-diy-euro/issues/27), [#31](https://github.com/tahoma/t3k-diy-euro/issues/31) |

## Independent euChucK and euChucKs investigation

Explore a standalone ChucK runtime on the same boards, with six pot/CV controls and 61 program positions.
The euT3K Mono MVP, euT3Ks Stereo, fabrication and release plans remain independent of this optional study.
Prefer Dev v1 ([#109](https://github.com/tahoma/t3k-diy-euro/issues/109)) for integrated tests. Start engine trials earlier on the existing Daisy Patch
after [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) qualifies its hardware. Document simulated inputs separately. [Host tests and ARM link results](../../experiments/euchuck/README.md).

| Issue                                                                | Status                                                       | Outcome                                                                                                                                                                                                                      | Blocked by                                            |
| -------------------------------------------------------------------- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| [#178](https://github.com/tahoma/t3k-diy-euro/issues/178) (optional) | [Backlog](https://github.com/tahoma/t3k-diy-euro/issues/178) | [Evaluate standalone euChucK and euChucKs firmware on the shared Daisy hardware](https://github.com/tahoma/t3k-diy-euro/issues/178). Decide which Mono and Stereo programs meet measured memory, timing and recovery limits. | [#3](https://github.com/tahoma/t3k-diy-euro/issues/3) |

## Evidence and handoff

The [initial baseline](baseline.md) records successful local build paths and existing metadata/ERC/parity/dependency findings. A configured ERC/physical DRC pass does not erase its exclusions or the additional schematic-parity findings. The native converter requires a tested external dependency pair and still differs from browser metadata for two fixtures.

Compilation, host tests, simulations and rendered geometry do not establish electrical or on-device timing acceptance. Record actual board/carrier/codec/bootloader, clock, sample/block settings, tool/source revisions, commands and results. Required evidence that is missing remains an open criterion. Keep source assets authoritative and regenerate only affected outputs; ordinary issue work does not need the 37-minute full animation.

[issues.json](issues.json) is the machine-readable index of the same graph. It stores issue identity
and dependencies; workflow status belongs to the native GitHub issues and is mirrored in the tables
above. Update the index when issue identity/dependencies change.
