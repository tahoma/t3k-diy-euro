# Initial pedal build baseline

The initial verification on **2026-11-28** established that the unmodified pedal sources at
[`f11d98a394d652addf27da0475e19d5ae410d32e`](https://github.com/tahoma/t3k-diy-euro/tree/f11d98a394d652addf27da0475e19d5ae410d32e)
can build locally. This is the starting point for the Eurorack work, not evidence that the proposed
stereo, CV, power, or storage changes have been implemented or validated on hardware.
No tracked files changed during verification. All submodules remained at their recorded pins.

## Sources and environment

| Component          | Verified revision or tool                                         |
| ---                | ---                                                               |
| `libDaisy`         | `08087203debc646d3710ec8caa35bac6cf20ab5e` (`v9.0.0`)             |
| `embedded`         | `b84b60c652cb386ea341be50b8c665ae8a489cff` (`v2.0.0`)             |
| `daisyConvol`      | `1d82ae752bf2a9a1b01fc5b4280a93559a65b414` (`v0.1.0`)             |
| ARM toolchain      | Arm GNU GCC/G++ `15.3.1`, with newlib and C++ libraries           |
| Host DSP tests     | Homebrew GCC/G++ `15.3.0`                                         |
| Python environment | Python `3.12.16`; pyserial, PyUSB, NumPy, SciPy, CadQuery, Pillow |
| Companion app      | Node `26.13.1`, npm `11.20.0`; repository CI uses Node 22         |
| Hardware tools     | KiCad `10.0.8`, Blender `5.2.5 LTS`, FFmpeg `9.1`                 |

## Completed checks

| Area             | Result                                                                                                                                                                                                                                            |
| ---              | ---                                                                                                                                                                                                                                               |
| Firmware         | Clean-separated release and `LOGGING=1` builds passed. ARM ELF/BIN/HEX metadata, reset vectors, HEX checksums, and HEX-to-BIN agreement verified. Binaries were 147,036 and 152,300 bytes. Default build output was restored to release.          |
| Embedded NAM     | Ten host configurations, 20 golden selftests, and 100 block comparisons passed; maximum reported absolute error was `4.17e-7`.                                                                                                                    |
| Convolution      | All four reference/CMSIS host CTest suites passed with GCC.                                                                                                                                                                                       |
| Companion app    | `npm ci`, firmware staging, and TypeScript/Vite production build passed. All 16 production files served byte-identically; WASM signature, firmware manifest hashes, and development-module HTTP responses checked.                                |
| Preset tools     | CLI imports/help, PyUSB backend loading, stereo 44.1 kHz IR conversion to finite normalized 4,096-tap 48 kHz mono float32, preset-bank construction/inspection, metadata IDs, bounds/alignment, and Python/TypeScript bank byte agreement passed. |
| Native NAM tools | All four tools built against the compatible dependency pair below. Native tests plus eight example conversions, eight JSON loads, eight binary loads, and WAV rendering passed: 26 tool runs, zero failures.                                      |
| KiCad/CAD        | Gerbers, drills/maps, schematic PDF, BOM, PCB GLB, enclosure GLB, drill templates, textures, and both component STEP generators passed. Generated STEP files imported as valid solids.                                                            |
| Image assets     | Four full 1,600×1,200/96-sample stills, JPEG postprocessing, hero/card composition, and all app sprites completed. All three committed Blender scenes loaded with packed image assets.                                                            |
| Animation        | All 1,095 native 1,920×1,080/64-sample frames passed integrity checks. Native 1080p and derived 720p videos each contain 1,095 frames at 30 fps for 36.5 seconds and fully decoded without errors. Native rendering took 37 minutes 20 seconds.   |

## Existing findings

### Native and browser calibration metadata differ

The existing native/browser conversion parity check failed for two of nine example models:
`A2` and `slimmable_container`. The model configuration and weight bytes agree; metadata and
its resulting CRC differ. The browser uses container-level metadata, while the native converter
retains selected-submodel metadata when present. This can change loudness and input calibration.
Dependency compatibility fixes do not resolve this behavioral discrepancy.

The other seven fixtures were byte-identical. Both versions of the A2 model passed the embedded
reader and produced identical raw DSP audio before metadata-dependent gain staging.

### Native tooling needs a compatible dependency selection

The tested pair is:

- `tone-3000/nam-binary-loader`: `92c9e85bb7903ccbfd3264d3f7bcb5fee6c0892d`.
- `sdatkinson/NeuralAmpModelerCore`: `ea3b5f05f6ef710d7349e1daadc31929e53c2fdb`.

An initial all-target build against NAMCore `d3189ed482ded880c128bf312941266c4fa5ceec`
failed because the loader includes the removed `NAM/wavenet.h`. The converter target itself built.
The compatible revision above precedes that WaveNet API reorganization; all four targets and tests
then passed without source patches. This records one tested combination, not an upstream support guarantee.

### KiCad configured checks retain explicit findings

- Configured ERC passed with zero active findings, respecting **six existing exclusions**:
  three `power_pin_not_driven` errors and three `lib_symbol_issues` warnings.
- Standard physical DRC passed with zero violations and zero unconnected items.
- Additional schematic-parity checking reported **16 warnings**: ten `net_conflict`, three
  `extra_footprint`, two `duplicate_footprints`, and one `footprint_symbol_field_mismatch`.
- PCB GLB export produced two nonfatal self-intersection warnings near the decorative OSHW-logo area.

These findings require individual dispositions during hardware work; a configured pass is not a
claim that the exclusions or schematic/PCB discrepancies have been removed.

### App dependencies and deployment remain separate work

The npm audit snapshot contained six advisories: two moderate and four high. No dependency fixes
were applied as part of baseline verification. Local firmware staging used the original upstream
`v0.0.1` release. Fork release source, app base URL, OAuth redirect/key, and Pages configuration need
explicit decisions before deployment.

## Limits and retained evidence

This baseline did not exercise device flashing, physical electrical behavior, on-device audio timing,
or authenticated TONE3000, browser-audio, WebUSB, or Web Serial runtime flows. `dfu-util` was absent
from the baseline machine, and the app publishable key was not configured.

The upstream [README](../../README-pedal.md#performance) reports mono callback CPU usage near 42% for
A2-Lite, 54% for A2-Lite plus cab IR, and 83% for two chained A2-Lite models at 48 frames/48 kHz.
These are upstream reported measurements, not new on-device baseline measurements. They do not
establish that corresponding stereo chains meet the deadline.

KiCad checks used installed stock libraries plus project libraries in isolated preferences. Blender
could not initialize Metal inside the filesystem sandbox; identical commands and complete renders
passed outside it. These environment failures are distinct from project build failures.

The original local evidence, when retained, is under ignored `build/baseline-2026-11-28/`, including
`summary.json`, source state, hashes, logs, and selected outputs. It is not part of a fresh clone.
This committed record preserves the essential facts; use [development procedures](../development.md)
to produce fresh evidence for changed inputs. Do not rely on the original temporary workspace.
