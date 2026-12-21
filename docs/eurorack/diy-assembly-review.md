# DIY assembly and service review for Mono and Stereo

[Issue #186](https://github.com/tahoma/t3k-diy-euro/issues/186) ·
[Assembly skill](../../.agents/skills/eurorack-diy-assembly/SKILL.md) ·
[Practice cases](agent-skills.md#diy-assembly-and-serviceability)

**Rehearse faceplate removal and refitting before soldering the controls.** The 8 HP
euT3K Mono and 10 HP euT3Ks Stereo use the plate to set control heights.
It then comes off to expose the board attachment and admit the loose
PROG flange. The modeled bypass levers block a straight lift at either
detent. Stereo has two levers to manage at once. Try a controlled
near-center hold with the actual controls. Do not commit to the soldering
order until removal and refitting both work without prying.

**Rehearse service before closing the optional cable guide.** In the model
a closed loop catches the cable early in the Seed3 withdrawal stroke.
Demonstrate access to release and replace it with the stack still seated.
Use the untied build as the control.

This is a desk review of the [development snapshot](#evidence-and-replay).
All dimensions below are in mm. No parts were ordered, boards changed,
fixtures fabricated or physical tests run. The steps are an unpowered trial
plan. The product layouts still need routing.

## Fit checks for both panels

### Can the plate pass the levers?

Take Y positive down from each component axis. The
[panel generator](../../hardware/eurorack/front-panels/generate.py) and
[compact switch model](../../hardware/eurorack/3d-models/switch_encoder_models.py)
in the reviewed development tree give the following screen.

- The keyed hole spans −2.475 to +2.075 in Y. The down-facing flat removes
  0.400. The lever tip radius is 1.270. At 25° the center moves
  `(9.40 − 1.27) × tan(25°) = 3.791` from the axis. At its widest section
  the tip reaches 5.061 from center.
- The tip center is `5.59 − 0.80 + 8.13 = 12.92` in front of the seated
  plate back. With 1.60 FR-4, the center crosses the plate thickness at
  lifts of 11.32–12.92. The six pot shafts reach 15.00 and SEL reaches
  17.62 relative to the same back datum. They still constrain this motion.
- Each nominal Ø6 shaft with 4.5 left across its flat contains at least
  a centered Ø3 core at any clocking. Even counting only that core,
  a Ø7.50 opening allows at most ±2.250 of panel shift. The full
  circular projection allows only ±0.750. Use the generous bound to
  test whether translation alone can solve the interference.

| Simultaneous constraints       | Required plate shift at tip crossing  | Minimum shortfall |
| ------------------------------ | ------------------------------------- | ----------------: |
| FX up and one shaft core       | At most −2.586 versus at least −2.250 |             0.336 |
| Bypass down and one shaft core | At least +2.986 versus at most +2.250 |             0.736 |
| Stereo SW1 up and SW2 down     | At most −2.586 and at least +2.986    |             5.572 |

These are projection conflicts for a parallel plate without rotation at the
modeled positions. The opposite detent uses the same throw magnitude.
Actual travel and a tilted path remain unverified. At zero panel shift, the
8.970 tip-center arm gives limits of approximately 7.72° toward FX and
5.15° toward bypass before tolerances. These are bounds at the tip only.
Moving through center moves the crossing outward to 13.760 from the seated
plate back. Check the whole lever, bushing flat, nut and LED path again.

**Bench decision.** Support the loose I/O board and hold each control at its
final height. Try the bare plate, then the rear shims, nut feed and driver
separately. Check whether the levers can be held near center without loading
the solder terminals. Assume no stable center detent. Try both Stereo levers
together. Record who supports the board and which hands remain for the plate
and loose hardware. If this cannot be done repeatedly, stop. Trial a controlled
angled path on loose parts and recheck every opening before accepting it.

### Load paths and tools

| Location               | What sets the position or takes the load                      | What to measure before closure                                                                  |
| ---------------------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| RV701–706              | Body seated at the PCB, bushing clamped at the plate          | Check both tabs, washer bearing, free rotation and knob-to-panel gap.                           |
| SEL SW31               | Rear ring between raised shoulder and plate carries push load | Check concentric seating, engagement, push travel and PCB movement.                             |
| Patch jacks            | Shoulders seat at plate back, nuts at front                   | Hold the 1.00 body lift. Inspect the nominal 0.90 tail and verify nut fit and full plug travel. |
| SW1 and Stereo SW2     | Keyed bushing and rear shim carry toggle load                 | Check shim seating and actual pin projection before solder.                                     |
| D1200 and Stereo D1210 | PCB leads set lens height, panel hole guides it               | Gauge a 0.25 recess. Check polarity and clearance through plate movement.                       |
| DS1230                 | Direct I/O mounting locates the display                       | Verify pin 1, window alignment, both digit sight lines and clearance to J1.                     |
| PROG                   | Flange and stock screws carry external plug forces            | Check the plug seats fully and the lead stays relaxed at the Seed socket.                       |
| Internal stack         | Three mates locate the boards. M2 retains the relaxed stack.  | Measure spacing at each mate and support. Check bow and screw engagement.                       |

Use the [control stack study](front-panel-z-stackup.md) and the
[panel fit method](../../.agents/skills/eurorack-panel-fit/SKILL.md).
All spacers, washers and tool envelopes below are trial inputs.

- **SEL bearing.** The modeled Ø8.30 raised shoulder and Ø8.10 ring bore
  overlap by only 0.100 radially when centered. The bore can move 0.550
  around an M7 thread. Check the actual chamfer, locating feature, ring
  eccentricity and rocking under push. The 2.38 ring, 1.60 plate, 0.50 washer
  and 2.00 nut leave 0.52 nominal thread before runout. The adverse
  [fit calculation](panel-fit-review.md) leaves −0.065. Capture and recenter
  the ring at every refit. Check a driver over the 16.02 exposed shaft.
- **Toggle hardware.** The 0.80 rear shim changes the calculated shortest
  pin projection from −0.42 to +0.33. Its Ø8 outside edge clears the
  Ø2.25 lens in projection by 0.735 on Mono and 0.275 on Stereo before
  registration error. Check the wider LED body at its own height. A closed
  coaxial driver passing a detented tip needs over 10.12 clear diameter
  there. Try a suitable side approach or supported lever position. Confirm
  the actual nut can be fed and counterheld without dragging the switch.
- **Pot tool access.** With adjacent Ø12 washers in place, the in-row
  pitch limits a centered driver to Ø13.64 on Mono and Ø18.50 on Stereo
  before allowances. Check the real outside diameter, socket depth over
  13.40 exposed shaft, adjacent rows and tool swing. Install knobs last.

## Proposed build sequence

Use the selected finished plate for the trial. Keep rack, USB and all other
sources disconnected. Collect the face-specific assembly drawings, actual
controls, loose plug samples, meter, calipers, feelers, straight key, nut
tools, inspection light and labeled trays for each side. Rehearse without
solder before any irreversible step.

1. **Identify and orient.** Mark and photograph all three board types before
   hiding the I/O fronts or dressing the rear cable. The Processing serial
   field in native B.SilkS is centered at (114.600, 123.000). The development
   placement text still says X111.600. The modeled seated jacket overlaps
   about 0.759 of the field in rear projection. Verify readable marking
   after closure. Photograph pin 1 of J1–3 before the housings hide it.
   Check IC dots, diode bands, polarized capacitors, display and LED
   orientation against the pads and assembly drawing.
2. **Populate each board separately.** Follow
   [ADR 0011](decisions/0011-single-product-v1-layouts.md). SMT faces inward
   on I/O B.Cu and Processing F.Cu. Inspect the paste openings and parts
   against the actual stuffing list. Check both sides before fitting tall
   neighbors. Insert J30 and J5 from the Processing rear. Verify both
   straight J30 rows, open sockets and the key and stripe at J5.
3. **Leave space for the iron.** J1–3 tails emerge opposite the SMT face on
   each board. So do Mono Q1/U1101/U1106 and Stereo Q1100/Q1101/U1100/U703.
   Solder, inspect and trim Stereo Q1100 before RV703. Rehearse J1 before
   DS1230 and RV701, and Stereo J3 before J27. Check the subsequent joints
   from the other face as well. Inspect the joints in the table below.
4. **Use the plate temporarily.** Hold 10.00 from plate back to I/O front.
   Dry-locate the controls, rings, key flats down and LED lenses. Check
   jack tabs, display alignment and shaft travel. Once the complete removal
   trial succeeds, tack at the supported heights, inspect, finish and trim.
   Support the I/O board before removing the front nuts and temporary plate.
   Account for every rear ring, shim and washer. Verify the contact states
   and accessible test points before they face Processing.
5. **Thread and mate.** First try without a tie. For the separate MT1 trial
   follow [the guide sequence](#cable-and-service-trial). Align J1/J2/J3
   physically, 22/14/14 contacts, Processing front to I/O rear. Check offset,
   reversal and pin entry across all three before engaging. Measure the
   unloaded gap of 10.40 ±0.05. Check the M2 spacer, any shim, head height,
   thread depth and counterhold. Trial the straight 1.3 key at both ends.
   Tighten only after full seating, with no screw force used to close the gap.
   The plate will cover the front and the Seed will cover the rear screw.
6. **Seat the processor module.** Plug P2 into the loose Seed3. Feed the
   CAB-15455 flange P1 from the open lower edge with its ears ahead of
   the I/O board. Keep it free. Align both Seed rows with J30, USB toward
   the lower edge. Support the boards, guide the bend behind Processing
   and seat both rows evenly without pulling the receptacle.
7. **Refit the plate.** Restore the rear hardware and repeat the proven
   lever passage. Start all panel nuts loosely. Seat the plate evenly
   before final tightening with the verified hardware limits. Check bow,
   lens recess, key alignment, full SEL push and shaft freedom again.
   Attach P1 last with its stock screws. Check relief and strain at both
   ends before securing an optional guide. Fit knobs after tool access.

### Where to rehearse soldering

Both I/O layouts changed during this review. The final snapshot clears
all seven opposite-face courtyard incursions and the tangency
in the [previous check](kicad-layout-review.md#soldering-probes-and-ink).
Fresh stencil exports also clear all five earlier paste/via conflicts.
The following positive gaps are between plotted solder openings and
neighboring courtyards. They do not include the fillet, iron or tool angle.

| Board and solder face | Joint and neighbor               |          Gap | Rehearsal                                                  |
| --------------------- | -------------------------------- | -----------: | ---------------------------------------------------------- |
| Mono B                | J704.TN to R3712                 |        0.050 | Check the normal tab with the resistor fitted.             |
| Mono B                | J704.T to C1102, J702.S to R1222 | 0.195, 0.245 | Verify tip and sleeve rework without heating the neighbor. |
| Stereo B              | RV703 tab to U704                |        0.018 | Check access along the rounded corner of the tab land.     |
| Stereo B              | RV702 and RV701 tabs to U1230    | 0.101, 0.230 | Rehearse soldering and wicking beside the display driver.  |
| Stereo F              | Q1100.1 and .2 to RV703          | 0.150, 0.210 | Check completed fillets and pot seating before clamping.   |
| Stereo F              | J3.13/.14 to J27                 |        0.205 | Check both the mate tails and access to the gate jack.     |
| Processing F          | J5.9 to D2900                    |        0.180 | Check inlet alignment and iron clearance at the diode.     |

Both RV705.1 lands are now 1.60 × 1.80 ovals. The nearest end-cap
center is (116.50, 63.65) in board coordinates. Against the Ø5.90
reservation centered at (120.35, 62.90), nominal reserve is
`hypot(3.85, 0.75) − 0.80 − 2.95 = 0.172`. Recheck with the actual
fillet, shim diameter, registration error and tool. The original
rectangular land had zero reserve.

Inspect the I/O sides before mating. The Processing outline projects
over all 11 Mono rear test points and 17 of 21 Stereo rear points in
the [access study](kicad-layout-review.md#soldering-probes-and-ink).
Check reach directly on the revised hardware. Use a supported separate
board for diagnosis if a tool would have to enter the mated gap.

## Cable and service trial

**Baseline first.** Outside the rack, use the relaxed cable without the
optional guide. Check both ends and the harness through seating and lifting.
Then repeat with the same hardware and the guide. The
[USB study](usb-c-adapter.md) in development adds MT1 on Processing.
This is a guide trial, with no demonstrated strain relief rating.

1. **Before mating.** Inspect the two 1.80 × 3.80 unplated slots. At native
   (101.50, 124.50) feed the trial PLT1.5M-C from Processing rear to front,
   returning through (96.90, 124.50). The modeled maximum strap has only
   +0.128 centered corner clearance. Check finished edges and feed without
   scraping. Leave the lock inboard, tail free. Check the return over Mono
   U1105/U3 (+3.625 modeled) or Stereo SW1/D1200/Q1200 (+4.825 assuming
   0.80 LED lead trim). Measure actual lead ends, bow and lift.
2. **During seating.** Hold the free tail outward, 1.00 beyond its installed
   path, away from the jacket. The modeled sweep gives +0.756 to the open
   strap and +0.723 to the lock gauge. Service needs space outside the case.
   The 7 mm stroke can take 51.007 behind the plate.
3. **Before latching.** Show a protected cutter approach on a sacrificial
   loose mock-up, with room to retrieve the head and entire band. Check
   actual ratchet pitch and springback. Only then try the closed, loose
   guide after final seating. Keep the lock inboard, trim toward the center
   and capture the offcut. The +0.216 minimum installed strap-to-jacket
   gap cannot establish clearance for a cutter. Check the outer bulge with
   neighbors, especially Mono (+0.225 inside its panel versus +5.305 Stereo).
4. **Before lifting.** A reversed seating sweep with P1 fixed and the loop
   closed finds the first overlapping 0.1 mm samples below. At 1.40 lift
   even the shorter modeled 5.505 pin insertion leaves 4.105 engaged.
   Do not lift to create cutter room. Free the guide with the assembly
   supported, recover every piece and hold remnants clear. If release
   cannot be protected, leave the guide off the trial and revisit retention.

| Facing gap | Last sampled clear lift | First overlapping lift | Gap at 7.0 lift |
| ---------: | ----------------------: | ---------------------: | --------------: |
|      10.35 |                     1.2 |                    1.3 |          −1.702 |
|      10.40 |                     1.2 |                    1.3 |          −1.673 |
|      10.45 |                     1.3 |                    1.4 |          −1.645 |

The model imposes one path. Actual cable mechanics remain unmeasured. At 10.35
the 1.2 sample clears by just 0.003. Treat release as the first step.
Demonstrate threading a fresh guide too. If the hidden return is unreachable
after closure, budget full separation and remating even for guide replacement.

### Mounted use and rack removal

- **Patch all 10 or 13 jacks.** Fit both neighbors, representative straight
  and right-angle boots and the host cable. Operate all six knobs and SEL
  through rotation and push. Check both digits, FX visibility, toggle travel,
  plug release and room to grip PROG without twisting the flange. Stereo SW1
  and SW2 sit directly below the inputs. At FX up the tip clears a Ø12
  input access circle by only 2.589 in projection, versus 4.517 on Mono
  with 6.46 lateral offset. These are hand-space estimates. Test boots,
  fingertips and plug removal with neighboring controls untouched.
- **Check J5 before installation.** Trace the disconnected ribbon end to end.
  Key toward −X, bottom pins 1/2 at native Y73.58 carry −12 V, 3–8 DGND,
  top 9/10 +12 V. Verify the stripe and actual bus orientation at both ends.
  Test rail entry with both cables relaxed. At the largest trial spacing
  P2 and J5 gauges reach 40.043 and 40.450 behind the plate, missing the
  39.8 rigid target by 0.243 and 0.650. The jacket reaches 43.992 in the
  45 case trial. The [KiCad review](kicad-layout-review.md#assembly-checks)
  explains why spacer reduction alone cannot resolve J5.
- **Withdraw the supported module.** Isolate every supply, remove patches
  and the external USB lead, support the plate and collect all rack screws.
  Measure available travel before the ribbon tightens against travel needed
  to grip the connector body. If short, first release the accessible bus
  end in the isolated case or change the service arrangement. Do not pull
  on conductors. Record the case, rail profile, bus location and actual
  accessible end. Installed depth alone gives no service slack.

### Fault isolation and replacement

| Task                                 | First useful access           | Unpowered check and next step                                                                                                                                                              |
| ------------------------------------ | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Routine upload or application update | Mounted PROG                  | Prove plug reach and seating. Functional transfer requires a responding application and bootloader.                                                                                        |
| Forced recovery                      | Pulled, supported module      | Rehearse reaching Seed3 BOOT/RESET with the connector accessible. Check simultaneous finger clearance. SEL push has no recovery function.                                                  |
| Bypass intermittent                  | Rear of isolated I/O          | Check SW1 and Stereo SW2 common 2 to 3 up, 2 to 1 down. Check J21 and Stereo J27 T–TN closed empty and opening on insertion.                                                               |
| Stereo right input drops out         | Isolated Stereo before mating | Check a loose plug to J211.T, empty normal and break on insertion. Follow J211.TN to R224.2 on the routed build. The active buffer prevents a simple end-to-end continuity test from LEFT. |
| SEL or FX fails                      | Isolated I/O before mating    | Check SW31 S1–S2 on push, A/B against common while turning, and D1200/D1210 cathode pad 1. Check component and artwork orientation before suspecting firmware.                             |

Use [ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) for
recovery scope. For each fault, distinguish the loose part, solder connection
and next accessible node. On the completed routed board check J21.T to R22.1
and TN to R21.2, or J27.T to R52.1 and TN to R51.2. Account for parallel
paths. Record the standalone results before stacking. A missed closure or
changed reading after tightening calls for unloading the panel and repeating
the test. Gate override, actual audio, LED operation and USB recovery still
need separate powered qualification.

For a **Seed3 or internal cable replacement**, first release the guide. If
necessary remove the two flange screws and support P1 to avoid cable tension.
Extract both socket rows squarely with the cable still attached. The trial
7.00 lift exceeds the longest modeled insertion by 0.655. Check actual
disengagement before moving sideways. Disconnect P2 on the loose Seed.
For a cable swap, remove the faceplate with the proven lever sequence and
reverse the open-edge feed. Do not try to pass a termination through the
small port opening. Rehearse reinstallation and a fresh guide.

For **jack replacement**, expose both M2 ends by removing the Seed and plate.
Support the stack, collect the screws, standoff and any shim, then separate
the three mates evenly. Inspect J3 beside Stereo J27 before applying tools.
Clear every plated lead and support the jack without levering on a pad.
Check replacement tab fit, realign at the supported height and repeat the
contact, panel and mating trials before closing.

## Unpowered acceptance record

On each width record part and tool IDs, actual panel thickness, seated
heights, accessible test points, plug types, hand positions and minimum
clearances. Photograph the first obstructed pose and both faces before
closure. Repeat the full removal and refit with the same sequence.
Stop for force, bowing, binding, a trapped tool, lost hardware, ambiguous
polarity, tension, abrasion or inability to guard the harness. Accept a
sequence only when the parts seat without preload, all hardware is accounted
for and the mechanical and contact checks repeat after refitting. Leave
unknowns open for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) and the fabricated
stack trial in [#107](https://github.com/tahoma/t3k-diy-euro/issues/107).

## Evidence and replay

Reviewed 2026-12-20 on a verified copy of the uncommitted
`tahoma/21-prog-stock-fit` development worktree over
[448892d](https://github.com/tahoma/t3k-diy-euro/tree/448892d784ce1ce36081330cbd2b87b18e1a33a4).
The snapshot includes changes to MT1, RV705, solder access and via
placement. The commit alone does not contain those changes. The assembly
review does not publish the concurrent board work. Match the inputs
before reusing these figures. The [manifest method](kicad-layout-review.md#two-checkpoints)
now covers 308 files.

```text
SHA-256
Hardware   ddf2044b0aa202d68b8a5dbac7064dfbcb9faaf4eadc1e19eff7361b9f38bb7a
Mono       9c5a391a847612bc4617092dac55056082d8b83e4c72bbc9e5d2e0a82877c254
Stereo     8e19d5e90e64319650849a1e1cdc255b9098259baa632b2f628d44b07f99f721
Processing c68f963daf66df6d5cb23f6db2874d22d3fb597ba538ba0b62e6601601138a8b
```

**Plate test from this branch.** Both commands should exit 1. Repeat the
first with the down interval from the second for the other detent.
The [pot model](../../hardware/eurorack/3d-models/potentiometer_model.py)
simplifies the flat length. The shaft core used here avoids depending
on that length or shaft rotation.

```sh
p=.agents/skills/eurorack-diy-assembly/scripts/panel_passage.py
python3 "$p" --pair core -1.5 1.5 -3.75 3.75 --pair up -5.061 -2.521 -2.475 2.075
python3 "$p" --pair up -5.061 -2.521 -2.475 2.075 --pair down 2.521 5.061 -2.475 2.075
```

**Development copy only.** Follow the [KiCad replay](kicad-layout-review.md#replay)
for the library environment, `kpy`, mating, registration and plot commands.
Use KiCad 10.0.9 and Python 3.12 for the standalone checks. The local 3.9
interpreter could not run the panel check's strict zip. Use scratch
directories for reports, plots and rendered drawings.

```sh
"$kpy" -B tools/check_liteon_fit.py
"$kpy" -B tools/check_prog_rework.py
"$kpy" -B docs/eurorack/figures/render-prog-tie-copper.py
python3 -B tools/check_eurorack_panel_fit.py
python3 -B tools/check_product_jacks.py
python3 -B tools/export_product_stencils.py --output "$(mktemp -d)"
```

For the reverse sweep use the same development `bottom-prog.json`,
`render-prog-stack.py` and `render-prog-tie-width.py` together.

```sh
python3 -B - <<'PY'
from runpy import run_path
w = run_path("docs/eurorack/figures/render-prog-tie-width.py")
w["measure"]()
w["check_approach"]()
for delta in (-0.05, 0, 0.05):
    for step in range(71):
        lift = step / 10
        line = [p for p in w["jacket"](delta, lift)
                if abs(p[1] - w["y"]) < w["radius"] + 6]
        gap = w["band_distance"](line)
        if gap <= 0:
            print(round(10.40 + delta, 2), lift, round(gap, 4))
            break
PY
```

- Compared opposite-face mask contours exported as unmirrored SVG with
  the other parts' native courtyard polygons, including rounded edges.
  Measured minimum segment distance with stroke radii and checked for
  mask vertices inside courtyards. Reinspect the listed joints using actual bodies.
- All 20/25 panel centers and 50 mate locations per board agree.
  The jack check matched 457/588/602 netted pads to XML in Mono, Stereo
  and Processing order. Separate stencil checks yielded 303/411/478 openings.
  The seated cable model at nominal gap reaches panel Y97.334 near center
  plus 2.20 jacket radius versus the serial field's top at Y98.775.
- KiCad `pcb drc --refill-zones --schematic-parity --severity-error --severity-warning --exit-code-violations`
  returned 5 for each layout. The reports show 146/225/458 open items,
  21/32/2 footprint warnings and zero parity differences. KiCad logged
  fontconfig, standalone wxApp and transient lock cleanup diagnostics.
  The checks yielded readable reports. Routing, as-built dimensions,
  connector life, button access and powered behavior remain unqualified.
