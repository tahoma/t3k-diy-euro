# Development and verification

Run commands from the repository root unless a block changes directory. Read the assigned issue's
acceptance criteria and the [initial baseline](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/baseline.md) before selecting checks.
The [pedal README](../README-pedal.md) documents the inherited implementation.
Build firmware using this fork and its pinned dependencies.

Current Eurorack designs and checks are private. For board work, follow `docs/development.md`
and `hardware/eurorack/README.md` in the hardware checkout. Use `docs/eurorack/interfaces.md`
there for current contracts. Record the tested software and hardware revisions together in
the private review. The hardware project pins a reviewed commit from `tahoma/diy-t3k-euro`.
Merging here or syncing upstream leaves that pin unchanged. Review changes to the pin
separately against the [original pedal](https://github.com/tone-3000/t3k-diy-pedal/tree/f11d98a394d652addf27da0475e19d5ae410d32e)
and the last tested revision.

The last public combined revision,
[`3106393`](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b),
preserves historical design sources and the initial build evidence.
For an old issue that links to a removed path, open that path at this revision. For example,
`git show 3106393:docs/eurorack/interfaces.md` shows the interface contract at the split.

## Prepare the checkout

```bash
git status --short --branch
git rev-parse HEAD
git submodule update --init --recursive
git submodule status --recursive
```

Keep the recorded submodule revisions unless the issue deliberately changes one. A complete
`arm-none-eabi` toolchain needs C/C++ standard libraries as well as compiler binaries. See the
[firmware prerequisites](../README-pedal.md#building-the-firmware). `dfu-util` and serial/USB access are
needed for their corresponding flashing workflows, not for compiling a firmware image.

## Eurorack integration branch

Use [`tahoma/diy-t3k-euro`](https://github.com/tahoma/t3k-diy-euro/tree/tahoma/diy-t3k-euro)
as the base for new software branches and pull requests in this fork. The curated commits start from the
last integrated upstream intake. The
[pre-curation archive](https://github.com/tahoma/t3k-diy-euro/tree/archive/eurorack-pre-curation-2026-12-02)
preserves the original commit history at `f27019206b4a`. The curated snapshot has
the same tree as that commit. This branch handoff adjusts development guidance and the
firmware build trigger.

Keep existing reviews on their original branches. When one merges into the original
line, carry its approved patch onto the integration branch, record the source PR
and commit, and compare the resulting tree changes. A direct base change across the
rewritten history can make unrelated commits appear in the review. Keep upstream intake
separate from the transition.

The firmware workflow builds pushes to the integration branch. App deployment and release
dispatch retain their existing branch settings during the transition.

## Upstream baselines and syncs

`origin` is the personal fork, `tahoma/t3k-diy-euro`; `upstream` is
`tone-3000/t3k-diy-pedal`. Preserve the initial fork point and each subsequently incorporated
`upstream/main` revision with an **annotated, immutable** tag:

```text
upstream/main/YYYY-MM-DD-<short-upstream-sha>
```

The date is when that revision was taken into the fork, not its upstream author/commit date.
The tag points to the exact upstream source commit; the fork's integration PR/commit is recorded
in the annotation. Do not tag the integration merge commit as though it were the upstream source.
Keep these tags separate from `v*` release tags and push each explicitly, without `--tags` or force.

The initial tag is
[`upstream/main/2026-11-28-f11d98a`](https://github.com/tahoma/t3k-diy-euro/tree/upstream%2Fmain%2F2026-11-28-f11d98a),
pointing to `f11d98a394d652addf27da0475e19d5ae410d32e`.
The first fork-owned commit in the original stream, `6aaf48394b77b9a7256f93b7abd2f0f91b2628e2`, has that upstream
commit as its immediate parent (`6aaf483^ = f11d98a`). The tag annotation's phrase "directly parents"
reverses that relationship; the recorded source SHA and tag target are correct. Preserve the published
tag. Its target is also the source revision in the [initial build baseline](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/baseline.md).

For a future sync:

1. Check the current worktree and existing local/remote intake tags. Fetch `upstream/main` with
   `git fetch --no-tags upstream main` and record its full commit SHA before integrating it.
2. Integrate that recorded revision on a `tahoma/` branch through the normal review/merge path.
   Resolve conflicts, record dependency-pin changes and run the checks appropriate to the upstream
   changes. Fetching alone, an incomplete merge or cherry-picking a subset does not advance the
   recorded full-upstream baseline. If no new upstream revision is incorporated, retain the existing tag.
3. After the integration is merged into the fork, verify that the recorded upstream commit is an
   ancestor of the merged fork commit. Create the annotated tag at that upstream SHA. Include the
   source repository/ref, full SHA, intake date, purpose and integration PR/commit in the annotation.
4. Push that specific tag to `origin` and verify both the annotation object and peeled commit SHA
   with `git ls-remote`. Never move or overwrite a published tag; investigate a name collision.

For example, after replacing the values below with the reviewed integration's actual values:

```bash
upstream_commit=FULL_UPSTREAM_SHA
integration_commit=MERGED_FORK_SHA
intake_date=YYYY-MM-DD
upstream_short=$(git rev-parse --short=7 "$upstream_commit")
intake_tag="upstream/main/$intake_date-$upstream_short"

git merge-base --is-ancestor "$upstream_commit" "$integration_commit"
# Run these only after the ancestry check succeeds. Prepare the annotation with the fields above.
git tag -a "$intake_tag" "$upstream_commit" -F /path/to/intake-annotation.txt
git push origin "refs/tags/$intake_tag:refs/tags/$intake_tag"
git ls-remote origin "refs/tags/$intake_tag" "refs/tags/$intake_tag^{}"
```

Existing published tags remain historical records even when upstream advances. Verify ancestry
and provenance again if upstream rewrites its history rather than inferring a baseline from dates.

## Local verification setup

Use an isolated Python environment. Create it only if no project environment exists:

```bash
[ -x .venv/bin/python ] || uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pyserial pyusb numpy scipy cadquery pillow
source .venv/bin/activate
```

Record versions and dependency changes when producing a new baseline. These setup commands install
current package versions; the tested version snapshot is in the baseline document.

Keep evidence outside the firmware output directory when running clean targets:

```bash
project_root="$PWD"
evidence_dir=$(mktemp -d "${TMPDIR:-/tmp}/t3k-verify.XXXXXX")
```

The following blocks use those two variables in the same shell. `make clean` removes **all of
`build/`**, including ignored reports stored beneath it. Preserve existing evidence first.

## Firmware and DSP

Compile the default release build:

```bash
make > "$evidence_dir/firmware-release.log" 2>&1
```

For a release/logging comparison, clean between flag sets and preserve each result:

```bash
make clean &&
make > "$evidence_dir/firmware-release.log" 2>&1 &&
cp build/t3k_pedal.bin "$evidence_dir/t3k_pedal-release.bin" &&
make clean &&
make LOGGING=1 > "$evidence_dir/firmware-logging.log" 2>&1 &&
cp build/t3k_pedal.bin "$evidence_dir/t3k_pedal-logging.bin"
```

Make does not automatically invalidate objects when `LOGGING` or other flags change. The last
command leaves a logging build in `build/`; run `make clean && make` before requiring default release
outputs again. A changed compiler/dependency/flag set also requires an appropriate clean rebuild.
Do not run `program-boot`, `program-dfu`, or a preset flash merely as a compile check.

For engine or integration changes, use the embedded golden-output matrix:

```bash
make -C embedded/example check-all > "$evidence_dir/embedded-check-all.log" 2>&1
```

This creates a host executable inside the submodule. Preserve the results, then remove that generated
executable with `make -C embedded/example clean` when appropriate. Host results do not replace
on-device deadline, memory, cache/DMA, or underrun measurements.

Build the convolution reference tests outside the source tree:

```bash
cmake -S daisyConvol/test -B "$evidence_dir/convolver-host" \
  -DLIBDAISY_DIR="$project_root/libDaisy" \
  -DCMAKE_C_COMPILER=gcc-15 -DCMAKE_CXX_COMPILER=g++-15
cmake --build "$evidence_dir/convolver-host" --parallel 2
ctest --test-dir "$evidence_dir/convolver-host" --output-on-failure --timeout 120
```

Select installed GCC executable names for the host. GCC 15 was used on the baseline Mac. With GCC
and `LIBDAISY_DIR`, all four reference/CMSIS suites should be present; inspect the CMake/CTest output.
Clang builds the reference suites but skips the CMSIS host variants because of the upstream pointer
casts. Record that reduced coverage rather than calling it a four-suite pass.

## Companion app

Use the lockfile for dependency installation. CI uses Node 22; record the runtime if using another
version locally. Production build and unauthenticated serving need no TONE3000 sign-in:

```bash
(cd app && npm ci && npm run build)
(cd app && npm run dev -- --host 127.0.0.1)
```

For an existing production build:

```bash
(cd app && npm run preview -- --host 127.0.0.1)
```

Use the URL/base path printed by Vite and verify generated WASM/worklet/firmware assets when their
paths change. Stop temporary servers after checking. Build/HTTP checks alone do not execute browser
audio, authentication, USB, or serial behavior.

Optional release-image staging uses the checked-out libDaisy bootloader:

```bash
(cd app && npm run firmware && npm run build)
```

The staging script downloads the original upstream repository by default. `GITHUB_REPOSITORY` and
`FIRMWARE_TAG` change that source. Set them intentionally and record the chosen release; do not treat
an upstream image as a newly built fork image. The fork app/release configuration remains tracked
work. See [app setup](../app/README.md#setup) for publishable keys and redirect URIs; keep credentials
out of logs and source. Do not deploy while performing a local build check.

## Python preset and IR tools

```bash
python -m py_compile pack_models.py convert_ir.py pydfu.py
python pack_models.py --help
python convert_ir.py --help
python pydfu.py --help
```

For meaningful format/IR changes, exercise actual conversion, bank construction, and inspection
with known fixtures. Include non-48 kHz/stereo WAV input, both model-chain kinds, IR blocks, empty
slots where supported, and model IDs as relevant. Verify sample count/rate, finite samples,
normalization, offsets/bounds/alignment, and consumer compatibility. `--flash`, `--dump`, and `--port`
are device operations and are not part of an offline fixture check.

The existing parity scripts compare independently produced files:

```bash
node app/scripts/verify-namb.ts path/to/nam-fixtures path/to/native-namb-references
node app/scripts/verify-bank.ts path/to/bank.bin 'Name:path/to/model.namb'
```

Match the bank arguments to the reference bank. Ensure every input fixture has a reference:
`verify-namb.ts` skips missing references. The baseline has two known metadata parity failures;
record actual fixture counts and do not turn missing/skipped examples into a green result.

### Build the external native NAM tools

`nam2namb` comes from a separate repository. The tested source pair is recorded below rather than
assuming its loader supports the latest NAMCore API:

```bash
native_root="$evidence_dir/native"
mkdir -p "$native_root"
git clone --no-checkout https://github.com/tone-3000/nam-binary-loader.git \
  "$native_root/nam-binary-loader"
git -C "$native_root/nam-binary-loader" checkout --detach \
  92c9e85bb7903ccbfd3264d3f7bcb5fee6c0892d
git clone --no-checkout https://github.com/sdatkinson/NeuralAmpModelerCore.git \
  "$native_root/NeuralAmpModelerCore"
git -C "$native_root/NeuralAmpModelerCore" checkout --detach \
  ea3b5f05f6ef710d7349e1daadc31929e53c2fdb
git -C "$native_root/NeuralAmpModelerCore" submodule update --init --recursive
cmake -S "$native_root/nam-binary-loader" -B "$native_root/build" \
  -DCMAKE_BUILD_TYPE=Release -DNAM_CORE_PATH="$native_root/NeuralAmpModelerCore"
cmake --build "$native_root/build" --parallel 4
```

The four targets are `nam2namb`, `loadmodel`, `render_namb`, and `test_namb`. The test executable
expects `example_models/` and `nam2namb` in its working directory. For this fresh output directory:

```bash
ln -s "$native_root/NeuralAmpModelerCore/example_models" "$native_root/build/example_models"
(cd "$native_root/build" && ./test_namb)
```

Verify that the four expected model fixtures exist before interpreting the test result. To let
`pack_models.py` find this converter, prefix that invocation with `PATH="$native_root/build:$PATH"`.
Compatibility of this pair does not correct the inherited native/browser metadata disagreement.

## KiCad and mechanical output

The following commands check the inherited pedal design.

Use KiCad 10 or later with the project libraries registered by `hardware/pcb/{sym,fp}-lib-table`.
Supply the installed standard symbol/footprint libraries and `${KICAD10_3DMODEL_DIR}` model directory.
On the baseline Mac, these are in KiCad.app's `Contents/SharedSupport/` directories. A fresh isolated
`KICAD_CONFIG_HOME` also needs its stock global `sym-lib-table` and `fp-lib-table`; missing library
configuration must be distinguished from design-rule failures.

Write validation outputs to the evidence directory rather than overwriting tracked exports:

```bash
kicad-cli sch erc --format json --severity-error --severity-warning --exit-code-violations \
  -o "$evidence_dir/erc.json" hardware/pcb/nam-pedal-diy.kicad_sch
kicad-cli pcb drc --format json --severity-error --severity-warning --exit-code-violations \
  -o "$evidence_dir/drc.json" hardware/pcb/nam-pedal-diy.kicad_pcb
kicad-cli pcb drc --format json --severity-error --severity-warning --exit-code-violations \
  --schematic-parity -o "$evidence_dir/parity.json" hardware/pcb/nam-pedal-diy.kicad_pcb
kicad-cli sch erc --format json --severity-all --exit-code-violations \
  -o "$evidence_dir/erc-with-exclusions.json" hardware/pcb/nam-pedal-diy.kicad_sch
kicad-cli sch export pdf -o "$evidence_dir/schematic.pdf" hardware/pcb/nam-pedal-diy.kicad_sch
```

The last two rule-check variants expose existing baseline findings and may exit nonzero. Inspect
findings and exclusions individually; standard physical DRC and schematic parity are different checks.
Use the exact Gerber/drill/BOM/GLB recipes in [the hardware README](../hardware/README.md#pcb),
redirecting their output paths into the evidence directory. Rasterize changed PDF outputs for visual
inspection and check BOM/connector orientation/mechanical clearances when their sources change.

For scripts with hardcoded or project-relative output paths, first copy the hardware tree:

```bash
cp -R hardware "$evidence_dir/hardware"
python "$evidence_dir/hardware/enclosure/cad/enclosure.py" \
  "$evidence_dir/hardware/enclosure/cad/enclosure.glb"
python "$evidence_dir/hardware/enclosure/make_drill_templates.py"
(cd "$evidence_dir" && python "$project_root/hardware/pcb/3d-models/Trimmer_RM-065_Vertical.cadquery.py")
(cd "$evidence_dir" && python "$project_root/hardware/pcb/3d-models/LED_D3.0mm_FlatTop_Standoff10.cadquery.py")
```

The component scripts export STEP into their working directory. Import generated STEP/GLB outputs
and check dimensions/valid solids as applicable. A script exit code does not prove board/panel fit.

## Rendering and the check matrix

Blender 5.2 LTS was used for the baseline. Render using the copied hardware tree so relative outputs
and regenerated sprites do not overwrite tracked assets accidentally. Generate its enclosure GLB,
full PCB GLB, and textures before invoking the rendering recipes in
[the hardware README](../hardware/README.md#reproducing-the-renders). Use `--out` for app sprites.
The baseline Mac required Blender outside the filesystem sandbox for Metal initialization.

| Change                    | Appropriate verification                                                                                                               |
| ---                       | ---                                                                                                                                    |
| Planning/docs             | Readback, relative-link and issue/dependency consistency checks; no DSP rebuild or render by default.                                  |
| Pure control/format logic | Focused deterministic host/fixture tests, plus affected firmware/app consumers.                                                        |
| Firmware/DSP or flags     | Relevant host tests and clean firmware build(s); target timing/memory tests when behavior or budget changes.                           |
| App/transport             | TypeScript/Vite build, asset/base-path checks, fixture parity, and relevant browser/device flows.                                      |
| Schematic/PCB/pin map     | ERC, physical DRC, schematic parity, reviewed exclusions, affected exports and interface cross-checks.                                 |
| Mechanical model/panel    | Relevant CAD generation, dimension/clearance checks, changed PDF/STEP/GLB visual checks.                                               |
| Materials/scene/sprites   | Targeted representative render(s), dimensions/alpha/assets checks; relevant sprite generation.                                         |
| Full rendering pipeline   | Four documented native stills/postprocessing/hero composition, sprites, full 1,095-frame animation, encoding/probe/full-decode checks. |

Run the full animation only when needed for the issue or explicitly requested; it took about
37 minutes in the initial baseline. Do not treat a low-resolution smoke render as a full-quality
regeneration. A stored `.blend` opening successfully is an asset-load check, not recreation of that
binary scene's authoring history.

A handoff should state the revision and changed inputs, exact commands/tool versions, results,
existing versus new findings, skipped/blocked checks, and artifact locations. Reuse earlier expensive
results only when the relevant HEAD/worktree, dependency pins, flags, and tool inputs match.
