# Agent guidance

## Start with the assigned work

- Read the assigned GitHub issue, its blockers, and linked decisions before editing.
- Use [the roadmap](docs/eurorack/roadmap.md) for coordination and dependencies.
- Read [requirements](docs/eurorack/requirements.md), [architecture](docs/eurorack/architecture.md),
  and [interfaces](docs/eurorack/interfaces.md) for the relevant subsystem.
- Use [development procedures](docs/development.md) and the [baseline](docs/eurorack/baseline.md)
  to choose verification and distinguish inherited findings from regressions.
- Read [hardware compatibility](docs/eurorack/hardware-compatibility.md) before selecting or flashing
  a development board; legacy R&D evidence does not change the Seed3 product target.
- Separate accepted requirements from proposals and unresolved decisions. Record a decision's
  rationale, evidence, consequences, and issue link before treating it as an implementation contract.
- Keep each change small enough to explain and review as one coherent outcome. Split investigations,
  interface decisions, and implementation when they have different acceptance criteria.
- Before sending boards to fabrication, update the active CAD, sketches, pinouts and documentation
  in place. Use Git for superseded drafts. Maintain parallel design variants only at the project
  owner's request. Start tracking hardware revisions and compatibility when boards are sent to fab.

## Develop reusable Eurorack skills

- Use [panel fit](.agents/skills/eurorack-panel-fit/SKILL.md) for mechanical layout,
  [jack behavior](.agents/skills/eurorack-jack-behavior/SKILL.md) for input normaling and control
  priority, and [parts sourcing](.agents/skills/eurorack-parts-sourcing/SKILL.md) for BOM counts,
  order costs and alternate qualification. Use
  [KiCad verification](.agents/skills/eurorack-kicad-verification/SKILL.md) for layout,
  mating, rule checks and fabrication output. Use
  [DIY assembly](.agents/skills/eurorack-diy-assembly/SKILL.md) to check installation order,
  access and service before committing to a build. Use
  [power architecture and protection](.agents/skills/eurorack-power/SKILL.md) for supply paths,
  rail budgets, sequencing and backfeed. Use
  [analog audio interfaces](.agents/skills/eurorack-audio-interfaces/SKILL.md) for audio levels,
  loading, headroom, protection and dry calibration. Keep module decisions, dimensions, part choices,
  purchasing rules and CAD adapters in the project.
- When design work reveals a repeatable check, capture the method in the relevant skill and
  test it on this design and a contrasting module. Keep the [review cases](docs/eurorack/agent-skills.md)
  outside the skills so each skill can travel independently.

## Preserve the agreed UX

- Use **GAIN, THLD, VOL** and **LOW, MID, HIGH** as the Eurorack panel legends and preserve the
  pedal's control order. Matching jacks append `.CV`. `THLD` controls the noise-gate threshold. `LOW` and
  `HIGH` are UI aliases of BASS and TREBLE. Preserve the inherited ADC order, GPIO allocation,
  firmware mappings, and gain laws.
- Label the USB-C port `PROG`. Review the horizontal placement below the jack bank in the
  [working bottom-PROG sketch](docs/eurorack/front-panel-sketch.md#working-bottom-prog-layout).
  The top row puts SEL beside the display on Mono and SEL.CV/SEL beside the display on Stereo.
  Use the sketch for exact centers. Mono keeps SEL.CV between IN and OUT in the audio row.
  Both panels use two rows of three pots, with GAIN/THLD/VOL above LOW/MID/HIGH.
  Use the shared vertical row centers and legend baselines in
  [bottom-prog.json](hardware/panel/concept/wide-placement/bottom-prog.json) on both widths.
  Apply vertical balancing or fit adjustments to both panels and check the two stacks together.
  SEL and SEL.CV are panel labels for the preset controls.
- Below the pots, place the parameter CV jacks, EQ CV jacks, audio jacks, and bypass controls,
  in that order. Place the bypass row directly above PROG. Octagons identify bypass gate jacks.
  Keep each FX status LED in the
  row between its vertical toggle and gate jack. Throw up for processing and down for bypass.
  Mount the LED directly to the I/O board with the lens slightly recessed in a plain panel drill.
  Use outlined squares for audio
  inputs and filled squares for audio outputs. Accept partial
  coverage of the outer audio legends by some rack hardware. Place legends below their hardware
  and draw a white, upright 180° arc with flat ends on the faceplate outside the SEL washer. Follow the [working sketch](docs/eurorack/front-panel-sketch.md) for the
  current bypass pair and audio legends. Square the jack housings to the PCB edges and use a
  common orientation for the six parameter pots on each board. Keep the product jack angles
  and shaft centers in sync with the panel art using `tools/check_eurorack_panel_registration.py`.
  #20 verifies front USB fit, packaging, and patched access. See [requirements](docs/eurorack/requirements.md).
- Name the 8 HP Mono panel **euT3K** and the 10 HP Stereo panel **euT3Ks**. Use a
  [shared lowercase cursive `eu` outline](hardware/panel/concept/artwork/eu-prefix.svg) at its
  native size on both faces. Join it to the solid T3K letters. Join a cursive `s` to the lower
  K arm on Stereo. Center both wordmarks and give each panel four rack slots on the fixed
  threaded-strip grid. Use the slot sizes and centers in
  the [wide panel layout](hardware/panel/concept/wide-placement/layout-centers.json).
  Keep the solid pedal letter faces, light lettering on a black field, and regular Arial
  Narrow labels. Follow the [artwork source guide](hardware/panel/concept/artwork/README.md).
  Preserve upstream originals and avoid font substitution. Physical part colors illustrate the layout.
- The six parameter pot/CV controls and PRESET selector are shared across the stereo pair. A patched
  parameter CV replaces its pot; unplugging returns to the current pot with smoothing and no pickup.
  Follow [ADR 0008](docs/eurorack/decisions/0008-61-preset-push-encoder.md): v1 supports 61 stable slots,
  displayed 1–61 (logical IDs 0–60), with a required push encoder and PRESET CV at one preset per
  semitone: center voltage `(display_index-1)/12` V over 0–5 V. Preserve holes and fixed voltage
  identities; there is no separate CV performance bank. Manual turn browses without loading; short
  push requests the candidate. Unpatched startup restores the last successful manual slot (preset 1
  only if no valid saved identity exists). CV removal retains the committed active preset and
  cancels unpublished CV requests. While CV is patched, ignore turns/pushes with no queued actions;
  keep CV requested/active/error indication. On CV unplug, seed browsing from the committed active
  preset and discard the old candidate. With no active preset, stay dry, seed remembered manual/1
  and wait for a fresh push. CW/CCW changes exactly one slot per detent, clamped at 1/61 without
  wrap or acceleration. Same-active push confirms/remembers without reload and cancels different
  pending work. Each physical push confirms at most once; no extra long/double/hold-repeat action
  ships in v1. #71/#72 investigate long-press cancel/acceleration only after #40.
- Accepted issue #6 jack ranges are -5 to +5 V for LOW/MID/HIGH (internal BASS/MID/TREBLE),
  with 0 V flat, and 0 to +5 V for INPUT/GATE threshold/OUTPUT/PRESET. Nominal stereo audio is 10 Vpp with a clean 20 Vpp design
  target and matching fixed dry gain. Rack power is +/-12 V with locally generated digital power,
  without a rack +5 V requirement. See [ADR 0002](docs/eurorack/decisions/0002-electrical-interface-contract.md)
  for accepted specifications and downstream allocations; targets are not physical validation results.
  Preserve 10/20 ms continuous-control settling and 1 ms bypass high/low capture during preset work.
  Audible onset is <=2 ms when the requested route is available; keep live commands during dry fallback
  and measure preset-induced dry time separately. Sixteen preset steps/s is an R&D objective requiring measurements.
- Keep two audio inputs and two audio outputs as real left/right signal paths. LEFT/MONO feeds
  both separate DSP channels only when RIGHT is unpatched. RIGHT-only feeds silence to left and
  the right signal to right; both patched use their own signals, and neither patched feeds silence
  to both. These are input sources, not requirements to zero outputs or clear processing tails.
  Do not downmix or duplicate one processed output as a CPU-budget shortcut.
- Keep two bypass control paths, each with a maintained toggle, status indication, and overriding
  gate input. Patched high requests BYPASS; patched low requests PROCESS, regardless of the toggle.
  Unplugging restores the toggle's current physical position. A short pulse bypasses only while high;
  it does not latch. Follow the accepted table in [ADR 0001](docs/eurorack/decisions/0001-stereo-ux-contract.md).
- Dry bypass skips the `GAIN` drive, noise gate, EQ, NAM, IR and `VOL` level. Turning `VOL` to
  zero must not mute bypass. Follow ADR 0002's dry-gain/quality targets;
  [#17](https://github.com/tahoma/t3k-diy-euro/issues/17) implements and measures analog/converter calibration.
- Follow settled live PRESET CV when patched, including valid 0 V; qualify insertion detection on
  required D26. Unpatched startup restores the last successful manual preset under ADR 0008;
  CV unplug keeps the committed active preset, rather than reloading the prior manual slot.
  Until the first valid preset is ready, route
  dry; a later load failure keeps the last working preset and reports an error. The latest stable
  request wins: superseded loads cannot publish, and returning to the active preset cancels pending
  work without unnecessary reload. Publish the shared preset coherently to both channels while
  retaining each channel's bypass commands.
- Persist only successful manual activations or same-active manual confirmations, never browsing,
  CV changes, CV-unplug retention, failed or superseded loads.
  A valid saved identity whose payload is now unavailable must fail visibly/dry rather than selecting
  a neighboring slot or preset 1. The persistence backend, erase ownership, safe writes during QSPI
  execution, power-loss window and bank-update handling require explicit design; do not assume the
  SDK PersistentStorage helper or spare flash space already supplies a safe settings service.
  #69 selects the backend/hardware contract before #34 freeze; #70 implements it before #28 completion.
- Label the processing LEDs **FX** in both mono and stereo panel designs, retaining L/R identity
  for the stereo pair. A bypass LED is lit while its channel is processing and off while dry/bypassed, including the
  initial fallback; processing silence does not extinguish it. Use a linked noise-gate decision/
  gain envelope across currently processing channels; exclude bypassed channels from the detector
  and leave their dry audio ungated.
- Keep the active preset committed and recoverable while preparing; prefer continuing its processing
  where safe. Required exclusive preparation or activation may use bounded temporary dry routing
  rather than intentional silence, then publish the latest candidate or restore the prior preset
  on failure. This does not assume memory for two engines. Safe synchronization and measured bounds
  belong to [#27](https://github.com/tahoma/t3k-diy-euro/issues/27); the pedal's fixed delay is not a
  synchronization contract. Apply the parameter-independent dry path and latest-request/failure rules.
- Expose the Seed USB-C connection at the panel for routine preset uploads and software-triggered
  updates while the application responds. Forced recovery may require removing the module to use
  the Seed's BOOT/RESET controls. A front REC control or recovery gesture is optional; the required
  PRESET encoder push under ADR 0008 is not assigned a REC function. Prefer the existing T3K/Daisy software-triggered DFU workflow;
  brainstorming physical conveniences does not adopt a custom bootloader or update protocol.
  Follow [ADR 0003](docs/eurorack/decisions/0003-front-usb-updates-and-service-recovery.md).
  Use a stock, factory-terminated PROG extender available as a complete retail assembly in
  single quantities. Mount it directly to the faceplate with stock fasteners and validate
  the selected assembly in #20/#21. Mate and retain the circuit boards first. Plug into the loose
  Seed3 and seat it with the PROG flange free, then fit the faceplate and fasten PROG at the end.
  Verify assembly order, installed cable clearance, and strain relief. In-stack access to
  unplug the internal end is optional.
  After a clean front-panel layout, minimize PCB area lost to PROG before optimizing internal
  placement, connector placement or cable shape. Let the PROG center, Seed3 landing,
  inter-board mates and standoff positions move to achieve that. Route outside the usable
  board area, with a local edge relief sized to the actual stock assembly and mating sweep.
  Keep the rest of each PCB free of USB routing corridors. Compare removed laminate and
  cable keepouts on Processing and each I/O PCB, including any board area lost by moving
  an entire edge. Keep the working ribbon run between the Seed3 socket rows.
  Use 39.8 mm to screen rigid geometry. Check the flexible ribbon's relaxed fit in the rack
  with the real cable and power ribbon fitted. Use the modeled bend to guide assembly
  and check for pinch, abrasion and socket load.
  When the PROG location, Seed3 socket orientation or board mating changes substantially,
  replan the movable circuit groups around the new pin destinations, escape and return paths.
  Treat existing internal placement and copper as drafts. Preserve the clean panel layout
  while adjusting individual centers where that improves usable PCB area.
  Review the interboard mates, positive retention and standoff access with the faceplate
  layout and full seated cable path. Resolve that geometry before final circuit placement.
  Establish the inter-board connections, support and assembly motion before detailed circuit
  placement and routing. Then group parts by circuit and provide escape space and return paths.
  Use the [shared under-Seed placement and seating study](docs/eurorack/usb-c-adapter.md#shared-mechanical-placement-and-seating)
  for the working Mono and Stereo floorplan.
- Follow [ADR 0004](docs/eurorack/decisions/0004-midi-expansion-reservation.md) for future MIDI.
  These allocations use logical J1/J2 contacts. Cross-check them against
  [the logical pinout and physical J1/J2/J3 map](docs/eurorack/dev-v1-board-interface.md#draft-numbered-pinout).
  Route the conditioned receive signal on J1.27 to USART1 RX / PB7 / D14 / Seed H15.
  Route independent active-HIGH plug detect on J1.29 to PC12 / D6 / Seed H7, with core default LOW.
  Keep all existing CV and bypass presence routes. V1 reserves these two internal signals. A future
  I/O board supplies the isolated TRS receiver and external protection using switched CTRL_5V and
  DGND. #55 gates #34, #14 reviews future receiver power, #39 measures the actual carrier,
  and #56 owns MIDI firmware/control behavior. Keep USART1 RX-only and the USB CDC updater intact.
- Follow [ADR 0006](docs/eurorack/decisions/0006-defer-sd-expansion.md): SD is deferred beyond v1.
  Release D1–D6 and D25 plus SD inter-board contacts/routes; omit the socket, panel opening, card
  keepouts, media-power allowance and backend. Later SD work follows #40 through #22/#33 and may
  require a processor-board/connector revision. The encoder and MIDI reservations use released pads.
- Follow [ADR 0008](docs/eurorack/decisions/0008-61-preset-push-encoder.md): require D3/D4/D5
  for encoder A/B/push and D26 for PRESET CV presence; #20 still selects/qualifies the actual part.
  Use existing J1.6/J1.7 I²C for platform expansion and keep DGND returns. Keep J1.28/D2 and
  J1.30/D25 as generic GPIO; D1 remains spare on Processing. Retain standalone Dev v1 bench access.
- Follow [ADR 0009](docs/eurorack/decisions/0009-processor-id-on-spi-select.md) for Processor ID.
  Provide local D25/A10 bias and coding-resistor footprints in the first Processor layout and
  carry `EXP_GPIO_D25` to J1.30 for optional GPIO use. A fitted bias with the coding resistor DNP
  defines Processor ID `0x0`. Future decoding is startup-only and leaves the A0–A7 scan and
  front-end code table intact. Qualify startup loading and partial-power behavior before using J1.30.
- Follow UX-27/UX-28 in [requirements](docs/eurorack/requirements.md) for hobbyist hardware.
  Verify and record the exact stocked retail SKU, minimum order and price before designing a
  fitted part into the board or panel. Check stock at the selected size and configuration,
  quantity-one ordering and the delivery region for assemblies such as PROG. Verify stack-setting
  parts in prototype quantities at a major authorized parts distributor or the manufacturer's
  regular direct store. A specialty reseller or marketplace listing alone does not establish
  supply. Use drawings or measured samples to establish installed and assembly envelopes
  before fixing the stack geometry. Compare cash outlay for 1–100 builds and assess supply
  for 1–1,000 builds using actual part counts. Screen out parts that require
  contacting the manufacturer to confirm availability, pricing, minimum order or the drawing,
  unless the project owner approves an exception. Keep all fitted connectors, jacks, knobs and
  other mechanically loaded parts through-hole. Dev v1 may use the same hand-solderable SMT
  components as Dev v2 and the product boards in any matching circuit. Prefer common parts
  where they improve supply, and preserve device characteristics, pin functions and the test
  configuration. Fit the shared PCA9531D display driver U1230, AO3400A digit-select MOSFET
  Q1232 and SN74LVC1G98DBVR SEL.CV rail-qualification gate U1107 on the front face.
  Specify sockets for retained DIP sites in the purchasing BOM and assembly views. Show
  retained DNP DIP sites as empty sockets. Keep dual lands at bench tuning sites and where they provide
  useful assembly options. A shared product SMT footprint can be used on Dev v1 at other
  positions after placement and sourcing review. Place all assembled
  components and alternate lands on the front face. Resolve both options during
  placement, with room for the component bodies and separate solder-mask openings. Use centered 1206 lands
  across the Dev v1 Panel ID resistor bank and as the default on the other axial resistors.
  Orient capacitor SMT lands at 90 degrees to the plated leads. Center radial ceramics and
  offset the polarized can pattern where needed to keep mask openings separate. Use the part drawing for
  polarized SMT cans. Revisit placement or routing to clear the standard lands, and document
  any remaining footprint exceptions. On Dev v2 use SMT-only at equivalent Mono v1 or
  Stereo v1 SMT-only circuit positions. Keep the circuit values, bench isolation and probe
  access. Preserve through-hole at mechanical and product through-hole positions. Fit one
  part per reference.
  Keep both lands for dual-land Dev v1 diodes. Keep the plated holes and independent
  mask openings. Tie each cathode and anode to its matching schematic pin and mark polarity
  for either assembly choice. Select the alternate by circuit function, including leakage for
  SEL.CV and thermal and reverse-current behavior for power rectifiers.
  For the product candidate in [ADR 0011](docs/eurorack/decisions/0011-single-product-v1-layouts.md),
  default electrically suitable nonmechanical parts to hand-solderable SMT on F.Cu for Processing
  and B.Cu for Mono and Stereo. Insert retained through-hole parts from the opposite face where
  the footprint and mechanical envelope allow it so the solder joints are accessible from the SMT
  face. Keep connectors and mechanically loaded parts through-hole. Track J1/J2/J3 solder access
  against the mated stack and document remaining placement, electrical or assembly exceptions.
  Use 0603 or larger passives and verify IC package and rework access individually. Use SMT
  population at verified dual-land product resistor sites and give each product capacitor one
  footprint. Verify actual parts, placement and routing in native CAD before BOM selection.
  Follow [ADR 0010](docs/eurorack/decisions/0010-dual-land-passives-and-four-layer-routing.md)
  for the preferred circuit-board stack. From top to bottom, use F.Cu for components and signals,
  In1.Cu for ground, In2.Cu for power with opportunistic ground fill, and B.Cu for signals.
  Lay out the In2.Cu supply domains first. Use spare copper for ground, including AGND under
  rear-layer analog routes where useful. Review reference continuity at plane boundaries and
  signal vias. Document any necessary inner-layer signal escape and its return path before
  fabrication. Keep ICs and mechanical parts under their separate package rules. Run
  `tools/check_dev_v1_packages.py` with KiCad's Python alongside schematic parity before publishing
  a Dev v1 layout. Get project-owner approval for the product BOM and PCB freeze.
  Favor board-mounted connections and preterminated plug-in cables to minimize flying wires.
  Use complete off-the-shelf cable assemblies for prototypes and kits. Do not specify custom
  cable lengths or terminations, even when a vendor can make them using existing tooling.
- Check with the project owner before adopting or budgeting any extra custom-fabricated part,
  tooling, or paid fabrication step beyond the planned PCBs and faceplates, including for prototypes.
  Show the stock-hardware option, one-off setup and tooling costs, minimum order and actual cash
  outlay for one and five builds, and the equipment and work the builder would need. Keep the
  proposal and its costs outside the baseline BOM until approved.
- Add each Eurorack component considered for the design to the [component datasheet index](docs/eurorack/component-datasheets.md)
  with its exact part number when known, datasheet or drawing link, and intended use. Move the
  entry to Finalized parts at the top when the part is selected and link the recorded decision.
- Record each sourcing substitute by component class in the [BOM alternates register](docs/eurorack/bom-alternates.md).
  Include both exact manufacturer part numbers, applicable boards or reference designators,
  evidence and qualification status. Record another supplier for the same part as a source option.
- Keep diagrams, renders, and photos created for Eurorack design documentation in the repo.
  Preserve editable drawing sources and a rendered preview when available. Link figures and
  fit-test photos from the document that records the design or measurements.
- Apply the [front-panel print dimensions](docs/eurorack/panel-print-requirements.md) to
  actual vector ink geometry. Verify the exported art and an actual-size print with the
  candidate hardware before panel release.
- Power must follow the agreed Eurorack electrical interface and measured power budget.
- Build **8 HP euT3K Mono** as the initial MVP using the pedal's single-channel DSP
  architecture. Qualify the **10 HP euT3Ks Stereo** processing profiles separately in
  [#4](https://github.com/tahoma/t3k-diy-euro/issues/4). Use the evolving
  [front-panel sketch](docs/eurorack/front-panel-sketch.md) to discuss layout early and update it as
  component/display/SD decisions develop. Keep assumed envelopes and packing conflicts visible;
  #20 owns final component, cable/hand clearance, board-stack and manufactured-width validation.
- Start hardware bring-up for 8 HP euT3K Mono with the unchanged pedal firmware,
  companion app, and four-slot bank on a verified, pedal-compatible bench fixture.
  Then verify the push encoder on the same four slots with the existing app in
  [#95](https://github.com/tahoma/t3k-diy-euro/issues/95). Keep expanded presets,
  target negotiation, and Eurorack UI changes tracked for later iteration.
  See the [bench plan](docs/eurorack/dev-v1-board-interface.md#first-mono-audio-with-the-pedal-firmware)
  and [#7](https://github.com/tahoma/t3k-diy-euro/issues/7).
- Follow ADR 0002's retained musical transfer functions, gate LOW/HIGH bounds, loading, +/-15 V
  input fault envelope and dry-audio quality targets. Component-dependent trip points, calibration,
  power budgets, measured preset-handoff bounds, display and storage remain with their named owners.
  Accepted UX in ADR 0001 and electrical targets in ADR 0002 are implementation contracts.
  Do not invent defaults silently.
- Use the architecture/performance issue to decide supported stereo processing combinations.

## Repository and ownership

- Immediately after creating a GitHub issue in this repository, add its number, linked title, bounded
  outcome and dependencies to [roadmap issue #1](https://github.com/tahoma/t3k-diy-euro/issues/1)'s
  **description as part of the same task**. A native sub-issue relationship does not replace that
  description entry. Keep `docs/eurorack/roadmap.md` and `docs/eurorack/issues.json` synchronized,
  and add the appropriate native sub-issue and blocked-by relationships as well.
- Separate first-board design from tests that require fabricated or powered hardware. Close design
  issues on reviewable drawings, schematic/layout verification, justified margins, and a named test
  plan. Put the measurements, pass/fail targets and test evidence in separate post-fabrication
  issues blocked by assembly. Those issues gate hardware qualification and release.
- Use the issue's native GitHub **status** as the workflow source of truth: Backlog, Todo,
  In progress, In review, Done, Not planned or Duplicate. Read the native `status` field; open/closed
  state alone does not distinguish these values. Use In progress when work starts, In review when
  its PR is ready for review, and Done only when its acceptance criteria are satisfied and the issue
  is closed as completed. Todo means deliberately queued; dependencies alone do not select work.
- Immediately mirror native status changes in the Status columns of roadmap issue #1's description
  and `docs/eurorack/roadmap.md`, as part of the same task. Check and refresh the affected rows at
  issue creation, work start, PR opening/readiness, handoff, completion/merge, reopening, deferral
  or duplicate disposition, including GitHub's automatic status changes. Preserve concurrent edits,
  distinguish Not planned from Done, and identify the original issue when marking Duplicate.
  Linked status text is a snapshot, not a live Markdown field. Follow the commands and fallback
  rules in the roadmap's status-maintenance section; verify status writes by reading them back.
- Work in the personal fork, `tahoma/t3k-diy-euro`; `origin` is the fork and `upstream` preserves
  `tone-3000/t3k-diy-pedal`. Use the repository's `tahoma/` branch prefix for new branches.
  Base new Eurorack branches and PRs on `tahoma/diy-t3k-euro`. See the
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

## Hardware and firmware contracts

- Open each main Eurorack KiCad schematic on a **Board overview** with working links to its
  circuit sheets. Keep circuit details on named child sheets. Use a consistent order for equivalent
  I/O sections, with bench-specific names on Dev v1 where appropriate. Keep standalone bench
  prototypes and optional adapters in their own projects.
- Use landscape US Letter (8.5 × 11 in) for Eurorack schematics so they print at actual size
  on a home printer. Use one paper size for the full hierarchy, including the overview and all
  child sheets. If a layout requires more space to stay legible, use a larger standard US size
  throughout the project and record the choice in the hardware project index.
- Draw local circuit networks with explicit wires and junctions so a reader can follow the signal
  path, feedback, biasing and protection on the sheet. Group related parts and use visible branches
  for their shared nodes. Use hierarchical ports and net labels primarily for sheet boundaries,
  common supply rails, and the occasional long connection that would otherwise obscure the circuit.
  Keep useful test-point and interface net names on the drawn network. For redraws, compare the
  project netlist and run ERC to verify the pin connections and named interfaces.
- Put a silkscreen reference next to every through-hole component on the DIY assembly faces.
  On the SMT assembly faces, prioritize IC and test-point references. Add other SMT references
  where their printed labels fit. Identify any reference that needs to use the assembly drawing.
  Keep the printed glyphs outside the courtyards of all parts on that face, including their own
  part and either approved stuffing option. Check fitted bodies that extend past their footprints,
  such as the Seed3 over its sockets. Verify the plotted glyphs against the assembly geometry,
  solder-mask openings and silkscreen clearance rules.
  Place a dot, triangle or bold asymmetric corner beside the IC's actual pin-1 corner where it
  remains visible with the part installed. Place a silkscreen bar beyond the end of the land
  corresponding to the band or polarity mark on the part. Give each stuffing option a clear cue.
  Compare the plotted marks with solder-mask openings and neighboring fitted bodies or sockets
  on the assembly face.
- Print the board name and version prominently and add a light-filled, labeled S/N field
  for a fine-tip permanent marker. On product PCBs use the face opposite the SMT assembly
  face: Processing B.SilkS, Mono and Stereo F.SilkS. Keep the marks clear of the fitted
  hardware and mask openings. Mark the I/O boards before fitting the faceplates.
- Build Dev v1 as one bench PCB with the Seed3, two-digit display and the Mono/Stereo I/O
  superset. Use onboard circuits, jumper disconnects and probe posts for section tests.
  Bring every otherwise unused Seed3 socket signal to a through-hole bench header.
  Group the four SPI-capable spares with DGND and switchable Seed digital 3.3 V on J8.
  Keep the eight reserved presence signals and grounds on J9. Leave JP2 open for first power.
  Keep keyed connectors for external power or the optional 3.3 V I²C accessory bus.
  Use the [dedicated KiCad project](hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pro), retain the
  Seed-side signal names and domains, and provide all 16 panel-ID settings, default-open section
  shunts and accessible male-header probes. Start with isolated bench power and stock left
  audio plus USB via the Seed3 port. Add four-slot encoder testing in #95 and stage right audio,
  CV and bypass with individual isolation. Keep design verification in #108 and fabrication,
  assembly and powered bench qualification in #109.
- Keep Dev v1, Dev v2, Processor v1, Mono v1 and Stereo v1 design work moving in parallel.
  Before ordering Dev v1 boards, verify that the intended Processing, Mono and Stereo designs
  can be built in prototype quantities. Review a reference-complete product BOM with exact retail
  order codes, available small quantities and documented mechanical fit. Carry the selected
  product circuitry and active devices into Dev v1 so its bench results qualify those choices.
  The [fabrication waves](docs/eurorack/fabrication-waves.md) start with Dev v1 and continue
  through Dev v2 + Processor v1, euT3K Mono and euT3Ks Stereo. Apply earlier build findings
  before releasing the next package. Keep physical milestones and purchase authorization
  separate from design acceptance.
- Develop one v1 product layout in each existing Processing, Mono and Stereo project.
  Use the [routed two-board layout](docs/eurorack/two-board-cv-feasibility.md). Keep only
  the current layout in this tree. Use Git for superseded drawings, generators and fit
  studies. In Dev v2, account for the common parts on Processing v1 and populate only the
  fixture's sections on the I/O board.
  Show unplaced parts and clearance conflicts before choosing final parts and circuit domains.
- Use the same active devices, values and electrical topology in each bench circuit intended
  to validate a product circuit. Keep bench shunts, probes and alternate sources outside the
  matching block. Record the exact shared candidate and any unresolved product placement.
  Report results by tested circuit and part revision.
- Seat the factory Seed3 headers in two separate through-hole 1 × 20 female socket strips.
  Qualify factory pin engagement and PROG clearance with the selected stock parts before freezing
  the Processing board.
- Use the same [through-hole direct mating interface](docs/eurorack/dev-v1-board-interface.md)
  for Mono v1, Stereo v1 and processor-mated Dev v2. The working floorplan assigns all 50
  logical J1/J2 contacts to physical J1/J2/J3 (22/14/14). Preserve the signal identities and
  returns when assigning pads. Place the M2 retainer at panel-relative X+6.35/Y40.90 mm.
  Mate Mono and Stereo on B.Cu. Mate Dev v2 on F.Cu so the Processor sits above the bench
  fixture. Reflect the connector, same-number pad and support positions across x = 114 mm in
  the native board frame.
  Keep bench probes and the four insulating feet accessible with the Processor installed.
  Provide matching board-to-board mounting holes and copper clearance for stock fasteners
  away from the mating bodies. Use at least one fastened standoff per stack for positive retention.
  Spread support across the stack. When mates support three corners, use a single
  fastened standoff, preferably at the fourth corner if it fits. Verify tool access,
  contact engagement and board deflection before release.
  Track the passive inter-board coupon design in #110 and physical mating, clearance and continuity
  checks in #111. Design Dev v2 in `hardware/eurorack/dev-v2/` under #112.
  Fit a single 2.7 kΩ coding resistor for front-end ID `0x3` on Dev v2.
  Use Dev v1's selector or Dev v2 resistor rework for alternate ID experiments.
  #128 owns powered exercise of that fixture and Processor v1.
  Run `tools/check_dev_v2_mating.py` in KiCad's Python environment after editing trial
  connector footprints, locations or support holes.
- Keep rack power, the left codec audio stage, encoder bias/filtering and Seed-side bypass
  pull-ups on the processor in the mated stack. Dev v2 and Stereo carry the right audio stage
  and its bypass receiver on their I/O boards.
  Hardwire the regulated rack supply through its protection diode to Seed3 VIN and connect
  Seed3 H18 directly to the left output stage. Keep the VIN source selector JP80, Seed VIN
  isolation JP1, and two-pin left codec output isolation JP201 on standalone Dev v1 only.
  Use the Seed3 command and codec paths for processed and dry audio on Dev v1 and Dev v2.
  Keep jack normaling, gate qualification, physical controls and ID coding on the I/O boards.
  Follow the inter-board pinout for panel power, left rack-level audio and right codec-level
  audio. Verify processor-side CV conditioning in the shared single-sided SMT layout and
  check safe analog signal and supply domains before freezing the interface.
- Use the current v1 [resource map](docs/eurorack/interfaces.md#seed3-resource-allocation) and
  [ADR 0005](docs/eurorack/decisions/0005-seed3-resource-allocation.md) for schematic and firmware
  design. Track received-module checks in #80 before fabrication-package approval in #37 and
  assembled-carrier verification in #81 before bring-up completion in #39. Update any affected
  schematic, firmware and documentation together when the map changes.
  Run `python3 tools/check_eurorack_resources.py --self-test --check`
  after changing the machine map, and regenerate its marked table with the checker's `--table` output.

- Use hardware-normalled pot/CV replacement for the six parameter pairs; match their ranges in #15.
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
  invalid rail bands from [the fixed 16-code map](docs/eurorack/frontend-identification.md). Preserve
  assigned codes and guard windows; resistor/tolerance qualification remains open. Do not switch profiles
  live, hot-swap front boards or infer unqualified sensing/DSP support from an ID code.

- On Dev v1, preserve the product display protocol and the SEL.CV panel-flag and shared
  rail-qualification circuit. Each ordinary parameter ADC selector connects the Seed pin to its
  protected receiver on 1–2 or to a 47 kΩ bench pull-down on 2–3. Use power-off shunt changes
  and one shunt per three-pin header. Qualify display and CV behavior on hardware in #109.
- Keep the interface document authoritative for pin allocation, signal units/ranges, jack normaling,
  and control priority; update schematic/net names and firmware mappings together when they change.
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

## Source assets and derived output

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
