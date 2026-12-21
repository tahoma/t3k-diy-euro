# Agent guidance

## Start with the assigned work

This fork owns firmware, the companion app, conversion and transfer tools, software experiments
and inherited pedal sources. Keep firmware builds independent of the private hardware checkout.
That project owns T3K boards, panels, BOMs, design checks and contracts. It pins
[the upstream pedal](https://github.com/tone-3000/t3k-diy-pedal/tree/f11d98a394d652addf27da0475e19d5ae410d32e)
directly. Shared design skills live separately in the private notebook.

- Read the assigned issue, blockers and linked decisions. Preserve existing public issue URLs.
  Resolve obsolete paths in the [public snapshot at 3106393](https://github.com/tahoma/t3k-diy-euro/tree/3106393123fa042a359615cf1bb4a3c25a9af50b).
- For Eurorack interfaces, read the hardware checkout's `AGENTS.md` and the relevant files in
  `docs/eurorack/` there, including `requirements.md`, `architecture.md`, `interfaces.md` and
  `decisions/`. Read `hardware-compatibility.md` before selecting or flashing a development
  board. Seed3 remains the product target.
- Coordinate the public software contract through the fork issue. Record both tested
  revisions in the private review. Keep private names, links and materials out of public commits, issues and PRs.
- Use [development procedures](docs/development.md) and the [original baseline](https://github.com/tahoma/t3k-diy-euro/blob/3106393123fa042a359615cf1bb4a3c25a9af50b/docs/eurorack/baseline.md)
  to choose verification and distinguish inherited findings from regressions.
- Separate accepted requirements from proposals and unresolved decisions. Record a decision's
  rationale, evidence, consequences, and issue link before treating it as an implementation contract.
- Keep each change small enough to explain and review as one coherent outcome. Split investigations,
  interface decisions, and implementation when they have different acceptance criteria.

## Issue tracking

- Track firmware, preset tools and the companion app in [this fork's issues](https://github.com/tahoma/t3k-diy-euro/issues).
  Use the hardware tracker for board work and the notebook for shared skills and
  coordination. The former roadmap URL redirects for authorized readers.
  Keep the roadmap description and the hardware checkout's `docs/eurorack/roadmap.md`
  and `docs/eurorack/issues.json` synchronized. Look up old issue numbers by
  `legacy_number` in that index. Issue numbers are local to their repository.
- Immediately after creating a GitHub issue in this repository, add its number, linked title, bounded
  outcome and dependencies to the [private roadmap](https://github.com/tahoma/t3k-diy-euro/issues/1)
  **description as part of the same task**. A native sub-issue relationship does not replace that
  description entry. Keep the roadmap and issue index synchronized and add the
  appropriate native sub-issue and blocked-by relationships.
- Separate first-board design from tests that require fabricated or powered hardware. Close design
  issues on reviewable drawings, schematic/layout verification, justified margins, and a named test
  plan. Put the measurements, pass/fail targets and test evidence in separate post-fabrication
  issues blocked by assembly. Those issues gate hardware qualification and release.
- Use the issue's native GitHub **status** as the workflow source of truth: Backlog, Todo,
  In progress, In review, Done, Not planned or Duplicate. Read the native `status` field; open/closed
  state alone does not distinguish these values. Use In progress when work starts, In review when
  its PR is ready for review, and Done only when its acceptance criteria are satisfied and the issue
  is closed as completed. Todo means deliberately queued; dependencies alone do not select work.
- Immediately mirror native status changes in the private roadmap description and both
  hardware indexes as part of the same task. Check the affected rows at
  issue creation, work start, PR opening/readiness, handoff, completion/merge, reopening, deferral
  or duplicate disposition, including GitHub's automatic status changes. Preserve concurrent edits,
  distinguish Not planned from Done, and identify the original issue when marking Duplicate.
  Linked status text is a snapshot, not a live Markdown field. Follow the commands and fallback
  rules in the roadmap's `Status maintenance` section. Read back each write.

## Repository and ownership

- Work in the personal fork, `tahoma/t3k-diy-euro`; `origin` is the fork and `upstream` preserves
  `tone-3000/t3k-diy-pedal`. Use the repository's `tahoma/` branch prefix for new branches.
  Base new branches and PRs for this fork on `tahoma/diy-t3k-euro`. See the
  [branch handoff](docs/development.md#eurorack-integration-branch) for reviews opened before the move.
- Keep the shared overview in `README.md`, inherited pedal documentation in `README-pedal.md`,
  and Eurorack entry documentation in `README-eurorack.md`. During upstream syncs, apply upstream
  `README.md` changes to the pedal README while preserving the fork's shared/variant navigation.
- In Markdown documentation, use spaces to align the leading, interior, and trailing pipe
  separators across each table's header, delimiter, and data rows. Preserve cell content and
  delimiter alignment markers. Apply the same padding in any generator that emits Markdown tables.
- Preserve upstream intake points with immutable annotated tags named
  `upstream/main/YYYY-MM-DD-<short-upstream-sha>`. After each successful integration of a new
  `upstream/main` revision, tag that exact upstream source commit, record the full source SHA and
  integration PR/commit in the annotation, and push the tag explicitly to `origin`. Verify that
  the source is an ancestor of the merged fork and that the remote tag resolves correctly. A fetch
  alone is not an integration; never move published intake tags or use the `v*` release namespace.
  Follow [upstream sync procedures](docs/development.md#upstream-baselines-and-syncs).
- Check branch, HEAD, staged/unstaged state, and relevant files before changing or reusing work.
  Preserve unrelated user or concurrent-session edits.
- Keep the `libDaisy`, `embedded`, and `daisyConvol` submodule pins unless the issue explicitly
  changes a dependency. Record both old/new revisions and compatibility evidence for such changes.
- Fix behavior at the layer that owns it. Avoid compensating for a producer's broken contract in
  every consumer, and avoid editing generated third-party engines for application-level behavior.
- Keep portable DSP/control/format logic separate from board effects so it can be exercised on a host.
- Establish an explicit file/interface ownership boundary when working concurrently.

## Firmware contracts

- Start with the [software bring-up plan](README-eurorack.md). Use the unchanged pedal firmware,
  app and four-slot bank for initial Mono tests on a qualified bench fixture. Exercise the
  encoder on those same four slots in #95. Qualify Stereo separately in #4.
- Follow the hardware project's `interfaces.md` resource map and ADR 0005.
  Coordinate changes to pin assignments, net names and firmware. Run the resource checker from
  the hardware checkout for map changes. Preserve the ADC order, GPIO assignments and gain laws.
  Follow ADRs 0003, 0004, 0006 and 0009 for USB recovery, MIDI reservations, SD deferral and
  startup-only Processor ID.
- Follow ADR 0001 for audio, controls and routing. Preserve the pedal order GAIN, THLD, VOL and
  LOW, MID, HIGH. A patched parameter CV replaces its pot. Restore the current pot smoothly on removal. Share controls across the pair.
  Feed LEFT/MONO to both DSP channels only when RIGHT is unpatched. With RIGHT alone, feed
  silence to the left. With neither input, feed silence to both. Preserve processing tails.
  Each channel's patched gate overrides the toggle while connected. HIGH requests BYPASS and
  LOW requests PROCESS. Unplugging restores the current toggle. Dry audio skips GAIN, gate,
  EQ, NAM, IR and VOL. Light FX only for processing, including processing silence.
- Use ADR 0002 for gain laws, ranges, timing and dry quality. Preserve 10/20 ms continuous
  settling and 1 ms bypass high and low capture during preset work. Measure available-route onset against the 2 ms limit
  and report preset-induced dry time separately.
- Follow ADR 0008 for all 61 fixed
  positions, holes, encoder behavior, CV takeover and persistence. Retain four-slot pedal
  compatibility. Browse without loading. Confirm once per push. Ignore manual gestures while
  patched, including at 0 V. On unplug, keep the active preset, cancel unpublished CV requests
  and discard stale manual candidates. With no active preset, remain dry until a fresh push.
  Restore the successful manual identity on unpatched startup. Only a missing or invalid identity
  permits fallback to slot 1. Persist successful manual activations and same-active manual
  confirmations only. Respect the storage design and implementation gates in #69 and #70.
- Publish only the latest stable preset request coherently to both channels. Retain live bypass
  commands throughout. Keep the active preset recoverable until publication. Allow bounded dry
  routing when exclusive preparation requires it. Report failure and restore the last working
  preset or remain dry when none has loaded. Verify synchronization and timing in #27.
- Use hardware-normalled pot/CV replacement for the six parameter pairs. Match their ranges in #15.
  PRESET instead has an encoder plus protected CV-only A6/D21 ADC at index 6; no ADC is freed.
  Debounce only the manual bypass toggle before source selection, preserving external fast gates.
  Keep all nine presence contacts/routes: PRESET D26 is required for v1 automatic CV ownership;
  the other six parameter and two bypass presence inputs remain reserved and ignored in v1.
  #15/#16/#24 must qualify PRESET insertion sensing including patched 0 V before enabling it for
  the known mono/stereo profiles. Other future sensing/MIDI enablement remains #56. Internal flags
  are active-HIGH 3.3 V with default LOW; bias alone never proves an unqualified jack is unpatched.
- Preserve one firmware image with startup-latched analog `FRONTEND_ID_ADC` on A7/D22/PA5/physical
  header 29 at ADC-array index 7; keep control indices 0–6 unchanged (six parameters plus PRESET CV).
  Required PRESET presence uses D26/PD11/header33. Use a ratiometric divider/profile table with tolerance guard bands and
  invalid rail bands from the fixed 16-code map in `frontend-identification.md`. Preserve
  assigned codes and guard windows; resistor/tolerance qualification remains open. Do not switch profiles
  live, hot-swap front boards or infer unqualified sensing/DSP support from an ID code.
- Always distinguish physical Seed header numbers, logical Daisy `seed::D*` pins, analog `seed::A*`
  pins, and ADC array indices. `DaisySeed::GetPin()` takes a logical pin, not a header position.
- Raw rack CV/gate voltages must go through the approved protected/scaled interface before
  reaching Seed ADC/GPIO. Check normal, overrange, unplugged, and unpowered behavior.
- A patched low gate is an external PROCESS command, not evidence of an unplugged jack. Implement
  bypass source priority through the approved interface; do not infer cable presence from voltage.
- Recalculate input/output calibration from the new analog path. Keep volts, normalized control
  values, dBu, dBFS, and linear gain explicit; the pedal's calibration constants are not Eurorack facts.
- Treat audio state as owned data: independent mutable EQ/NAM/convolver histories per channel,
  with demonstrably immutable model resources shareable. The accepted linked noise-gate detector/
  gain control is an explicit shared-control exception, operating only on currently processing
  channels; it does not permit sharing the remaining mutable DSP histories.
- Keep storage I/O, allocation, filesystem parsing, USB work, display refresh, and blocking logging
  outside the audio callback. Define safe state publication and lifetime across callback/control code.
- Test worst-case CPU/RAM usage, preset transitions, and sustained control traffic for each supported
  processing combination. Compilation and host tests do not prove on-device timing or electrical behavior.
- Coordinate format/protocol changes across firmware, Python tools, browser conversion/flash/sync,
  storage metadata, and fixtures. State version/capacity compatibility and rejection behavior explicitly.
- Use common fixtures for format and calibration comparisons. Check that verification actually
  exercised every fixture; a skipped reference or empty fixture set is not a passing parity result.

## Inherited pedal assets and derived output

- KiCad project/schematic/PCB files and project symbol/footprint libraries are design sources.
  CadQuery scripts and native artwork/Blender assets are sources for their corresponding outputs.
- Gerbers, drills, exported PDFs/BOMs, STEP/GLB exports, textures, and rendered images/video are derived
  where a generator exists. Change the owning source and regenerate the relevant outputs.
- Preserve explicit native binary design inputs where no generator is supplied; loading a committed
  `.blend` verifies that asset can open, not that its creation has been reproduced.
- Keep verification exports separate from tracked hardware exports unless updating those exports is
  part of the issue. Supply installed KiCad libraries and project-relative model paths when checking.
- Run standard ERC/physical DRC and the relevant schematic/PCB consistency checks. Record exclusions
  and dispositions individually; do not silence inherited findings with blanket suppression.
- Include mechanical clearances, panel access, cable strain relief, and connector orientation in
  interface/layout acceptance rather than relying on a product render alone.

## Verify and hand off

- Use the smallest meaningful checks for the changed behavior, then run the issue's required gates.
  Documentation changes need link/content checks; ordinary firmware changes do not need full artwork renders.
- Clean between release and `LOGGING=1` builds: Make does not track flag changes automatically.
  `make clean` removes the entire `build/` directory, including ignored evidence; preserve logs elsewhere first.
- Reuse a passing result only when its relevant branch/HEAD, worktree inputs, dependency pins, flags,
  and tooling match. Rerun when those inputs or the acceptance criteria change.
- Use targeted renders for geometry/material/sprite changes. Run the full 1,095-frame animation only
  for a relevant rendering change or an explicit full-pipeline check; its baseline run took about 37 minutes.
- Report exact commands, revisions, results, warnings, skipped/blocked checks, and artifact locations.
  Do not describe a configured ERC pass as removal of its exclusions, or a host build as hardware validation.
- Keep credentials out of source, issue bodies, logs, and fixtures. Use configuration examples for setup.
- End with what changed, why, verification performed, remaining decisions/limitations, and the next
  issue or interface needed. Keep GitHub blocker relationships and linked documentation consistent.
