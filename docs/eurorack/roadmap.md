# Eurorack roadmap

The [roadmap issue](https://github.com/tahoma/t3k-diy-pedal/issues/1) tracks **40 bounded work items** for the shared-control stereo module. Each is a native sub-issue of that roadmap; prerequisites are stored as native GitHub **blocked by / blocking** relationships and mirrored below. Native issue state is authoritative for progress. Every new issue must also be added to the roadmap issue's description and this index; native relationships do not replace the description entry. Keep this index and the native links consistent when dependencies change.

Read [requirements](requirements.md), [architecture](architecture.md), [interfaces](interfaces.md), [hardware compatibility](hardware-compatibility.md), [development procedures](../development.md), and [AGENTS.md](../../AGENTS.md) before starting related work. The original pedal remains the implemented baseline; planning does not claim the Eurorack hardware exists.

## Starting work

The initial UX contract from [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2) is accepted in [ADR 0001](decisions/0001-stereo-ux-contract.md). It defines shared pot/CV replacement, LEFT/MONO input normaling, paired gate-controlled bypass, parameter-independent dry routing, processing-lit LEDs, linked noise gating, and live/latest-stable preset selection with dry fallback and retained-active failure behavior. The record assigns remaining electrical, catalog, display, and measured transition decisions to their owners.

The electrical contract from [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) is accepted in [ADR 0002](decisions/0002-electrical-interface-contract.md). It sets voltage/musical ranges, 10/20 ms control response, fast sequencer-driven bypass gates, audio/load/fault/quality targets and +/-12 V power without rack +5 V. Preset sequencing at 16 steps/s is an R&D objective for #4/#27/#28; supported rates and dry/dwell budgets need measurements. The [reference audit](seed3-reference-audit.md) records the Dev Kit circuit evidence, and the kit is a candidate R&D carrier in #3.

The independent starting points also include [#3](https://github.com/tahoma/t3k-diy-pedal/issues/3) Qualify an available Daisy board and carrier for R&D; [#10](https://github.com/tahoma/t3k-diy-pedal/issues/10) Make the verified component builds reproducible from a clean checkout; [#11](https://github.com/tahoma/t3k-diy-pedal/issues/11) Align native NAM conversion with the documented container metadata policy; [#12](https://github.com/tahoma/t3k-diy-pedal/issues/12) Resolve the companion app's recorded dependency advisories; [#13](https://github.com/tahoma/t3k-diy-pedal/issues/13) Make firmware releases and app delivery explicitly target the Eurorack fork. No Daisy board is currently on hand, so R&D qualification and physical measurement issues must remain open until observed on a named board. `dfu-util` 0.11 is installed.

Each issue has one coherent outcome, scoped acceptance criteria, source entry points and explicit boundaries. If its implementation grows beyond that outcome, create linked sub-issues and retain the original contract rather than expanding it into an unrelated refactor.

## Integration gates

- [ ] Accept behavior/electrical contracts, qualify R&D hardware, measure supported stereo profiles, and reconcile pin/peripheral/preset budgets.
- [ ] Validate subsystem circuits and implement independent L/R state, bounded control/preset loading, capability-aware tools and host/target checks.
- [ ] Review panel/schematic/placement/routing, publish the checked fabrication package, and assemble an identified prototype.
- [ ] Complete measured Seed3-carrier bring-up and end-to-end acceptance, with baseline findings resolved or explicitly dispositioned.

```mermaid
flowchart TD
  A[UX and R&D qualification] --> B[Interfaces and measured stereo profiles]
  B --> C[Circuits and panel]
  B --> D[Firmware and preset tools]
  C --> E[PCB review and prototype]
  E --> F[Electrical bring-up]
  D --> F
  F --> G[End-to-end module acceptance]
  D --> G
```

This is a grouped overview, not an additional set of prerequisites. The issue tables and native links give the exact graph.

## Optional SD branch

The SD decision [#9](https://github.com/tahoma/t3k-diy-pedal/issues/9) is required before physical freeze: select inclusion, deliberate reservation, or deferral. The implementation items [#22](https://github.com/tahoma/t3k-diy-pedal/issues/22) and [#33](https://github.com/tahoma/t3k-diy-pedal/issues/33) are optional and do not currently block the USB/QSPI-first module.

If SD is selected for the first PCB, add [#22](https://github.com/tahoma/t3k-diy-pedal/issues/22) as a **native blocker of [#34](https://github.com/tahoma/t3k-diy-pedal/issues/34)** before schematic/layout freeze. If the accepted module variant includes SD, add [#33](https://github.com/tahoma/t3k-diy-pedal/issues/33) as a **native blocker of [#40](https://github.com/tahoma/t3k-diy-pedal/issues/40)** and run card-removal/corruption/no-card tests. If deferred, record pin/space reservations and leave these conditional edges absent. Do not infer that a card socket exists on Seed3.

## Initial decisions and R&D qualification

| Issue | Outcome | Blocked by |
| --- | --- | --- |
| [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2) | Define stereo control, CV override and bypass behavior contracts | None |
| [#3](https://github.com/tahoma/t3k-diy-pedal/issues/3) | Qualify an available Daisy board and carrier for R&D | None |
| [#4](https://github.com/tahoma/t3k-diy-pedal/issues/4) | Measure feasible stereo DSP profiles on qualified Daisy hardware | [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2), [#3](https://github.com/tahoma/t3k-diy-pedal/issues/3), [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) |
| [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5) | Allocate Seed3 pins, ADC channels and interface resources | [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2) |
| [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) | Define the Eurorack electrical and control interface contract | [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2) |
| [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7) | Specify the expanded preset catalog and compatibility contract | [#4](https://github.com/tahoma/t3k-diy-pedal/issues/4), [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) |
| [#8](https://github.com/tahoma/t3k-diy-pedal/issues/8) | Choose the preset indicator UX and display architecture | [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5) |
| [#9](https://github.com/tahoma/t3k-diy-pedal/issues/9) | Decide whether and how to include optional front-panel microSD | [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5) |

## Build, compatibility and delivery foundations

| Issue | Outcome | Blocked by |
| --- | --- | --- |
| [#10](https://github.com/tahoma/t3k-diy-pedal/issues/10) | Make the verified component builds reproducible from a clean checkout | None |
| [#11](https://github.com/tahoma/t3k-diy-pedal/issues/11) | Align native NAM conversion with the documented container metadata policy | None |
| [#12](https://github.com/tahoma/t3k-diy-pedal/issues/12) | Resolve the companion app's recorded dependency advisories | None |
| [#13](https://github.com/tahoma/t3k-diy-pedal/issues/13) | Make firmware releases and app delivery explicitly target the Eurorack fork | None |

## Electrical blocks and front-panel packaging

[#44](https://github.com/tahoma/t3k-diy-pedal/issues/44) creates an evolving front-panel sketch now,
using the completed UX/electrical contracts. The user prefers a tight 4-6 HP module with an 8 HP
fallback to investigate. The sketch records assumed envelopes and packing limits while display,
SD and real component choices remain open; #20 later validates final panel/board mechanics.

| Issue | Outcome | Blocked by |
| --- | --- | --- |
| [#44](https://github.com/tahoma/t3k-diy-pedal/issues/44) | Create the first evolving compact front-panel sketch | [#2](https://github.com/tahoma/t3k-diy-pedal/issues/2), [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) |
| [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) | Design and validate the Eurorack power subsystem | [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5), [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6), [#8](https://github.com/tahoma/t3k-diy-pedal/issues/8) |
| [#15](https://github.com/tahoma/t3k-diy-pedal/issues/15) | Design and prototype one protected pot/CV override channel | [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5), [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) |
| [#16](https://github.com/tahoma/t3k-diy-pedal/issues/16) | Apply the validated pot/CV circuit to all parameter and preset controls | [#15](https://github.com/tahoma/t3k-diy-pedal/issues/15) |
| [#17](https://github.com/tahoma/t3k-diy-pedal/issues/17) | Design two independent Eurorack audio input and output paths | [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6), [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) |
| [#18](https://github.com/tahoma/t3k-diy-pedal/issues/18) | Design the two bypass toggle, LED and gate interfaces | [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5), [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) |
| [#19](https://github.com/tahoma/t3k-diy-pedal/issues/19) | Implement the selected preset display hardware interface | [#8](https://github.com/tahoma/t3k-diy-pedal/issues/8), [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) |
| [#20](https://github.com/tahoma/t3k-diy-pedal/issues/20) | Prototype the Eurorack front panel and board packaging | [#8](https://github.com/tahoma/t3k-diy-pedal/issues/8), [#9](https://github.com/tahoma/t3k-diy-pedal/issues/9), [#15](https://github.com/tahoma/t3k-diy-pedal/issues/15), [#17](https://github.com/tahoma/t3k-diy-pedal/issues/17), [#18](https://github.com/tahoma/t3k-diy-pedal/issues/18), [#19](https://github.com/tahoma/t3k-diy-pedal/issues/19), [#44](https://github.com/tahoma/t3k-diy-pedal/issues/44) |
| [#21](https://github.com/tahoma/t3k-diy-pedal/issues/21) | Expose the Seed3 programming USB-C port and recovery controls at the panel | [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5), [#20](https://github.com/tahoma/t3k-diy-pedal/issues/20) |
| [#22](https://github.com/tahoma/t3k-diy-pedal/issues/22) (optional) | Implement the selected optional front-panel microSD hardware | [#9](https://github.com/tahoma/t3k-diy-pedal/issues/9), [#14](https://github.com/tahoma/t3k-diy-pedal/issues/14) |

## Stereo firmware and preset tooling

| Issue | Outcome | Blocked by |
| --- | --- | --- |
| [#23](https://github.com/tahoma/t3k-diy-pedal/issues/23) | Implement independent left and right audio processing | [#4](https://github.com/tahoma/t3k-diy-pedal/issues/4), [#6](https://github.com/tahoma/t3k-diy-pedal/issues/6) |
| [#24](https://github.com/tahoma/t3k-diy-pedal/issues/24) | Implement the Eurorack ADC control mapping and parameter conditioning | [#15](https://github.com/tahoma/t3k-diy-pedal/issues/15), [#5](https://github.com/tahoma/t3k-diy-pedal/issues/5) |
| [#25](https://github.com/tahoma/t3k-diy-pedal/issues/25) | Validate preset-bank bounds and compatibility before dereferencing data | [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7) |
| [#26](https://github.com/tahoma/t3k-diy-pedal/issues/26) | Extend CLI preset generation and validation to the approved catalog format | [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7), [#11](https://github.com/tahoma/t3k-diy-pedal/issues/11) |
| [#27](https://github.com/tahoma/t3k-diy-pedal/issues/27) | Make preset loading a bounded transaction with explicit audio ownership | [#25](https://github.com/tahoma/t3k-diy-pedal/issues/25), [#23](https://github.com/tahoma/t3k-diy-pedal/issues/23) |
| [#28](https://github.com/tahoma/t3k-diy-pedal/issues/28) | Select expanded presets from the preset pot and CV input | [#24](https://github.com/tahoma/t3k-diy-pedal/issues/24), [#27](https://github.com/tahoma/t3k-diy-pedal/issues/27) |
| [#29](https://github.com/tahoma/t3k-diy-pedal/issues/29) | Implement paired bypass switches, override inputs and state indicators | [#18](https://github.com/tahoma/t3k-diy-pedal/issues/18), [#23](https://github.com/tahoma/t3k-diy-pedal/issues/23) |
| [#30](https://github.com/tahoma/t3k-diy-pedal/issues/30) | Drive the selected preset indicator without disturbing audio | [#19](https://github.com/tahoma/t3k-diy-pedal/issues/19), [#28](https://github.com/tahoma/t3k-diy-pedal/issues/28) |
| [#31](https://github.com/tahoma/t3k-diy-pedal/issues/31) | Report complete preset catalogs and device capabilities over USB serial | [#7](https://github.com/tahoma/t3k-diy-pedal/issues/7), [#27](https://github.com/tahoma/t3k-diy-pedal/issues/27) |
| [#32](https://github.com/tahoma/t3k-diy-pedal/issues/32) | Support the Eurorack catalog and processing profiles in the companion app | [#31](https://github.com/tahoma/t3k-diy-pedal/issues/31), [#26](https://github.com/tahoma/t3k-diy-pedal/issues/26) |
| [#33](https://github.com/tahoma/t3k-diy-pedal/issues/33) (optional) | Load preset catalogs from the optional front-panel SD interface | [#22](https://github.com/tahoma/t3k-diy-pedal/issues/22), [#27](https://github.com/tahoma/t3k-diy-pedal/issues/27), [#31](https://github.com/tahoma/t3k-diy-pedal/issues/31) |

## Integration, fabrication and validation

| Issue | Outcome | Blocked by |
| --- | --- | --- |
| [#34](https://github.com/tahoma/t3k-diy-pedal/issues/34) | Integrate the Eurorack circuit blocks and review the full schematic | [#16](https://github.com/tahoma/t3k-diy-pedal/issues/16), [#17](https://github.com/tahoma/t3k-diy-pedal/issues/17), [#18](https://github.com/tahoma/t3k-diy-pedal/issues/18), [#19](https://github.com/tahoma/t3k-diy-pedal/issues/19), [#21](https://github.com/tahoma/t3k-diy-pedal/issues/21), [#20](https://github.com/tahoma/t3k-diy-pedal/issues/20) |
| [#35](https://github.com/tahoma/t3k-diy-pedal/issues/35) | Review PCB placement against panel, electrical and service constraints | [#34](https://github.com/tahoma/t3k-diy-pedal/issues/34), [#20](https://github.com/tahoma/t3k-diy-pedal/issues/20) |
| [#36](https://github.com/tahoma/t3k-diy-pedal/issues/36) | Route and electrically verify the Eurorack PCB | [#35](https://github.com/tahoma/t3k-diy-pedal/issues/35) |
| [#37](https://github.com/tahoma/t3k-diy-pedal/issues/37) | Prepare and review the Eurorack fabrication and assembly package | [#36](https://github.com/tahoma/t3k-diy-pedal/issues/36) |
| [#38](https://github.com/tahoma/t3k-diy-pedal/issues/38) | Procure and assemble the first reviewed prototype revision | [#37](https://github.com/tahoma/t3k-diy-pedal/issues/37) |
| [#39](https://github.com/tahoma/t3k-diy-pedal/issues/39) | Bring up and calibrate the Eurorack hardware prototype | [#38](https://github.com/tahoma/t3k-diy-pedal/issues/38), [#23](https://github.com/tahoma/t3k-diy-pedal/issues/23), [#24](https://github.com/tahoma/t3k-diy-pedal/issues/24), [#29](https://github.com/tahoma/t3k-diy-pedal/issues/29), [#30](https://github.com/tahoma/t3k-diy-pedal/issues/30) |
| [#40](https://github.com/tahoma/t3k-diy-pedal/issues/40) | Validate the complete stereo module against its UX and performance contracts | [#39](https://github.com/tahoma/t3k-diy-pedal/issues/39), [#28](https://github.com/tahoma/t3k-diy-pedal/issues/28), [#31](https://github.com/tahoma/t3k-diy-pedal/issues/31), [#32](https://github.com/tahoma/t3k-diy-pedal/issues/32), [#13](https://github.com/tahoma/t3k-diy-pedal/issues/13), [#11](https://github.com/tahoma/t3k-diy-pedal/issues/11), [#12](https://github.com/tahoma/t3k-diy-pedal/issues/12), [#10](https://github.com/tahoma/t3k-diy-pedal/issues/10) |

## Evidence and handoff

The [initial baseline](baseline.md) records successful local build paths and existing metadata/ERC/parity/dependency findings. A configured ERC/physical DRC pass does not erase its exclusions or the additional schematic-parity findings. The native converter requires a tested external dependency pair and still differs from browser metadata for two fixtures.

Compilation, host tests, simulations and rendered geometry do not establish electrical or on-device timing acceptance. Record actual board/carrier/codec/bootloader, clock, sample/block settings, tool/source revisions, commands and results. Required evidence that is missing remains an open criterion. Keep source assets authoritative and regenerate only affected outputs; ordinary issue work does not need the 37-minute full animation.

[issues.json](issues.json) is the machine-readable index of the same initial graph. It contains no fabricated completion status or due dates; update it when issue identity/dependencies change.
