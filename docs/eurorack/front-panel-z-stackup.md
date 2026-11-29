# Front faceplate to I/O PCB stack-up

This is the working depth check for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
It covers the 6 HP Mono and 8 HP Stereo front assemblies, with controls in the current
[panel positions](front-panel-sketch.md). The faceplate carries the artwork and supports
panel hardware. Controls solder directly to the I/O PCB where practical. The product review
needs the faceplate, fasteners, actual parts and PCB modeled together, including what the
parts do when a user presses, turns, plugs or removes something.

## Reference planes and checks

Use the **back of the finished faceplate** as z=0, with positive z going into the rack.
The faceplate's user-facing surface is z=−T, using the finished thickness T at each cutout.
The panel-facing I/O PCB surface is z=S, where S is the standoff distance from the back of
the faceplate. Use 1.6 mm FR-4 and 2.0 mm aluminum as thickness trials. Include any bezel,
lens, washers, counterbores or artwork overlay in the local depth where it is present.

For each through-hole control, record the depth h from its panel seating shoulder to its
PCB seating surface, plus the bushing/thread extents, usable screw engagement, tail length,
and body or moving envelope. The nominal difference S − h is the space between the
faceplate and the part shoulder.

- If S − h is negative, the body or shoulder reaches into the plate plane. Review the cutout
  and component before choosing the common standoff.
- If S − h is positive, plan a supported gap or measured spacer where the part needs to
  clamp to the plate. Subtract that gap, the panel thickness and any washer or nut stack
  from the part's available exposed bushing, and check its actual thread start and usable
  engagement. Include tolerances, surface finish and nut/washer dimensions.
- For indicators, the display and USB, record the finished exposed position and the front
  or back stop. Check the cable/plug reach, recess, lens clearance or viewing angle as
  appropriate. Model the insertion/removal path and assembly sequence.
- Behind the I/O PCB, include terminal protrusion after trimming and soldering, retainers
  and the physical J1/J2 mates. The [10 mm PCB-to-PCB trial](dev-v1-board-interface.md#placement-and-spacing-study)
  is measured from the two facing PCB surfaces. Set the faceplate-to-I/O distance separately.

Set the mechanical support height with the actual parts before tightening. Load-bearing
standoffs and panel hardware should establish the assembly spacing. The joints should have
sufficient pin projection and clearance in the relaxed stack. Use an assembled sample to
verify that plates and spacers seat without force and that tightening the hardware leaves
the PCB flat, with the controls still seated.

## Component record

These rows cover the 21 Mono and 26 Stereo front-panel components in the working sketches.
Measure and track the exact orderable part, its mating hardware, tolerance or missing
dimension, and final location in the #20 assembly model. Parts shown for comparison remain
candidates.

| Component group | Mono / Stereo | Depth evidence or part state | What to verify in the stack |
| --- | ---: | --- | --- |
| PRESET push encoder and knob | 1 / 1 | Provisional Same Sky ACZ11BR1E-15FD1-20C. 6.5 mm shoulder to PCB, 5.0 mm threaded bushing, 15 mm shaft and 0.5 mm nominal push stroke. The [Stereo check](stereo-preset-stackup.md) gives the J1 pad, knob insertion and stroke arithmetic. | Reset knob insertion if the faceplate or mounting plane changes. Confirm full push and return with clearance above the nut, the grip on the D-flat, and strain at the board when pressing. |
| INPUT, GATE, OUTPUT, LOW, MID, HIGH pots and knobs | 6 / 6 | [Alpha RD901F-40-15K-B50K-0057 drawing, p. 2](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf#page=2). Shoulder to PCB 10.0 ±0.5 mm, M7 × 0.75 bushing 5.0 mm, 2.0 mm nut and 12 mm washer OD. | Confirm selected electrical value has the same mechanical drawing. Measure washer thickness, terminal reach, shoulder/tab clearance, full knob rotation, skirt-to-nut clearance and shaft grip. |
| CV, audio and bypass-gate jacks | 10 / 13 | [PJ398SM reference drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg) shows a 9.0 mm molded housing in the axial view, 5.5 mm bushing projection with 4.5 mm threaded, and ~3.5 mm tails. [Current Thonkiconn variants](https://www.thonk.co.uk/shop/thonkiconn/) use different shoulder details. | Measure the exact mounting shoulder and relaxed PCB seat, plus nut, washer and effective thread. Check full-depth plug seating/switch actuation, boot access, and insertion loads. Reserve the drawing's under-barrel keepout or relief for the relevant jack. Check trimmed tails near J2. |
| Maintained bypass toggles | 1 / 2 | Exact switch, bushing and PCB orientation open in #18/#20. | Use a supported PCB-mount part, record bushing-to-board height and anti-rotation/washer stack. Check thread grip, travel and lever height in both states, and the fully patched clearance around the switch. |
| FX LEDs, aperture or light pipe | 1 / 2 | Exact LED package and aperture mounting open in #18/#20. | Record PCB-to-emitter height, stop or retention, lens recess/protrusion and light isolation. Set a repeatable assembly depth for through-hole leads or a mechanical seat for a light pipe. |
| Preset display and window | 1 / 1 | Package and any display PCB, header, window or filter remain open in #8/#19. | Set emitting-face recess, lens/retainer depth and viewing angle. Check component, header and solder projection on the I/O board. Check display tails, any carrier hardware and the mated upper inter-board connector J1 where their projections intersect. |
| Front USB-C inlet and extender | 1 / 1 | Panel mount and preterminated extender remain open in #21. | Locate the receptacle mouth relative to the finished panel. Check full plug insertion with representative housings, bracket/screw clearance, connector extraction, bend and free space to the PCB, adjacent controls and Seed3. Transfer plug loads through the bracket or supported board. |

Rack screws, supports, faceplate artwork/finish and board connectors go in the same assembly
model. Check washer and screw-head reach, the rail lip behind the faceplate, and a straight
path to align the panel holes to every installed control. Annotate keepouts for press-fit,
solder inspection and removal before accepting the assembly.

## First common-board check

The shoulder-seated PRESET mock-up has **S = 6.5 mm**. The Alpha reference pot needs about
**10.0 mm**, and the reference jack drawing shows a **9.0 mm housing** before confirming the
exact seating details. A 6.5 mm I/O spacing would put the pot shoulder and reference jack housing into the faceplate.

At the pot's nominal 10.0 mm plane, a seated ACZ11 would have a 3.5 mm gap behind the
faceplate at its bushing shoulder. Its 5.0 mm thread would have **1.5 mm** left before the
faceplate, which is shorter than the 1.6 mm trial plate alone. A longer shaft on the same
5 mm bushing would improve knob reach only. The 10.0 mm example also leaves no allowance
for the tall end of the pot's drawing tolerance. The chosen standoff and component heights
must be solved together, with the current PRESET shaft center retained.

First check exact, small-quantity parts whose shoulder heights and threaded lengths can
share a common board plane. If a remaining offset needs a local mount, review a rigid and
board-connected support with the faceplate carrying the mechanical load. Compare its height,
assembly effort and service access before adopting it. Favor a common datum and hardware
across active variants where the parts allow. Record separate Mono/Stereo conclusions where
their hardware or tolerances differ.

The display, FX emitters, toggles and USB inlet currently have plan-view envelopes. At
the chosen depth, use the display sample to establish how far to raise the emitting face
and how much viewing angle the window gives. The USB sample must seat through the
finished opening with its actual plug overmold, then clear the I/O PCB and Seed3 with
the cable in its installed bend. Check both alongside the standoffs and mated J1/J2.

## Evidence for the mechanical review

In #20, record each actual assembly's measured standoff, materials and thicknesses, exact
hardware and manufacturer drawing revision. For each row, log the assembled thread
engagement or other retention, front-side clearance through its full travel, and rear-side
clearance to the PCB, connectors and rail. Review a populated, torqued mock-up in the rack
with knobs, lens, USB and representative patch cables. Verify that the panel and its
supports take the forces from operating controls and removing plugs. Carry the measurements
and any remaining overlap to
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) when checking footprints and placement.
