# T3K DIY: pedal and Eurorack

T3K is an open source Daisy Seed3 effects project built around Neural Amp Modeler A2-Lite captures
and cabinet impulse responses. This repository is the personal
[t3k-diy-euro fork](https://github.com/tahoma/t3k-diy-euro) of
[TONE3000's DIY pedal](https://github.com/tone-3000/t3k-diy-pedal), retaining the pedal implementation
while developing a Eurorack variant.

## Choose a variant

| Variant                                   | Start here                            | Current status                                                                                                                                        |
| ----------------------------------------- | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| TONE3000 × Daisy DIY Pedal                | [Pedal README](README-pedal.md)       | Existing firmware, companion app and pedal hardware, with build, flashing, controls and preset instructions.                                          |
| euT3K (Mono) and euT3Ks (Stereo) Eurorack | [Eurorack README](README-eurorack.md) | Design and R&D planning for mono/stereo front ends, CV control and rack power. The Eurorack carrier and firmware adaptations are not implemented yet. |

The pedal README is the previous root README, moved unchanged within the repository root so its
relative links keep working. Pedal-specific instructions and upstream README updates belong there;
this page contains the shared overview and navigation.

## Shared components

The inherited processing platform combines the A2-Lite Cortex-M7 engine from
[tone-3000/embedded](https://github.com/tone-3000/embedded), the Daisy hardware library, and
[daisyConvol](https://github.com/VZtec/daisyConvol) for cabinet IR processing. The companion web app
and Python command-line tools convert captures, build preset banks and transfer them over USB.

Preset payloads use converted `.namb` model containers and float32 IR data. The current pedal
supports a NAM followed by either a second NAM or a cabinet IR. Hardware calibration, channel
routing, controls, preset limits and qualified performance depend on the variant; use its README
and linked specifications for those details.

## Repository layout

| Path                                                    | Contents                                                                                                           |
| ---                                                     | ---                                                                                                                |
| `t3k_pedal.cpp`, `t3k_pedal.h`, `eq3band.h`, `Makefile` | Current pedal firmware and build configuration.                                                                    |
| `libDaisy/`                                             | Daisy hardware support library; pinned submodule.                                                                  |
| `embedded/`                                             | A2-Lite engine and `.namb` reader; pinned submodule.                                                               |
| `daisyConvol/`                                          | Partitioned IR convolver; pinned submodule.                                                                        |
| `app/`                                                  | Companion web app; see [app documentation](app/README.md).                                                         |
| `pack_models.py`, `convert_ir.py`, `pydfu.py`           | Preset conversion, bank construction and USB transfer tools.                                                       |
| `hardware/`                                             | Pedal KiCad design, enclosure, manufacturing assets and renders; see [hardware documentation](hardware/README.md). |
| `docs/eurorack/`                                        | Eurorack requirements, decisions, interfaces, studies and roadmap.                                                 |
| `docs/development.md`                                   | Shared checkout, component-build, verification and upstream-sync procedures.                                       |
| `AGENTS.md`                                             | Project instructions for coding agents and issue coordination.                                                     |

## Get the sources and develop

Clone the fork with its pinned dependencies:

```bash
git clone --recurse-submodules https://github.com/tahoma/t3k-diy-euro.git
cd t3k-diy-euro
```

For an existing checkout without dependencies, run `git submodule update --init --recursive`.
Keep dependency revisions pinned unless a task explicitly changes them.

Read [development and verification procedures](docs/development.md) for local tooling, firmware,
DSP tests, the web app, preset tools and hardware verification. The
[pedal firmware build instructions](README-pedal.md#building-the-firmware) describe the current
`make` target; it still produces pedal firmware. The
[initial build baseline](docs/eurorack/baseline.md) records what was checked and which results
require physical hardware.

For Eurorack work, start with its [variant README](README-eurorack.md),
[roadmap issue #1](https://github.com/tahoma/t3k-diy-euro/issues/1) and [agent guidance](AGENTS.md).
Upstream provenance and intake tags are documented in the
[sync procedures](docs/development.md#upstream-baselines-and-syncs).

## Origins and license

The original pedal's firmware, app and hardware come from
[TONE3000 × Daisy](https://github.com/tone-3000/t3k-diy-pedal). See the
[pedal README](README-pedal.md#about) for the kit's build guide, contributors and support resources.
Use [this fork's issues](https://github.com/tahoma/t3k-diy-euro/issues) for Eurorack planning and
fork-specific changes.

This repository uses the [MIT license](LICENSE). Dependencies retain their own license notices.
