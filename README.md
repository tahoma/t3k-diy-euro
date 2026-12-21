# T3K DIY firmware and companion app

This [fork](https://github.com/tahoma/t3k-diy-euro) of
[TONE3000's DIY pedal](https://github.com/tone-3000/t3k-diy-pedal) maintains the firmware,
companion app and preset tools for the pedal and future Eurorack variants. The current
`make` target builds the original four-slot pedal firmware.

- **Pedal** — Start with the [pedal guide](README-pedal.md) for assembly, flashing, controls
  and presets. The [original pedal hardware](hardware/README.md) stays here with its software.
- **Eurorack** — See the [software bring-up plan](README-eurorack.md) for euT3K Mono and
  euT3Ks Stereo. Current boards, panels, design checks and interface specifications live in
  a separate private hardware project. You can build the firmware independently.

The [public design snapshot](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b)
preserves the boards, documentation and tools from before the split. Use that revision for
older issue links that still refer to paths in this fork.

## Shared components

The inherited processing platform combines the A2-Lite Cortex-M7 engine from
[tone-3000/embedded](https://github.com/tone-3000/embedded), the Daisy hardware library, and
[daisyConvol](https://github.com/VZtec/daisyConvol) for cabinet IR processing. The companion web app
and Python command-line tools convert captures, build preset banks and transfer them over USB.

Preset payloads use converted `.namb` model containers and float32 IR data. The current pedal
supports a NAM followed by either a second NAM or a cabinet IR. Hardware calibration, channel
routing, controls, preset limits and qualified performance depend on the variant. See its guide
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
| `experiments/euchuck/`                                  | [Optional ChucK investigation](experiments/euchuck/README.md) and archived results.                                |
| `docs/development.md`                                   | Shared checkout, component-build, verification and upstream-sync procedures.                                       |
| `AGENTS.md`                                             | Project instructions for coding agents and issue coordination.                                                     |

## Get the sources and develop

Clone the integration branch with its pinned dependencies.

```bash
git clone --branch tahoma/diy-t3k-euro --recurse-submodules https://github.com/tahoma/t3k-diy-euro.git
cd t3k-diy-euro
```

For an existing checkout without dependencies, run `git submodule update --init --recursive`.
Keep dependency revisions pinned unless a task explicitly changes them.

Read [development and verification procedures](docs/development.md) for local tooling, firmware,
DSP tests, the web app, preset tools and hardware verification. The
[pedal firmware build instructions](README-pedal.md#building-the-firmware) describe the current
`make` target. The
[initial build baseline](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/baseline.md) records what was checked and which results
require physical hardware.

For Eurorack work, start with its [variant README](README-eurorack.md),
[the roadmap for maintainers](https://github.com/tahoma/t3k-diy-euro/issues/1) and [agent guidance](AGENTS.md).
Upstream provenance and intake tags are documented in the
[sync procedures](docs/development.md#upstream-baselines-and-syncs).

## Origins and license

The original pedal's firmware, app and hardware come from
[TONE3000 × Daisy](https://github.com/tone-3000/t3k-diy-pedal). See the
[pedal README](README-pedal.md#about) for the kit's build guide, contributors and support resources.
Use [this fork's issues](https://github.com/tahoma/t3k-diy-euro/issues) for firmware, the companion app and
preset tools. Hardware and reusable design work have separate private trackers.

This repository uses the [MIT license](LICENSE). Dependencies retain their own license notices.
