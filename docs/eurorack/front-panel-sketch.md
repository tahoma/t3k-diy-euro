# Working compact front-panel sketch

Owning issue: [#44](https://github.com/tahoma/t3k-diy-euro/issues/44).
Mechanical integration: [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

This is the evolving spatial reference for the module. The active variants are **6 HP t3k / mono**
and **8 HP t3k / stereo**. Earlier 4 HP and stereo 6 HP studies remain historical comparisons.
Part selection, the common processing-board envelope, board stack and patched ergonomics remain
subject to #20 validation; the drawings are not fabrication-ready layouts.

## Accepted PRESET change; artwork follow-up

[ADR 0008](decisions/0008-61-preset-push-encoder.md) replaces the PRESET pot with a **push encoder**
and retains the separate PRESET CV jack. Six parameter pot/CV pairs remain. The selector supports
61 stable logical indices 0–60, displayed as 1–61, with CV centers `V_i = i / 12 V`: 0 V selects
preset 1 and 5 V selects preset 61. Holes do not rescale the map, and no CV bank layer is required.

The existing editable layout models, SVG/PNG previews and diagnostics below still use the old
PRESET-pot geometry. Its body, washer and actuator envelope are an **obsolete placeholder** for
PRESET; these outputs have not been regenerated for an encoder. #20 must select a real push encoder,
check A/B/PUSH wiring and actual body/mounting/actuator envelopes, then update the source geometry
and regenerate the outputs. A previously clear pot study does not establish encoder fit in 6 HP
mono or 8 HP stereo. Display part selection remains open.

Required encoder A/B/PUSH are D3/D4/D5, with required PRESET presence on D26 and PRESET CV on
A6/D21/ADC index6. A patched 0 V must own CV; the real detector and hardware qualification remain
pending. The six parameter ADCs plus PRESET CV and front-end ID still use eight ADC channels.
The other eight source-presence inputs and MIDI remain reserved; the GPIO budget is 18 required,
9 reserved and 4 spare. Unpatched turns browse and a short push requests loading; unpatched startup
restores the last successful or explicitly confirmed manual preset (display 1 only for a missing/invalid
saved identity).
CV unplugging keeps the committed active preset instead of restoring an older manual selection.
While CV is patched, ignore encoder turns/pushes and display the CV selection, without queued gestures
or hidden manual candidate changes. On unplug, seed browsing from the active preset and discard the
pre-CV candidate. With none active, remain dry with the remembered manual candidate (or display 1
without a valid saved identity) until a fresh short push. Clockwise advances one slot per detent;
counterclockwise retreats one, clamped at display 1/61 without wrapping or acceleration. Browsing
never changes an authorized load request. Pushing the already active candidate cancels another pending
load and confirms/remembers that preset without reloading. V1 uses one ordinary push action at most
once per physical push, with no added double/long/hold-repeat action. Persistence backend and hardware
implications remain [#69](https://github.com/tahoma/t3k-diy-euro/issues/69) work before PCB freeze #34;
no extra storage IC, power or location is selected here. No REC gesture is adopted.

## V1 SD deferral

[ADR 0006](decisions/0006-defer-sd-expansion.md) defers SD expansion to a later version. The editable
models and all five previews now omit the SD socket, front opening, card-access envelope and
keepout. Earlier `SD?` overlays are historical studies in Git, not part of the v1 layout. The
remaining component positions, panel widths and REC treatment are unchanged; the diagnostics below
still require the same mechanical and ergonomic follow-up.

## Historical stereo packing studies

![6 HP dense packing study](../../hardware/panel/concept/6hp-packing.png)

![8 HP compact fallback concept](../../hardware/panel/concept/8hp-compact.png)

The [4 HP pressure study](../../hardware/panel/concept/4hp-overflow.png) retains the same inventory
and exposes clashes/overflow under the stated envelopes. It is not a claim that every possible
custom 4 HP construction is impossible.

The compact 6 HP arrangement separates a two-column pot grid from a three-column jack matrix.
Matching labels preserve each pot/CV association, with more visual lookup than the 8 HP arrangement.
The 8 HP version gives the main parameter knobs and their CVs matching columns. These are
historical layouts to revise; only the 8 HP stereo study remains an active stereo target.

In the 8 HP revision, the two processing LEDs form a central L/R pair below PRESET and above the
CV bank. Moving them away from the lower audio/bypass rows removes the first draft's four required
rear-body clearances of 0.5 mm or less under the stated envelopes. Clear L/R processing labels retain
channel identity. This improves packing without resolving USB routing, hand access or the 3D stack.

## Mono-only width comparison

The mono studies explore one audio input/output and one bypass path, like the original pedal.
The **6 HP mono** study remains active alongside **8 HP stereo**; the 4 HP mono image is historical.
These images predate the accepted PRESET encoder and still draw seven pots/CV pairs. The current
contract is six parameter pots, one PRESET push encoder and seven CV jacks, with actual encoder
fit pending [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

![4 HP mono pressure study](../../hardware/panel/concept/mono/4hp-mono.png)

![6 HP mono compact concept](../../hardware/panel/concept/mono/6hp-mono.png)

The historical mono models count **21 required elements**: seven pots, ten signal jacks (seven CV,
two audio and one bypass gate), one maintained bypass toggle, one processing LED, one preset display
and front USB-C. The current inventory replaces the PRESET pot with one push encoder, counting its
push as part of that assembly; existing diagnostics still use the pot envelope. They omit the earlier
REC placeholder under ADR 0003. SD is deferred and omitted under ADR 0006; no front TRS MIDI jack is
reserved under [ADR 0004](decisions/0004-midi-expansion-reservation.md). The FX LED retains
lit = processing, off = dry/bypassed.

[mono-layout.json](../../hardware/panel/concept/mono-layout.json) inherits the same provisional
component envelopes from [layout.json](../../hardware/panel/concept/layout.json). The narrower study
does not shrink the knobs, washers, jacks, display or USB extender to imply a fit.

| Mono study | Front overlaps | Faces + mounting overlaps | Rear-body overlaps | Interpretation |
| --- | --- | --- | --- | --- |
| [4 HP](../../hardware/panel/concept/mono/4hp-mono.svg) | 0 | 6 | 21 | Offset pot/CV columns preserve the controls, but mounting/rear hardware conflicts; the USB rear projection exceeds the width and the bottom bypass gate enters the illustrative rail/mounting area. |
| [6 HP](../../hardware/panel/concept/mono/6hp-mono.svg) | 0 | 0 | 0 | A plausible dense concept under the stated 2D body envelopes; three jack columns and separate pot/CV grids still need physical access review. |

The 6 HP mono layout has 21 required hand/plug-envelope overlaps and 13 such envelopes extending
past the panel boundary. Its USB cable projection intersects three required rear bodies. These
access projections flag crowding rather than proving a solid-body collision; rear bodies alone
also do not establish a finished fit. Actual USB cable routing, tolerances, Seed3/carrier stack
and a patched 1:1 ergonomic review remain open. The 4 HP sketch requires different hardware or
construction before it can become a viable proposal.

Regenerate the mono outputs and all PNG previews from the repository root:

```sh
python3 hardware/panel/concept/generate.py \
  --model hardware/panel/concept/mono-layout.json \
  --output-dir hardware/panel/concept/mono
sh hardware/panel/concept/render.sh
```

The separate [mono diagnostics](../../hardware/panel/concept/mono/diagnostics.json) retain each
conflict and source hash. The historical stereo studies and their counts remain unchanged.

## Internal MIDI expansion allowance

[ADR 0004](decisions/0004-midi-expansion-reservation.md) reserves a future RX-only internal connection,
with a total 10 × 8 mm carrier connector/conditioning zone and provisional 10 mm free outward Z
for the actual mated connector, extraction and wire path. #20 must place/validate that reservation
with the Seed/header, power ribbon, USB cable and display before accepting a width.
[#55](https://github.com/tahoma/t3k-diy-euro/issues/55) owns its carrier provision/review.

This adds no front MIDI jack or indicator. The existing stereo and mono SVG/PNG studies remain
front-interface comparisons; they do not yet place this internal connector or prove its 3D fit.
The connector is DNP in v1 by default; later assembly/access requires removing the module.
MIDI receiver/control operation remains deferred to the later optional contract in #56.

## Updated service-access decision

[ADR 0003](decisions/0003-front-usb-updates-and-service-recovery.md) requires routine preset updates
through front USB with a responsive application and Daisy bootloader. Forced recovery may require
removing the module to reach the Seed's BOOT/RESET controls. A front `REC` control is not required.
The PRESET push encoder is required for preset selection under ADR 0008. With PRESET CV unpatched,
turning browses and a short push requests loading; while patched, encoder turns and pushes are ignored.
Pushing the already active candidate confirms/remembers it without reloading and cancels another
pending load. V1 has at most one ordinary action per physical push, with no added double/long/hold-repeat
action.
No REC, bootloader or updater role is adopted.

An optional RUN/BOOT toggle beside a RESET push button is another candidate, instead of or in
addition to any separately reviewed service use of PRESET push. #20/#21 must verify its extra panel
space, labels and actual Seed access; it is separate from the two required audio-bypass toggles and is not selected by this sketch.

The existing images, model and diagnostics retain the earlier `REC` placeholder. It is not an LED
or an additional required control. Their collision counts include that placeholder and have not
been recomputed for the updated service decision.
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) must remove or reassess it in the next layout
revision, retaining the complete current inventory below and replacing the PRESET-pot placeholder.

## Edit and regenerate

The editable source is under [hardware/panel/concept](../../hardware/panel/concept/):
[layout.json](../../hardware/panel/concept/layout.json) owns the millimetre positions/envelopes;
[generate.py](../../hardware/panel/concept/generate.py) produces the vector sketches and diagnostics.

```sh
python3 hardware/panel/concept/generate.py
for sketch in 4hp-overflow 6hp-packing 8hp-compact; do
  rsvg-convert --zoom 3 "hardware/panel/concept/$sketch.svg" \
    -o "hardware/panel/concept/$sketch.png"
done
```

Render a generated SVG with `rsvg-convert` for a raster preview. `layout.json` remains the layout
authority; generated SVGs preserve the drawing scale. Change the source positions/envelopes and
regenerate rather than editing only a preview.
The [diagnostics](../../hardware/panel/concept/diagnostics.json) record inventory checks,
front/mounting/rear/access/cable intersections and illustrative rail-band intrusions separately.
Touching edges count as zero overlap, not as a validated assembly clearance.

## Inventory and labels

The current stereo inventory is **26 logical assemblies**: six parameter pots, one PRESET push
encoder (including its push), thirteen signal jacks, two maintained bypass toggles, two processing
LEDs, one preset display, and one front USB-C connection. Mono has one audio input/output and one
bypass toggle/gate/LED path. SD is excluded from v1; the earlier `REC` placeholder is outside that
required inventory. Mount hardware is counted separately. Existing geometry/diagnostic counts
refer to the historical pot study, not a validated push-encoder assembly.

| Sketch label | Accepted interface |
| --- | --- |
| DRIVE | INPUT GAIN pot/CV; DSP drive after ADC |
| LEVEL | OUTPUT pot/CV; affects processed audio, while dry ignores it |
| BASS, MID, TREBLE | Shared bipolar EQ pot/CV pairs; 0 V is flat |
| NG THR | Shared noise-gate-threshold pot/CV, distinct from bypass gates |
| PRESET | Shared push encoder plus overriding CV; 61 positions displayed 1–61, with `i / 12 V` centers. Unpatched turn browses/short push requests loading; patched turn/push are ignored. Selected part/fit remain #20; display part remains #8. |
| IN L/MONO, IN R, OUT L, OUT R | Two separate audio paths, with accepted LEFT-to-RIGHT input normaling |
| BYP L, BYP R | Independent held-gate bypass inputs and maintained toggles |
| FX LED | Lit while the corresponding channel processes; off for dry/bypass |
| REC | Earlier recovery-access placeholder; not an LED or a required front control under ADR 0003 |

See [ADR 0001](decisions/0001-stereo-ux-contract.md) and
[ADR 0002](decisions/0002-electrical-interface-contract.md) for behavior and electrical targets.
Use **FX** for the processing-LED legend in both mono and stereo sketches; retain L/R identity
for the stereo pair. Lit means effect processing, and off means dry/bypassed. Other labels remain
provisional artwork; abbreviated names must keep pot/CV associations and channel identity clear.

## Envelope assumptions and source references

[Doepfer's mechanical reference](https://doepfer.de/a100_man/a100m_e.htm) specifies a 128.5 mm
front-panel height and 5.08 mm per HP, with finished widths slightly below the nominal pitch.
The sketches state their illustrative width clearance; actual manufacturing dimensions remain #20.

Small part examples inform the study, without selecting a BOM:

- [Thonk Micro T18 knob](https://www.thonk.co.uk/shop/micro-knobs/): 7.7 mm face diameter.
- [Paired Alpha pot drawing](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf):
  the complete mounting/rear envelope is larger than the knob, including the 12 mm washer and support tabs.
- [Thonkiconn jack drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg):
  9 by 10.5 mm rear projection, offset relative to the jack axis.
- [Small Kingbright display example](https://www.kingbrightusa.com/images/catalog/SPEC/ACDC02-41SYKWA-F01.pdf):
  a compact two-digit package illustrates scale for display 1–61; the actual display part and status
  presentation remain open. This reference is not a selected BOM part.

Front knobs/nuts, rear bodies, actuator sweep, cable boots, fingers, mounting rails and USB extender
hardware require separate envelope checks. A later SD variant would need a new socket/card-access
study; no such envelope is reserved in the current v1 sketches.
Any diagnostic overlap is a specific issue for #20 to resolve; a clear 2D drawing is not a 3D fit test.

The [Seed3 technical drawing, page 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf)
gives an **18 by 51 mm** board. With its long axis vertical behind the panel, its body is narrower
than either a roughly 30 mm 6 HP or 40 mm 8 HP panel: about 12 or 22 mm gross width remains in total.
This is dimensional arithmetic, not a carrier-fit result. The present front-panel model does not
include a placed Seed3, its sockets, carrier margin, board separation or USB plug/bend envelope.
Putting the 51 mm axis across the module would exceed both widths; putting it into rack depth
would require a different board arrangement. #20 must compare orientations and the complete 3D
stack before choosing HP. Seed3 body width alone does not establish a need for 8 HP.

## Evolving the sketch

When a decision changes a part, display, SD treatment, service access or physical control, update the
source geometry and its assumptions or explicitly record the follow-up in #20. Keep all required
elements in the inventory when comparing widths. Final panel CAD and the 1:1 ergonomic prototype in
#20 consume this sketch; no cutout or drill coordinate here is a fabrication release.
