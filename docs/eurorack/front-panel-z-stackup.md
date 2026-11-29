# Front faceplate to I/O PCB stack-up

This is the working depth check for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
It covers the T3K (6 HP Mono) and ST3K (8 HP Stereo) front assemblies, with controls in the current
[panel positions](front-panel-sketch.md). The faceplate carries the artwork and supports
panel hardware. Controls solder directly to the I/O PCB where practical. The product review
needs the faceplate, fasteners, actual parts and PCB modeled together, including what the
parts do when a user presses, turns, plugs or removes something.

The [10 mm fit coupon](../../hardware/eurorack/fit-coupon/README.md) applies this worksheet
with the long-bushing ACZ11, Alpha pot and Qingpu switched jack. Use it for the first bench check.

## Reference planes and checks

Use the **back of the finished faceplate** as z=0, with positive z going into the rack.
The faceplate's user-facing surface is z=−T, using the finished thickness T at each cutout.
The panel-facing I/O PCB surface is z=S, where S is the standoff distance from the back of
the faceplate. Target 1.6 mm finished FR-4 or 1.5 mm
black anodized aluminum. Include any bezel,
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

| Component group                              | Mono / Stereo | Depth evidence or part state                                                                                                                                                                                                                                                                                                                  | What to verify in the stack                                                                                                                                                                                                                                                                 |
| ---                                          |          ---: | ---                                                                                                                                                                                                                                                                                                                                           | ---                                                                                                                                                                                                                                                                                         |
| `SELECT` push encoder and knob               |         1 / 1 | Provisional Same Sky ACZ11BR1E-15FD1-20C. 6.5 mm shoulder to PCB, 5.0 mm threaded bushing, 15 mm shaft and 0.5 mm nominal push stroke. The [Stereo check](stereo-preset-stackup.md) gives the J1 pad, knob insertion and stroke arithmetic.                                                                                                   | Reset knob insertion if the faceplate or mounting plane changes. Confirm full push and return with clearance above the nut, the grip on the D-flat, and strain at the board when pressing.                                                                                                  |
| IN, GATE, OUT, LOW, MID, HIGH pots and knobs |         6 / 6 | [Alpha RD901F-40-15K-B50K-0057 drawing, p. 2](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf#page=2). Shoulder to PCB 10.0 ±0.5 mm, M7 × 0.75 bushing 5.0 mm, 2.0 mm nut and 12 mm washer OD.                                                                                          | Confirm selected electrical value has the same mechanical drawing. Measure washer thickness, terminal reach, shoulder/tab clearance, full knob rotation, skirt-to-nut clearance and shaft grip.                                                                                             |
| CV, audio and bypass-gate jacks              |       10 / 13 | [PJ398SM reference drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg) shows a 9.0 mm molded housing in the axial view, 5.5 mm bushing projection with 4.5 mm threaded, and ~3.5 mm tails. [Current Thonkiconn variants](https://www.thonk.co.uk/shop/thonkiconn/) use different shoulder details. | Measure the exact mounting shoulder and relaxed PCB seat, plus nut, washer and effective thread. Check full-depth plug seating/switch actuation, boot access, and insertion loads. Reserve the drawing's under-barrel keepout or relief for the relevant jack. Check trimmed tails near J2. |
| Maintained bypass toggles                    |         1 / 2 | Exact switch, bushing and PCB orientation open in #18/#20.                                                                                                                                                                                                                                                                                    | Use a supported PCB-mount part, record bushing-to-board height and anti-rotation/washer stack. Check thread grip, travel and lever height in both states, and the fully patched clearance around the switch.                                                                                |
| FX LEDs, aperture or light pipe              |         1 / 2 | Exact LED package and aperture mounting open in #18/#20.                                                                                                                                                                                                                                                                                      | Record PCB-to-emitter height, stop or retention, lens recess/protrusion and light isolation. Set a repeatable assembly depth for through-hole leads or a mechanical seat for a light pipe.                                                                                                  |
| Preset display and window                    |         1 / 1 | Package and any display PCB, header, window or filter remain open in #8/#19.                                                                                                                                                                                                                                                                  | Set emitting-face recess, lens/retainer depth and viewing angle. Check component, header and solder projection on the I/O board. Check display tails, any carrier hardware and the mated upper inter-board connector J1 where their projections intersect.                                  |
| Front USB-C inlet and extender               |         1 / 1 | Panel mount and preterminated extender remain open in #21.                                                                                                                                                                                                                                                                                    | Locate the receptacle mouth relative to the finished panel. Check full plug insertion with representative housings, bracket/screw clearance, connector extraction, bend and free space to the PCB, adjacent controls and Seed3. Transfer plug loads through the bracket or supported board. |

Rack screws, supports, faceplate artwork/finish and board connectors go in the same assembly
model. Check washer and screw-head reach, the rail lip behind the faceplate, and a straight
path to align the panel holes to every installed control. Annotate keepouts for press-fit,
solder inspection and removal before accepting the assembly.

## First common-board check

![Original nominal seating-height comparison](figures/front-panel-z-comparison.png)

[Editable comparison drawing](figures/front-panel-z-comparison.svg)

The shoulder-seated encoder mock-up has **S = 6.5 mm**. The Alpha reference pot needs about
**10.0 mm**, and the reference jack drawing shows a **9.0 mm housing** before confirming the
exact seating details. A 6.5 mm I/O spacing would put the pot shoulder and reference jack housing into the faceplate.

At the pot's nominal 10.0 mm plane, a seated ACZ11 would have a 3.5 mm gap behind the
faceplate at its bushing shoulder. Its 5.0 mm thread would have **1.5 mm** left before the
faceplate. The target plates use up that reach before the nut and washer. A longer shaft on the same
5 mm bushing would improve knob reach only. The 10.0 mm example also leaves no allowance
for the tall end of the pot's drawing tolerance. The chosen standoff and component heights
must be solved together around the `SELECT` shaft centers in the
[current panel sketch](front-panel-sketch.md).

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
the cable in its installed bend. The current vertical USB-C inlet sits 4.84 mm from
the right edge on both panels. The provisional rear body extends 3.16 mm past that edge
on both panels and overlaps the Mono display rear body by 3.16 × 10.00 mm. Check a
compact or asymmetric right-angle receptacle, actual display housing, inward cable exit
and bend alongside the standoffs and mated J1/J2 in #20/#21.

## Through-hole parts to compare on a fit coupon

The rev-A fit coupons use the earlier 7.0 mm shaft setback and the ACZ11 orientations.
Transfer the measurements to the centered selector layout in a full-panel fit check.
The orderable parts below support nominal depth trials. See the
[component datasheet index](component-datasheets.md) for the broader shortlist. The exact
pot resistance remains a circuit decision for #15. The prices are quantity-one listings checked 2026-11-28.

| Part                                                                   | Mechanical dimensions                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Small-quantity source                                                                                                                                                                              |
| ---                                                                    | ---                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | ---                                                                                                                                                                                                |
| Long-bushing Same Sky `ACZ11BR2E-20FD1-20CZ-0546`, 20 detents and push | The [family drawing, pp. 2 and 4](https://www.sameskydevices.com/product/resource/acz11.pdf) keeps the vertical body and pin pattern at a nominal 6.5 mm seating height. The [specific part](https://www.sameskydevices.com/product/motion-and-control/rotary-encoders/incremental/panel/mechanical/acz11br2e-20fd1-20cz-0546) has a 7 mm M7 × 0.75 bushing and a 20 mm D-shaft. Family signal tails project 4.0 mm from the seat. Confirm the exact variant and retention tabs on a sample.                                            | [DigiKey, $4.09](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/ACZ11BR2E-20FD1-20CZ-0546/2158491)                                                                       |
| Qingpu `WQP-WQP518MA` switched TS jack                                 | [Drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) gives 9.0 mm shoulder to housing rear, 3.5 mm nominal tails and 5.5 mm bushing projection with 4.5 mm of thread. Use the normally closed tip contact where the interface calls for it.                                                                                                                                                                                                                                                             | [Tayda, $0.39](https://www.taydaelectronics.com/wqp-wqp518ma-3-5mm-mono-phone-jack-without-nut.html) and [matching nut, $0.04](https://www.taydaelectronics.com/hex-nut-for-3-5mm-phone-jack.html) |
| Alpha `RD901F-40-15F-B10K` linear D-shaft pot                          | 10 mm family seating height, 5 mm M7 × 0.75 bushing and 15 mm shaft. Confirm the ordered variant's seating heights before setting the standoffs. [Alpha family drawing, p. 5](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5)                                                                                                                                                                                                                                                                                    | [Tayda, $1.21](https://www.taydaelectronics.com/10k-ohm-linear-taper-potentiometer-d-shaft-pcb-9mm.html)                                                                                           |
| CTS `09VR1H25F1C103B1` shorter linear pot                              | [Drawing, p. 6](https://www.ctscorp.com/Files/DataSheets/Potentiometers/Potentiometer-09VR-datasheet.pdf#page=6) gives 8.5 mm shoulder to seat, M9 × 0.75 × 5 mm bushing and 3.1 mm shortest nominal tail. This 10 kΩ version has a center detent. The 25 mm dimension runs from the PCB seat to the shaft tip. Its projected body had about 0.5 mm from Mono IN to the USB proxy in the earlier 40.2 mm first-row layout. Keep the washer and nut within a 13 mm diameter envelope and confirm wrench access with the actual hardware. | [DigiKey, $1.72](https://www.digikey.com/en/products/detail/cts-electrocomponents/09VR1H25F1C103B1/10270975)                                                                                       |

A faceplate nut and rear spacer can set the shoulder position. The PCB standoffs set the
board plane independently, so the part can stand slightly off the PCB. Let **R** be the
spacer thickness between the shoulder and the faceplate and **G = S − h − R** be the
body-to-PCB gap. For a lead extension **L** and PCB thickness **P**, the lead projects
**L − G − P** behind the board. For bushing projection **B**, the length available at the
front face is **B − R − T**, before deducting the washer, nut and thread runout.

These trials use a 1.6 mm faceplate and 1.6 mm I/O PCB. Encoder calculations include
0.5 mm for a washer and 2.0 mm for a nut as allowances pending actual hardware.

| Trial               | `SELECT` with 7 mm bushing                                                                                                                                                                                                                                                                                          | Parameter pots and jacks                                                                                                                                                                                                                                                              |
| ---                 | ---                                                                                                                                                                                                                                                                                                                 | ---                                                                                                                                                                                                                                                                                   |
| **10 mm I/O plane** | A 2.5 mm rear spacer leaves a 1.0 mm body gap, 1.4 mm of nominal signal lead beyond the PCB and 0.4 mm of bushing beyond the assumed nut. The 1.5 mm anodized target leaves 0.5 mm. A 2.0 mm faceplate would leave zero nominal bushing beyond the nut. Compare thinner rear spacers if the lead tolerances permit. | Standard Alpha pots sit at roughly their nominal plane. Seat the Qingpu jack shoulder against the faceplate so its body floats 1.0 mm. This leaves 0.9 mm nominal lead past the I/O PCB. Raising the PCB plane to 10.5 mm to accommodate tall pots reduces jack projection to 0.4 mm. |
| **9 mm I/O plane**  | A 2.0 mm rear spacer leaves a 0.5 mm body gap, 1.9 mm of nominal signal lead beyond the PCB and 0.9 mm of bushing beyond the assumed nut.                                                                                                                                                                           | Qingpu jacks seat at their nominal height. The shorter CTS pot can float 0.5 mm with 1.0 mm nominal tail beyond the PCB. Check the M9 cutout, nut and washer and decide where a center detent is desirable.                                                                           |

Start with the 10 mm trial and the standard Alpha/Qingpu parts. Compare the 9 mm trial
if the tolerance margins or the remaining controls favor a shallower PCB plane. The
original 5 mm-bushing ACZ11 cannot reach through a 1.6 mm board with its shoulder against
the faceplate at either trial height. At 10 mm, its pins enter the PCB by only 0.5 mm.
The [Bourns PEC11H](https://www.bourns.com/docs/product-datasheets/pec11h.pdf) has an available
[7 mm-bushing option](https://www.digikey.com/en/products/detail/bourns-inc/PEC11H-4125F-S0020/12349536),
but keeps the 6.5 mm seating height and shortens the tails. Its provisional retention
pad extends 7.4 mm from the shaft. The current centers leave 7.69 mm to the nearer
Mono edge and 6.05 mm to the Stereo right edge in projection. The optical
[Bourns EM14](https://www.bourns.com/docs/product-datasheets/em14.pdf) has an approximately
10 mm-deep, 14.25 × 14.76 mm body, and the
[stocked push variant](https://www.mouser.com/en/ProductDetail/Bourns/EM14R0D-R20-L032S?qs=6bAYDYQoU4hA9qvPr4id7A%3D%3D)
has no detents. A stocked drop-in encoder around 9–10 mm and a matching 6.5 mm pot/jack
set remain unverified. A supported small PCB carrying the original encoder is a fallback if
the new samples cannot yield adequate fit.

On a coupon, fasten the controls to the faceplate, locate the I/O PCB on its own standoffs,
then solder with the leads relaxed. Use undistorted through-hole joints with enough lead
engagement for soldering and inspection, with the nuts and spacers taking push and plug
loads. Check the minimum protrusion of each signal lead and where the retention tabs end.
Register the spacer to resist rotation and verify bushing engagement with the actual
hardware. For a first knob check, a nominal 9.9 mm insertion on the long D-shaft and
0.8 mm push with the [SPK-023A knob](stereo-preset-stackup.md#front-side-knob-travel) leave
2.3 mm over the bushing in the 10 mm trial. Confirm depth, grip and travel on the sample.
Check rear solder projection, the display and the vertical USB-C inlet against the mated
J1, and check the jacks against J2 in both variants. The
9 and 10 mm trials describe faceplate-to-I/O spacing. The mating connector separately
sets the I/O-to-processing spacing.

### Pot option at the original 6.5 mm depth

The [Bourns 3310Y-001-103L](https://www.digikey.com/en/products/detail/bourns-inc/3310Y-001-103L/1088215)
was listed at $4.25 in singles. This 10 kΩ linear pot has a 5.18 ±0.38 mm seating height
and 5.97 ±0.89 mm straight tails. Clamped to the faceplate, it stands 1.32 mm off a 6.5 mm
I/O plane, with about 3.05 mm of nominal tail beyond a 1.6 mm PCB. Its 1/4-32 plastic
bushing has a specified mounting torque and a separate anti-rotation hole. The 3.18 mm
shaft takes a different knob. The [11.18 mm APEM MPKG40B18](https://www.digikey.com/en/products/detail/apem-inc/MPKG40B18/1795778)
is a quantity-one sample. Check its set screw on the actual shaft. The pot drawing gives
the center locations for both panel holes. [Bourns drawing, p. 3](https://www.bourns.com/docs/Product-Datasheets/3310.pdf#page=3)

The remaining obstacle to the 6.5 mm I/O plane is the jack. The confirmed threaded
Qingpu jack needs 9 mm behind its shoulder. A shallower jack would need to retain full
plug insertion and switch movement, including any plug-tip relief through the PCB.

## Evidence for the mechanical review

In #20, record each actual assembly's measured standoff, materials and thicknesses, exact
hardware and manufacturer drawing revision. For each row, log the assembled thread
engagement or other retention, front-side clearance through its full travel, and rear-side
clearance to the PCB, connectors and rail. Review a populated, torqued mock-up in the rack
with knobs, lens, USB and representative patch cables. Verify that the panel and its
supports take the forces from operating controls and removing plugs. Carry the measurements
and any remaining overlap to
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) when checking footprints and placement.
