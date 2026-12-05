# Front faceplate to I/O PCB stack-up

This is the working design depth check for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
Measure the fabricated stack and mounted PROG route in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).
Review the [8 HP euT3K and 10 HP euT3Ks working panels](front-panel-sketch.md#working-bottom-prog-layout)
with the [shared bottom-PROG stack](usb-c-adapter.md#shared-mechanical-placement-and-seating).
The faceplate carries the artwork and supports panel hardware. Controls solder directly to the
I/O PCB where practical. The compact 6 HP Mono and 8 HP Stereo models and upper-PROG trials below
provide component reference dimensions. Repeat their mating, access and motion checks with the
working coordinates before package release.

The [10 mm fit coupon](../../hardware/eurorack/fit-coupon/README.md) applies this worksheet
with the long-bushing ACZ11, Alpha pot and Qingpu switched jack. Use it for the first bench check.

## Working bottom-PROG stack

Use a nominal 10 mm faceplate-back to I/O-front gap and a nominal 10 mm gap between
facing circuit boards. With 1.60 mm boards throughout the FR-4 screen, the I/O front,
I/O rear, Processing front and Processing rear are respectively 11.60, 13.20, 23.20 and
24.80 mm from the user-facing panel surface. The 1.50 mm aluminum panel uses the same
back-to-board datums. Check hardware clamping and depth with the fitted parts and rack.

Physical J1/J2/J3 carry 22/14/14 contacts, and the threaded M2 standoff sits at panel-relative
X+1.00/Y42.25 mm. Fit and retain both boards first. Plug into the loose Seed3,
seat it with the PROG flange free, then fit the faceplate and fasten the flange.
Keep the reliefs at the lower edge and verify the ribbon between the socket rows
with a measured stock extender. Check the fastener heads, board deflection and
relaxed bend with the real rack power cable fitted.
[Connector and standoff datums, seating diagram and fit checks](usb-c-adapter.md#shared-mechanical-placement-and-seating)

## Compact bypass fit on both bottom-PROG stacks

The [8 HP Mono and 10 HP Stereo sketches](front-panel-sketch.md#working-bottom-prog-layout)
keep the bypass toggles, indicators and gate jacks on the same row. Check
the exact catalog parts at those centers with a 10.00 mm faceplate-back to
I/O-front gap, a 1.60 mm I/O PCB and a 10.00 mm gap behind it to Processing.
The rear envelope check uses the square jack housings, two rows of three pots,
and the [working connector and standoff locations](usb-c-adapter.md#shared-mechanical-placement-and-seating).
The native I/O PCBs use these switch and LED footprints and their
relative positions on the existing bypass row, 10.50 mm lower than
the bottom-PROG study. The full bank, inter-board connectors and
outlines move together once the cable and mating geometry are settled.

![Nominal sections through the bypass toggle and direct-mount LED in both stacks](figures/compact-bypass-stack.png)

[Editable section drawing](figures/compact-bypass-stack.svg)

The **E-Switch `200MSP1T1B1M2RE`** is a maintained SPDT with straight
through-hole pins. Orient the three pins along panel Y. On the drawing
the 8.13 × 5.08 mm body extends 8.64 ± 0.25 mm behind the shoulder.
The pins add 3.30 ± 0.25 mm. Mounting the shoulder directly against the
faceplate leaves 0.34 mm nominal pin projection and allows the shortest
pins to stop inside the board. A **stock 5 mm ID × 8 mm OD × 0.80 mm
steel shim** between the shoulder and faceplate puts the shoulder closer
to the I/O PCB. The matching #10-48 hex nut clamps the assembly from
the front. For the keyed bushing, the drawing gives a Ø4.95 mm hole with
4.55 mm from the flat to the opposite edge. The flat faces down with the
chosen up-for-FX installation. Check that the panel supplier
can hold that profile and that a stock nut driver fits around the gate jack.
[E-Switch drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/200MSP1T1B1M2RE.pdf) ·
[Matching nut](https://www.digikey.com/en/products/detail/e-switch/HDW211048UNSHEXNUT/7203863) ·
[Stock steel shim](https://supergdrift.com/collections/chassis-parts-everything-needed/products/5x8x0-8mm-steel-spacer-silver-8-pack-yokomo-zc-s580)

| Toggle fit with rear shim        | Nominal | Calculated minimum |
| -------------------------------- | ------- | ------------------ |
| Body to front of I/O PCB         | 0.56 mm | 0.16 mm            |
| Pin out of solder side of I/O    | 1.14 mm | 0.33 mm            |
| Thread outside FR-4 before nut   | 3.19 mm | 2.73 mm            |

The switch screen assumes a measured 0.75–0.85 mm shim, a 10.00 ±
0.10 mm gap and 1.60 ± 0.16 mm PCBs and FR-4 faceplate. The 1.32 mm nut
fits in the available thread, with room for a thin stock lockwasher if
needed. The 1.5 mm aluminum faceplate gains 0.10 mm of thread at the same
tolerance. Clamp the switch to the faceplate before soldering. Verify
that all three pins project far enough to form a fillet and that the
body is free of the I/O PCB. The panel hardware takes toggle forces.

For the indicator, use a **SunLED `XLVG13D`** green through-hole LED.
Its Ø2 mm nominal lens has a 4.50 mm cylindrical nose, which reaches
through either faceplate while keeping the wider molded body behind it.
Use a **plain Ø2.70 mm through-hole** for the lens. Shift the hole and
LED center 0.60 mm toward the toggle so the flange clears the gate jack.
Place the leads on the 2.54 mm pitch along panel Y to keep the narrow side
of the LED body facing the gate. Use the actual panel and a removable
0.25 mm feeler gauge to set the lens slightly behind the front face
while tack-soldering, then finish both joints and trim the leads.
The opening guides the lens without clamping it. The faceplate protects
the recessed lens from incidental contact.
[SunLED drawing](https://www.sunledusa.com/products/spec/XLVG13D.pdf)

The LED body stands **3.35 mm** above the I/O PCB with 1.60 mm FR-4
and **3.25 mm** with 1.50 mm aluminum. With the stack tolerances above,
the 8.00 ± 0.25 mm package height and a 0.25 ± 0.10 mm recess, it still
has more than 4 mm from its molded base to the solder side. The leads
are at least 27 mm long. The LED is $0.27 at quantity one. The evaluated
Bivar pipe alone is $1.54 and needs a countersink, so the FR-4 build uses
the direct LED. [LED listing](https://www.digikey.com/en/products/detail/sunled/XLVG13D/13559298) ·
[Light pipe comparison](https://www.digikey.com/en/products/detail/bivar-inc/PLPC1-4MM/5721850)

| Minimum modeled lateral clearance                | Mono    | Stereo, worst side |
| ------------------------------------------------ | ------- | ------------------ |
| Max-size LED flange to gate jack body            | 0.94 mm | 0.73 mm            |
| Vertical toggle body to max-size LED flange      | 1.82 mm | 1.36 mm            |
| Sideways toggle shifted left 1 mm to LED flange  | 1.30 mm | 0.84 mm            |

These modeled gaps include package-size allowances and use nominal XY
registration. Check the drill size and actual lens alignment, patched
access, brightness and viewing angle on a fitted coupon.

Keep the up/down toggle in the current sketch, with the lever shown in
the proposed FX-on position. To make throwing toward
the LED request FX, rotate the candidate switch and its terminal row
90° and shift its center 1.00 mm left on either panel. Turning the switch
at its current center causes interference on Stereo and gives 0.30 mm
to the LED on Mono. In the shifted sideways layout the switch retains
the clearances in the table and the gate jack grid stays in place. At the
closest neighboring Stereo gate, the lever sweep leaves about 0.4 mm to
an assumed Ø12 mm straight plug in the drawing tolerance screen.
Connect PROCESS to the end terminal opposite the direction of the
desired lever throw, with pin 2 as common. Check the lever direction with
a continuity meter before routing. The patched gate still overrides
the manual switch.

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
  and the physical J1/J2/J3 mates. The [10 mm PCB-to-PCB trial](dev-v1-board-interface.md#placement-and-spacing-study)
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

| Component group                                  | Mono / Stereo | Depth evidence or part state                                                                                                                                                                                                                                                                                                                  | What to verify in the stack                                                                                                                                                                                                                                                                 |
| ---                                              |          ---: | ---                                                                                                                                                                                                                                                                                                                                           | ---                                                                                                                                                                                                                                                                                         |
| `SEL` push encoder and knob                      |         1 / 1 | Provisional Same Sky ACZ11BR1E-15FD1-20C. 6.5 mm shoulder to PCB, 5.0 mm threaded bushing, 15 mm shaft and 0.5 mm nominal push stroke. The [Stereo check](stereo-preset-stackup.md) gives the J1 pad, knob insertion and stroke arithmetic.                                                                                                   | Reset knob insertion if the faceplate or mounting plane changes. Confirm full push and return with clearance above the nut, the grip on the D-flat, and strain at the board when pressing.                                                                                                  |
| GAIN, THRSH, VOL, LOW, MID, HIGH pots and knobs  |         6 / 6 | [Alpha RD901F-40-15K-B50K-0057 drawing, p. 2](https://www.thonk.co.uk/wp-content/uploads/2017/12/Alpha-9mm-Vertical-T18-RD901F-40-15K-B50K-0057.pdf#page=2). Shoulder to PCB 10.0 ±0.5 mm, M7 × 0.75 bushing 5.0 mm, 2.0 mm nut and 12 mm washer OD.                                                                                          | Confirm selected electrical value has the same mechanical drawing. Measure washer thickness, terminal reach, shoulder/tab clearance, full knob rotation, skirt-to-nut clearance and shaft grip.                                                                                             |
| CV, audio and bypass-gate jacks                  |       10 / 13 | [PJ398SM reference drawing](https://www.thonk.co.uk/wp-content/uploads/2018/07/Thonkiconn_Jack_Datasheet-new.jpg) shows a 9.0 mm molded housing in the axial view, 5.5 mm bushing projection with 4.5 mm threaded, and ~3.5 mm tails. [Current Thonkiconn variants](https://www.thonk.co.uk/shop/thonkiconn/) use different shoulder details. | Measure the exact mounting shoulder and relaxed PCB seat, plus nut, washer and effective thread. Check full-depth plug seating/switch actuation, boot access, and insertion loads. Reserve the drawing's under-barrel keepout or relief for the relevant jack. Check trimmed tails near J2. |
| Maintained bypass toggles                        |         1 / 2 | Working E-Switch 200MSP1T1B1M2RE with vertical throw and a stock 0.80 mm shim. [Fit screen](#compact-bypass-fit-on-both-bottom-prog-stacks).                                                                                                                                                                                                  | Check body float, stock fastener stack, all pin projections, full up/down travel and patched access on the coupon.                                                                                                                                                                          |
| Direct-mounted FX LEDs                           |         1 / 2 | Working SunLED XLVG13D through a plain Ø2.70 mm panel drill. [Fit screen](#compact-bypass-fit-on-both-bottom-prog-stacks).                                                                                                                                                                                                                    | Check the recess, lens alignment, light leakage, viewing angle and solder joint access at the set lead height.                                                                                                                                                                              |
| Preset display and window                        |         1 / 1 | Working 16 × 8.50 mm window and a two-digit display. The exact display seat, leads and optical setback remain open in #19/#20.                                                                                                                                                                                                                | Check the emitting-face recess, viewing angle, display tails and solder projection at the upper inter-board mate.                                                                                                                                                                           |
| Front USB-C inlet and extender                   |         1 / 1 | Working horizontal PROG below the jack bank with a stock panel-mount extender. The [stock cable and mounted dimensions](usb-c-adapter.md#shared-mechanical-placement-and-seating) remain open in #21.                                                                                                                                         | Check plug shell, rear boot, flange fasteners, formed ribbon, and PCB edge clearance during bench assembly and in the rack.                                                                                                                                                                 |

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
must be solved together around the `SEL` shaft centers in the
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
the cable in its installed bend. The [working stack](#working-bottom-prog-stack) puts the
horizontal port below the jack bank and separates it from the display. Verify the
actual display seat and viewing window, installed PROG boot and ribbon, and support
hardware in #20/#21.

## Preset display on the I/O PCB

Trial the two-digit display on the existing I/O PCB for both variants and
keep the 16 × 8.50 mm window and display center at (10.50, 12.15) mm. Put the
driver on the I/O PCB under #19, using the existing `DISPLAY_SCL` and
`DISPLAY_SDA` allocation. The carrier models below are earlier fit studies.
Any proposal to add a separate display PCB needs an explicit cost and assembly
review with the project owner.

| Houkem 2521 mounting trial     | Face setback | Free lead needed                           | Nominal vertical view |
| ------------------------------ | -----------: | ------------------------------------------ | --------------------: |
| Body seated on the I/O PCB     |      5.10 mm | 2.10 mm through board and past rear face   |                ±13.8° |
| Raised 3.35 mm, soldered leads |      1.75 mm | 5.45 mm through board and past rear face   |                ±35.5° |
| Raised 3.35 mm, stock sockets  |      1.75 mm | 2.03–2.67 mm seated in the socket contacts |                ±35.5° |

The bare display is 6.50 mm deep. At the 10 mm faceplate-to-I/O spacing, seating
it flat puts the emitting face too far back for the ±25° illustrative view.
Start at 1.75 mm setback, which retains ±26.6° with the earlier tolerance
allowance. Measure the exact display before assigning a footprint. Its drawing
gives Ø0.45 mm pins but leaves usable lead length unspecified. Use two stock
Samtec `SL-105-TT-11` strips on the I/O PCB for the first fit check. They give
the nominal 3.35 mm lift. Check seated lead depth, extraction/retention, face
setback, actual pin pattern and supply in hobbyist quantities. Direct solder
remains possible if enough lead reaches the PCB and the display can be seated
repeatedly at the same height. [Display family](https://www.dghongke.com/product/red-green-yellow-white-025-inch-mini-7-segment-led-display-2-digits) ·
[Socket drawing](https://suddendocs.samtec.com/catalog_english/sl.pdf) ·
[Socket price and availability](https://www.samtec.com/jp/products/sl-105-tt-11)

The earlier compact SMT J1 reservation hits nine display tail sites on Mono
and seven on Stereo. A shared through-hole placement trial moves J1 from
y = 13.0 to **y = 17.2 mm**, keeping processor-local x = 10.5 mm and
keeping the display and SEL shaft centers. Rotate the SEL footprint 90° in the
I/O plane as part of the clearance trial. A 19.28 × 5.08 mm body budget leaves
about 0.59 mm in the y direction to a modeled display solder fillet and 1.01 mm
to the nearest rotated encoder tab pad. The nominal Mono lateral gap to the
proposed PROG flange is only 0.32 mm. Check actual J1 body, tails and working
clearance, the rotated encoder pads, screw length and the whole selected PROG
route before locking connector placement. Carry the same mating datums and
pin map across Dev, Mono and Stereo. [SLM drawing](https://suddendocs.samtec.com/prints/slm-1xx-01-x-x-mkt.pdf) ·
[DWM drawing](https://suddendocs.samtec.com/catalog_english/hdwm.pdf) ·
[PROG trial](usb-c-adapter.md#direct-faceplate-fit-study)

Use #19 for the selected display and PCB-side driver. Review sightlines and
clearance in #20 and check powered viewing and physical fit in #107. The combined check
below supersedes y = 17.2 mm as the leading placement trial.

### Combined J1, display and PROG fit

![Socketed display, through-hole J1 and screw-mounted PROG trial on both panels](figures/upper-stack-fit.png)

[Editable drawing](figures/upper-stack-fit.svg)

The solid model keeps each 16 × 8.50 mm window and the 1.75 mm display recess.
It uses the 10 mm faceplate-to-I/O spacing, socket bodies and ten modeled
solder tails, and the 19.28 × 5.08 mm through-hole J1 envelope at the 10 mm
board-to-board spacing. The SparkFun `CAB-15455` screen uses its two-screw
flange and plug drawing, an 8 × 14 mm bounding section for the undimensioned
deep socket mold, and a 0.25 mm PCB margin beyond the mold. The flange ends
at 7.6 mm depth. The deeper mold passes through the board outlines.
[SparkFun drawing](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)

The y = 17.2 mm trial leaves 0.14 mm between the display solder and J1 after
the screening allowance. The rotated SEL's D/E pad also overlaps the assumed
deep PROG body on both panels. The revised trial keeps PROG at y = 20.25 mm
and moves J1 to processor-local x = 9.80 mm and panel y = 17.64 mm. Keep the
+90° SEL footprint rotation and try shaft centers (12.55, 27.40) on Mono and
(22.50, 27.40) on Stereo. On Stereo, try SEL.CV at (9.70, 26.90) to clear the
rotated encoder. These control shifts are proposed for the fit study.

| Clearance, mm                  | Initial Mono | Initial Stereo | Revised Mono | Revised Stereo | Screening allowance |
| ------------------------------ | -----------: | -------------: | -----------: | -------------: | ------------------: |
| Socket solder to J1            |         0.59 |           0.59 |         1.03 |           1.03 |                0.45 |
| Rotated SEL pads to J1         |         1.01 |           1.01 |         1.07 |           1.07 |                0.50 |
| Deep PROG mold to J1           |         0.32 |           5.19 |         1.02 |           5.89 |                0.55 |
| Deep PROG mold to SEL pads     |        −0.70 |          −0.70 |         1.05 |           1.05 |                0.55 |
| J1 body to processor left edge |         0.86 |           0.86 |         0.16 |           0.16 |                0.48 |

Negative gaps indicate overlap. The allowance adds fabrication, solder or
body spread and assembly registration in the worst direction. These are
trial budgets to replace with actual drawings and measurements. The revised
trial leaves about 0.58 mm at the display and 0.47 mm at the Mono PROG mold.
The J1 body may project 0.32 mm past the processor edge under the same screen.
Its end hole center is 0.91 mm from the edge nominally. Check annular ring,
housing overhang, assembly access and case clearance. If the housing must
stay over the PCB, a deep PROG section at most 7.1 mm wide would let J1 shift
right to processor-local x = 10.2 mm with about 0.5 mm screened clearance on Mono.

SparkFun fails the 39.8 mm depth on both panels. The front cable exits at
33.6 mm. With a Ø4.4 mm jacket and an 8.6 mm bend it reaches **44.4 mm**.
The 7.4 mm-thick centered Seed plug alone reaches **40.28 mm** through the
modeled 5 mm axial withdrawal. These independent failures rule out routing
this extender. A stock replacement with the same cable diameter and bend
radius needs first flex at or before 28.5 mm from the panel front to leave a
0.5 mm depth reserve. The Seed plug may project at most 2.72 mm to the rear of
its centerline for that reserve. A side exit changes the front bend requirement.
The actual cable and withdrawal access remain open in [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).

### Moving the preset display upward

Raising the display alone behind the current window gains clearance under
the solder tails but clips the upper view. At a 0.70 mm offset, the full-digit
vertical half-angle on the tighter side falls from 26.6° to 8.5° under the
same edge and setback allowance. Moving it left by a small amount leaves its
lower solder row overlapping J1 in plan on both variants, so the y clearance
is unchanged. It does create more space toward PROG, where the display body
already clears.

Trial moving the **window and display up together by 0.70 mm** and keep the
16 × 8.50 mm dimensions and x = 10.50 mm. The window starts at y = 7.20 mm,
leaving 1.20 mm to the modeled upper rail. The display keeps its centered
view and 1.75 mm recess. Moving J1 up by 0.35 mm in the revised stack, to
y = 17.29 mm, gives 1.38 mm nominal from the display solder to J1 and 1.42 mm
from J1 to the SEL pads on both panels. The screening remainders are 0.93 and
0.92 mm respectively. The PROG depth and Mono-side connector edge checks
still apply. Check the upper rail and panel art before adopting the move.

The script writes measured solid and signed-axis clearances to
`measurements.json` and exports the three configurations of both panels as STEP.

```sh
.venv/bin/python hardware/eurorack/upper_stack_study.py /tmp/t3k-upper-stack --step
```

To screen the current Processor outline and populated footprints, export KiCad
STEP with the origin at the top-left corner of the board outline. Run the same
model with the native Processor and its current J1 x coordinate.

```sh
kicad-cli pcb export step --user-origin 100x30mm --subst-models --no-dnp \
  --output /tmp/t3k-processor.step hardware/eurorack/processor/t3k-euro-processor.kicad_pcb
.venv/bin/python hardware/eurorack/upper_stack_study.py /tmp/t3k-upper-stack-native \
  --processor-step /tmp/t3k-processor.step --processor-j1-x 10.15
```

The native Processor trial, with no PROG relief cut, intersects the screened
SparkFun receptacle boot by 159.40 mm³ on Mono and 56.44 mm³ on Stereo.
The sampled Seed plug envelope clears the native Processor solid at the tested
positions. The model includes nominal Seed and socket contact, so its
zero-distance result gives no free-Z tolerance. The native Processor STEP
alone reaches 35.39 mm from the face. The complete SparkFun route still
exceeds 39.8 mm on both panels. The [shorter Seed socket
study](usb-c-adapter.md#moving-the-seed3-toward-the-face) concerns a separate
stock extender candidate whose full route still awaits a sample.

## Preset display package fit screen

![Rail, aperture and display package comparison](figures/preset-display-fit-screen.svg)

[Editable CadQuery screen](../../hardware/eurorack/display_stack_study.py) ·
[Kingbright mechanical drawing](https://www.kingbrightusa.com/images/catalog/spec/acdc02-41surkwa-f01.pdf) ·
[Houkem 2521 family drawing](https://img.waimaoniu.net/538/538-202108192048050973.jpg)

This earlier carrier comparison used the USB and J1 models with a 20 × 10 mm display envelope.
This baseline screen replaces it with two dimensioned assemblies behind
the original 16 × 6.50 mm aperture centered at (10.50, 12.15) mm on both
panels. It checks the package, terminal and PCB geometry against the
representative rail, faceplate, direct GCT inlet and harness, SEL body
and J1. The later viewing-angle trial compares the taller window now
shown in the active sketches.

| Original-opening screening result              | Kingbright ACDC02-41SURKWA-F01                                                     | Houkem 2521                                                |
| ---                                            | ---                                                                                | ---                                                        |
| Digit height                                   | 5.08 mm                                                                            | 6.00 mm                                                    |
| Package and recommended lands                  | 14.1 × 8 mm visible reflector, 14.1 × 10 mm terminal substrate, 12.80 mm land span | 12 × 7 × 6.5 mm body, nine 0.45 mm leads on a 2.54 mm grid |
| Upper rail clearance on either panel           | 0.25 mm pad intrusion and 0.75 mm carrier intrusion                                | 1.65 mm                                                    |
| Nearest assembly surface to J1 on either panel | 7.55 mm                                                                            | 1.60 mm, including rear support/connector budgets          |
| Minimum to direct USB assembly, Mono / Stereo  | 3.86 / 14.02 mm                                                                    | 3.86 / 14.02 mm                                            |
| Nominal vertical sightline to the full digit   | ±22°                                                                               | ±8°                                                        |

The Kingbright landing geometry uses the published 2.8 mm land length
and 10.0 mm row spacing, with 0.50 mm from copper to the carrier edge.
At the current center the top lands start at panel y=5.75 mm and the
carrier at y=5.25 mm. The rail budget extends to y=6.00 mm.
An 0.80 mm downward shift of the carrier and aperture would leave
only 0.05 mm each to the Mono SEL envelope and rail with this carrier.
A measured rack rail or a different pad or package geometry is needed
for manufacture. Check any shortened solder pattern on a coupon.

The Houkem screen uses a 0.8 mm carrier and assumes trimmed tails and
solder no more than 0.50 mm beyond it. Those features stop at z=9.55 mm.
Front-side guide and lead-landing budgets extend to the I/O face at
z=11.60 mm. The public drawing omits lead length and tolerances and
shows digits without decimal points. The support and cable landing
are placement budgets. They need an actual mounting and connector design.

The sightlines use a straight aperture and centered illuminated segments
at a 1.75 mm face setback, with no lens or tolerance allowance. For example,
a nominal ±25° unobstructed vertical view of the 6.0 mm digits at that
setback would take about 7.63 mm aperture height. #8 owns the readable
viewing requirement and status presentation. #19 selects the exact display,
housing, driver and mounting, including any lens and area for the cable.
#20 reviews the nominal stack and tolerance envelopes. #107 checks the populated
stack and real rail/light conditions. Switch selection remains under #18/#20.

```sh
.venv/bin/python hardware/eurorack/display_stack_study.py /tmp/t3k-display-fit \
  --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step \
  --gct-step /path/to/USB_C_Receptacle_GCT_USB4085.step
```

### Houkem viewing-angle and lead-reach trial

![Houkem display setback and sightlines](figures/preset-display-viewing.svg)

The active sketches use the 16 × 8.50 mm window and show a two-digit
readout. The Houkem 2521 and Kingbright ACDC02-41SURKWA-F01 both cover
preset numbers 1–61. #8 still owns how loading and error states use
the segments.

Keep the display centered at (10.50, 12.15) mm and keep each USB-C inlet
at its current center. In this CAD trial, depth is measured from the
**finished front surface**. Thus on the 1.6 mm FR-4 stack the back of the
faceplate is at 1.60 mm, the I/O front at 11.60 mm and the I/O rear at
13.20 mm. The 0.75 mm case recesses the emitting face below the front
while inserting the display body 0.85 mm into the cutout.

| Centered opening (mm) | Emitting face setback (mm) | Nominal vertical view | With trial allowance | CAD result on both         |
| ---                   | ---:                       | ---:                  | ---:                 | ---                        |
| 16 × 6.50             | 1.75                       | ±8.1°                 | 0°                   | Baseline fits              |
| 16 × 6.50             | 0.75                       | ±18.4°                | 0°                   | Body intersects faceplate  |
| 16 × 8.50             | 1.75                       | ±35.5°                | ±26.6°               | Fits                       |
| 16 × 8.50             | 0.75                       | ±59.0°                | ±45.0°               | Fits                       |
| 16 × 9.00             | 1.75                       | ±40.6°                | ±32.0°               | Fits, smaller print margin |

Angles are vertical half-angles for the entire centered 6 mm glyph
through an open, straight-edged window. The trial allowance consumes
0.25 mm at the worse vertical edge and adds 0.25 mm of effective setback.
It exposes sensitivity to alignment and depth and is an illustrative
budget. A filter, bezel, device brightness and contrast at an angle
still need checking with a powered sample.

The 8.50 mm aperture runs from panel y=7.90 to 16.40 mm and leaves
0.72 mm to the actual PRESET text outline, or 0.61 mm if the concept's
0.22 mm window outline is retained. It gives 0.75 mm above and below the
7.0 mm package, 1.90 mm from the aperture to the modeled upper rail
edge and preserves the stock 16.00 mm opening width. The 9.00 mm
aperture leaves 0.47 mm to the PRESET text, or 0.36 mm with the concept
outline. Both 8.50 mm options clear the assembled display-to-rail budget
by 1.65 mm and J1 by 1.60 mm, and leave 3.86 mm to the direct USB
assembly on Mono and 14.02 mm on Stereo. They also clear the modeled
USB harness and service withdrawal positions.

A direct I/O mount buys depth only by standing the display off the
board. At the original setback this takes a 3.35 mm body-to-board gap
and at least 5.45 mm of free lead. At 0.75 mm setback it takes a
4.35 mm gap and at least 6.45 mm of free lead. Each lead length
includes 1.60 mm through the I/O PCB and a 0.50 mm solder-side
projection. The manufacturer's drawing specifies pitch and diameter
and leaves usable free lead length unqualified. Even with long
enough leads, the modeled J1 keepout catches 9 of 9 pin tails on Mono
and 7 of 9 on Stereo.

A front-side 0.80 mm carrier with a hard mechanical seat uses only
1.30 mm of free lead for the same solder projection. In the 0.75 mm
setback case, its rear is 3.55 mm forward of the I/O face and the
trimmed tails stop 3.05 mm forward. The carrier can be supported off
the I/O PCB and route to an I/O landing below J1. The modeled landing
starts at y=17.65 mm, 0.65 mm beyond the rear J1 edge in plan. The
carrier supports and cable or interconnect landing are placement
budgets. Put the display insertion depth on a spacer or frame and
keep assembly loads off the bare leads. Preserve the tested aperture
if a dark bezel or filter is used.

For the #20 coupon, start with 16 × 8.50 mm and the 1.75 mm setback.
Compare against a 0.75 mm shim position on the same fixture. Measure
lead length from the package seating feet, check trim and solder after
assembly, and view the lit digits at both angles and under rack
lighting. Check the actual rail, connector, and any filter with the
stack assembled. The active panel drawings remain provisional.

Run the existing [CAD study](../../hardware/eurorack/display_stack_study.py)
with `--viewing-trial` to export both 8.50 mm assemblies for each panel
and a JSON report covering all cuts and direct-mount conflicts.

## Compact USB-C extender trial

This earlier study evaluated the UT2H-UT4F. See the [current PROG mounting
requirements and catalog screen](usb-c-adapter.md#direct-faceplate-fit-study).

Use the existing vertical jack centers at (25.34, 12.25) mm on Mono and (35.50, 12.25) mm
on Stereo. The Mono display carrier ends at x=20.50 mm and the panel ends at x=30.18 mm.
This leaves 4.84 mm on each side of the jack center. Allowing 0.25 mm per side gives a
**9.18 mm maximum centered width** for the assembled inlet and support in the shared rear
plane. A centered 12.00 mm-high package also leaves 0.25 mm to the illustrative upper rail
band at y=6.00 mm.

The earlier study used the [ADT-Link UT2H-UT4F](https://www.adtlink.cn/en/product/UTT2-MF-12P.html),
a USB 2.0 flat extender with a right-angle male end for the Seed3. The supplier lists short
lengths and [offers samples](https://www.adt.link/product/UTT2-MF-12P-Shop.html). Confirm the
required lead length along the actual route before ordering. Measured in CadQuery from
`UT2H-UT4F 20260507.step` in the [manufacturer archive](https://www.adtlink.cn/download/UTT2-MF-12P.ZIP),
the receptacle mouth is 3.16 × 8.94 mm and the female section's sleeve is 3.70 × 10.40 mm
across the panel. The sleeve ends 25.41 mm from the mating face. A centered 4.00 × 10.50 mm rectangle covers the
modeled receptacle and sleeve in projection. That leaves **2.84 mm to each side of the Mono
lane**, the same margin to the Stereo right edge, and **1.00 mm to the illustrative upper rail**.
The front model still uses the provisional slot and separate conservative USB proxy.

![Plan-view clearance of the compact USB-C inlet at the existing Mono and Stereo positions](figures/usb-c-extender-plan-fit.svg)

The [full route and retainer trial](#full-usb-c-route-and-retainer) shows a split
collar, rear stop and mechanically supported I/O mounting foot to take plug loads.
Check full seating through the trial faceplate, capture and strain relief. The 9 mm sketch
aperture allows just 0.06 mm total along the mouth's long axis before tolerance. Size the final
aperture from a sample and the fabricator's cutout tolerance. The 25.41 mm sleeve reach crosses
the centered J1 reservation and the PCB slabs. The [3D stack trial](#usb-c-and-j1-3d-stack-trial)
checks a compact, offset J1 and a relief through both boards.

For #107, use the #21 procedure to bench-check CC, D+/D−, VBUS and shield continuity, C-to-C with both external plug
flips and both orientations of the internal plug, plus an A-to-C host lead. Exercise serial
enumeration, software-triggered DFU and a preset-bank upload. Check the USB/rack power
combinations and backfeed from the [inter-board contract](dev-v1-board-interface.md).
The LogiLink CUA0105 is a molded comparison and the GCT USB4120-03-C is a shallow
board-mounted fallback. See the [candidate drawings](component-datasheets.md#indicators-switches-and-connectors).

## USB-C and J1 3D stack trial

![Mono upper stack plan and section with compact J1 and PCB relief](figures/usb-c-j1-stack.svg)

[Editable study generator](../../hardware/eurorack/usb_j1_stack_study.py) ·
[Product connector placement](dev-v1-board-interface.md#compact-product-j1-and-usb-relief-trial)

Run `.venv/bin/python hardware/eurorack/usb_j1_stack_study.py /tmp/t3k-usb-fit` from the
repository root to check intersections and export editable STEP envelopes for both variants.
The drawing shows the tighter Mono case.

This study measures depth **from the finished front surface**. Add 1.60 mm to the z
coordinates in [Reference planes and checks](#reference-planes-and-checks) to use
this datum with the FR-4 trial. The 10 mm fit coupon puts the front I/O face at
11.60 mm, the back I/O face at 13.20 mm and the processor faces at 23.20 and
24.80 mm. J1 spans the two inward PCB faces. This uses the longer-bushing
encoder and common pot/jack seating plane from the fit coupon.

| Trial envelope           | Geometry and clearance                                                                                                                                                                                                             |
| ---                      | ---                                                                                                                                                                                                                                |
| ADT-Link sleeve          | Use a 4.00 × 10.50 mm padded body at each existing socket center. It clears the display carrier in plan by 2.84 mm on Mono and 13.00 mm on Stereo. Its measured sleeve begins 5.41 mm behind the mating face and ends at 25.41 mm. |
| Panel-supported retainer | Allow 6.60 × 11.50 mm in plan from 1.60 to 7.00 mm behind the face. Its plan gap to the display carrier is 1.54 mm on Mono and 11.70 mm on Stereo.                                                                                 |
| Display carrier          | Limit the modeled carrier, tails, hardware and local cable structure to 10.00 mm depth. This leaves 3.20 mm to J1 in depth where they overlap in plan. Check this limit on the selected display assembly.                          |
| Compact J1               | Use the trial Samtec 40-position 10 mm mated pair in a 19 × 8 mm envelope offset to processor-local (10.50, 5.00) mm. It clears the 5.00 × 11.50 mm board passage by 1.75 mm on Mono and 6.83 mm on Stereo.                        |
| Board relief             | Pass the sleeve through the upper-right relief in the I/O and shared processor PCB. Its end lies 0.61 mm past the back processor face. Start the flex bend behind that face.                                                       |

Both cases clear the modeled display carrier and compact J1 at the existing front openings.
The 0.61 mm depth figure describes sleeve emergence past the processor. The model checks a 5 mm-radius initial bend toward the center, behind the processor. Establish
the qualified bend radius and the rest of the path to the Seed3 plug with a sample. Check the actual faceplate opening
and USB plug seating, the panel-supported retainer and extraction, the display depth and
solder projections, the J1/J2 mated bodies and pin mapping, the board-edge copper and
standoff clearances, and the Seed3 and rail envelopes. Keep these as explicit #20/#21/#35
fit checks before freezing the layout.

## UT2D-UT4D clip and cable route

The printed retention in this historical study is retired from the kit. The
cable route remains a fit reference for the [direct faceplate fit study](usb-c-adapter.md#direct-faceplate-fit-study).

The [ADT-Link UT2D-UT4D](https://www.adtlink.cn/en/product/UTT2-MF-13P.html)
is a preterminated assembly with a low-profile right-angle Seed3 plug. The
clip attaches directly to the front I/O PCB in both panels. The fixed 4.00 ×
9.55 mm PROG openings remain at (25.34, 12.25) mm on 6 HP Mono and (35.50,
12.25) mm on 8 HP Stereo, measured from the upper left of the panel. Use the
broader I/O edge relief. The Seed3 plug must exit forward to stay within the
39.8 mm depth target. [PROG wiring and sample checks](usb-c-adapter.md#kit-assembly)

The model uses the May 7, 2026 vendor STEP for the connectors and transition
positions. The assembly contains a separate open surface for the Seed-end
heat-shrink. The gap between the modeled sleeves is about 24.91 mm in that
drawing. Use the supplier's definition of ordered length as the
exposed ribbon span for the stock lengths under comparison. Model 1.40 mm
ribbon thickness from the product description and 8.62 mm width from the
STEP. Use a 6 mm centerline radius as a comparison target. Verify actual free
length, rigid transitions and permitted bending
and twist on a sample. [Model archive and wire-length definition](https://www.adtlink.cn/en/product/UTT2-MF-13P.html)

The removable clip base and keeper capture the front sleeve around its two
axial stops. Use two 2.20 mm mechanical holes in the I/O board, at X = PROG +
1.67 mm and Y = PROG + 8.80 mm and +12.90 mm. The keeper shares the upper M2
screw with the base. The rear throat lets the ribbon leave the clip without
pinching it. The I/O-board standoffs carry plug forces to the panel. The cable
arrives terminated and passes USB signals without a carrier PCB or any
connections on J1/J2. [Editable clip study](../../hardware/eurorack/usb_adt_13p_clip_study.py)

![Direct-to-I/O clip with its keeper and mounting screws](figures/usb-adt-13p-clip.svg)

The clip geometry stops the supplier sleeve in both insertion and extraction
directions. Nominal clearance between the seated sleeve and clip is 0.064 mm
on both variants. Before fixing the clip dimensions, use a coupon to verify
that the sleeve fits and bears those loads without moving or loading the
ribbon joints. Measure actual stock length and bend, check the grip on the
Seed plug with the boards assembled, then exercise both front plug
orientations under [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).

The full sleeves put the seated exit-to-exit distances at 29.46 mm on Mono
and 32.02 mm on Stereo. A path that ignores all obstructions and twist still
needs at least 38.04 mm on Mono and 40.45 mm on Stereo at R6 to match both exit
directions. Even at the much tighter R2.4 used in the modeled 50 mm return,
the necessary length on Mono is at least 32.89 mm. The 30 mm length falls
short. The lower bound comes from the loss of forward progress while the
cable turns away from its entry and exit tangents.

The straight Seed-end heat-shrink runs forward from Z 34.35 mm to 19.35 mm.
It crosses the existing processor PCB at Z 23.20–24.80 mm on both panels,
regardless of cable length. The trial adds one **10.40 × 12.50 mm** slot with
0.80 mm corner radii between the Seed socket rows. It spans X = Seed USB center
±5.20 mm and Y = 27.60–40.10 mm on the panel. The slot carries the sleeve and
the ribbon's return. The exact sleeve surface clears the processor at 0, 2.5
and 5 mm of Seed plug withdrawal. Include routing, socket, and structural
checks before adding this cutout to the processor design.

The 100 mm trial used a rear loop to take up the extra ribbon. It stayed
within 39.8 mm when seated, but touched the clip in the Mono trial and crossed
itself on Stereo. The longer cable needs a different slack path and its own
service check.

![50 mm route on both panels showing Seed plug withdrawal](figures/usb-adt-13p-route.png)

**The 50 mm route is the shortest stock length that clears in this CAD study.**
The combined model passes the seated, 2.5 mm and 5 mm withdrawal checks on
both panels. Across the sampled motion, the cable and clip stay within
**38.49 mm** of the faceplate, leaving **1.31 mm** to the depth limit. The
nearest modeled clearance to a provisional solder-side terminal envelope is
0.15 mm on both panels. The board placement and PCB routing still need review.

The ribbon passes through the clip axially, turns in behind the
processor, and passes forward through the shared slot. A 2.40 mm centerline
return bend brings the ribbon back to the sleeve below the board. This is the
tightest bend in either variant. The routed span's sampled twist rate peaks at
about 22 degrees per mm. The 5 mm withdrawal trial leaves 0.45 mm
axial disengagement beyond the assumed 4.55 mm mating depth. The sample must
show that the bend and twist are repeatable and that the plug can be gripped
without loading the sleeve or the ribbon. The manufacturer provides no numeric
bend or twist limit. [ADT-Link product notes](https://www.adtlink.cn/en/product/UTT2-MF-13P.html)

[Route model](../../hardware/eurorack/usb_adt_13p_route_study.py) ·
[50 mm cable path data](../../hardware/eurorack/usb_adt_13p_route_study.json) ·
[100 mm trial data](../../hardware/eurorack/usb_adt_13p_100mm_trial.json) ·
[Vector route drawing](figures/usb-adt-13p-route.svg)

Run the two studies from the repository root using CadQuery, NumPy and SciPy.
Both import the May 7, 2026 ADT STEP from the manufacturer's archive. The
clip study exports the individual clip parts and the route study can export
the two assemblies in the seated and withdrawn positions.

```sh
adt_step='/path/to/UT2D-UT4D 20260507.step'
python3 hardware/eurorack/usb_adt_13p_clip_study.py /tmp/t3k-adt-clip \
  --cable-step "$adt_step" --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step --assembly
python3 hardware/eurorack/usb_adt_13p_route_study.py /tmp/t3k-adt-route \
  --adt-step "$adt_step" --step
```

## Full USB-C route and retainer

This comparison predates the [archived I/O clip and 50 mm extender](#ut2d-ut4d-clip-and-cable-route).

![USB-C route and service on both panels, with the inlet retainer load path](figures/usb-seed-route.svg)

[CadQuery source](../../hardware/eurorack/usb_seed_route_study.py)

The USB-C openings remain at their established centers. The model uses the
[ADT-Link UT2H-UT4F](https://www.adtlink.cn/en/product/UTT2-MF-12P.html), including the
fixed ends and the right-angle male projecting toward the back of the module. Its cable
center is offset 1.10 mm inboard at the vertical inlet. The supplier STEP shows a
7.83 × 1.44 mm free ribbon cross-section. The checked model rounds it to 8.00 × 1.50 mm.
The earlier route assumed **88 mm of bendable span between rigid sleeves** for both
variants. The model's 50 mm drawing only has about 29.43 mm between sleeves, and the
supplier's catalog cable length does not establish the usable length of a different sample.

Place the [official Seed3 Rev5 model](https://docs.daisy.audio/hardware/Seed3/#cad-files)
on the back of the shared processor with the USB mouth towards the panel top. The trial
mouth center is (11.59, 42.00, 36.58) mm on Mono and (16.67, 42.00, 36.58) mm on Stereo
in panel coordinates, with the local processor x coordinate at 10.50 mm on both.
The 8.50 mm carrier-to-Seed seating height is a socket envelope. Verify the fitted
socket, stem engagement and pin-tail clearance. The position of the remaining carrier
parts and the chosen case are open.

After passing the PCB relief, two R6 bends move the ribbon inward. A straight 24 mm
section turns the ribbon through 90°. Two further R6 bends form the return into the
Seed plug. R6 is the **centerline** radius and the nominal inside radius is 5.25 mm.
ADT-Link permits bending and folding and publishes no minimum bend radius, twist
rate or flex-cycle limit. The geometry reserves space for this trial. Qualify flex
strain, shield and data continuity through installation and service on a sample.

| Clearance or travel                                       |           6 HP Mono |         8 HP Stereo |
| ---                                                       |                ---: |                ---: |
| Deepest cable point, seated                               |            71.30 mm |            68.76 mm |
| Deepest cable point, during 10 mm Seed plug withdrawal    |            76.30 mm |            73.76 mm |
| Trial side-jaw tool envelope at Seed plug                 | 16 mm overall width | 16 mm overall width |
| Representative 8 × 14 mm front plug overmold to side edge |             0.84 mm |             0.84 mm |

The swept rigid plug and the rear tool approach clear the modeled obstacles. Ribbon
volumes were checked at 0, 2.5, 5, 7.5 and 10 mm withdrawal with a constant 88 mm free
length. As the plug travels 10 mm towards the panel top, the return bends move 5 mm
rearward to take up the slack. Seat and disconnect the internal plug with the module
removed and unpowered, gripping the rigid end from the exposed rear. The 10 mm
travel includes disengagement margin over the
[USB Type-C plug shell length](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=59).
The installed depths describe the USB route. Check case and power connector clearance
separately and qualify the tool reach, cable guide, front plug and adjacent-module
access on the assembled prototype.

The ADT-Link inlet has no integral panel flange or thread. The proposed captive bracket
uses a split collar behind the faceplate to register the shell and stop outward movement.
Two thin sides bridge the notch to a fork at the far end of the sleeve. The fork leaves
the flex free and stops inward motion if the sample presents a rigid shoulder there.
The bracket's narrow mounting foot is below the notch, at x = USB center ±1.70 mm and
panel y = 17.75 to 24.00 mm. Fasten it to the I/O PCB, which must be mechanically
supported from the panel by standoffs. The load path runs through the bracket and
standoffs. The flex and USB solder terminations carry no intended panel insertion load.
Confirm the actual shoulder, fasteners, stiffness and repeated insertion loads before
settling the bracket.

Run the check with the tracked [official STEP](../../hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step)
from the repository root.

```sh
.venv/bin/python hardware/eurorack/usb_seed_route_study.py /tmp/t3k-usb-seed   --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step
```

The generator exports seated and withdrawn assemblies and the plug and tool sweep for each variant.
The I/O and processor outlines, selected part poses and cable envelope are design-study inputs.
Use the fit and electrical checks in #20, #21 and #35 before releasing the board stack.

## PCB-mounted USB-C inlet option

This is a historical comparison. The [product PROG mounting](usb-c-adapter.md#kit-assembly)
uses a factory-terminated connection and catalog retention.

The fixed inlet centers allow a centered body up to 9.18 × 12.00 mm, with 0.25 mm
nominal clearance to the panel edge, Mono display carrier and illustrative upper rail.
The smallest threaded barrel found in this search was the
[Jinbeili M11](https://www.jbl-ec.com/usb-20c-f-02hl02-m11-panel-mount-usb-type-c-connector-bulkhead-product/).
Its barrel alone would cross the right edge by 0.66 mm at the 4.84 mm setback.
The [Adafruit 6069](https://www.adafruit.com/product/6069) starts at a 12 mm round
mounting hole. The [SparkFun 6-inch extender](https://www.sparkfun.com/panel-mount-usb-c-extension-cable-6.html)
places its screw holes 18 mm apart. Rotating it for our opening puts its upper fastener
at panel y=3.25 mm, in the rail band. No catalog threaded extender was verified for both
panels at the current openings.

This comparison modeled the **Amphenol 12401951E412A**. The
[manufacturer drawing](https://cdn.amphenol-cs.com/media/wysiwyg/files/drawing/12401951.pdf)
gives 12.00 ±0.15 mm from PCB seating plane to mouth. At the trial I/O front plane,
11.60 mm behind the finished 1.6 mm FR-4 face, the mouth sits 0.40 mm proud nominally.
Its rotated body measures at most 6.74 mm horizontally × 9.35 mm vertically in the
drawing. That leaves 1.47 mm to the Mono display carrier and to the right edge on
both panels, and about 1.58 mm to the illustrative rail band. The shell stakes
project 0.80 mm nominally past the back of the 1.6 mm I/O board. Its rotated copper-land
envelope leaves about 0.58 mm to the compact Mono J1 working envelope before
courtyard allowances. Qualify solder fillets, standoffs and plug force in the assembly.
The long axis of the mouth measures 9.15 ±0.20 mm, so size the existing 9 mm slot and
recheck the `PROG` legend against the final cutout at the same center. A
[quantity-one sample](https://www.digikey.com/en/products/detail/amphenol-cs-commercial-products/12401951E412A/13683005)
uses SMT signal contacts and through-hole shell stakes. Restore the I/O PCB locally
in the former sleeve opening to mount the footprint. Budget nearby rigid PCB support
so the shell stakes and standoffs carry external plug loads. Review the new harness
before reclaiming the processor-side relief.

The [GCT USB4220-03-1040-C](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/6448/USB4220-03-Product%20Drawing.pdf)
is a 16-contact USB 2.0 fallback. Its 10.40 mm profile would recess its mouth 1.20 mm
on the existing I/O plane. The manufacturer specifies a 1.20 ±0.10 mm PCB in the
footprint drawing. A mechanically supported raised local PCB can match that footprint
and put the mouth nearer flush. Check actual plug seating and local mounting.

Prototype the vertical receptacle with a **short, replaceable USB 2.0 harness to the
Seed3's existing USB-C plug**. A keyed board connector avoids flying-wire assembly.
The harness replaces the long female sleeve and allows a different cable route.
Depth and service benefits depend on the new route and Seed plug geometry.
Carry VBUS, ground/return, shield, D+/D− and the CC paths deliberately. Keep CC1
and CC2 distinct. Verify the actual plug pinout, orientation, USB/rack power and DFU
with A-to-C and C-to-C host cables as in #21. Treat this as a qualified internal
pass-through implementation.

A second passive Type-C receptacle and a commodity C-to-C lead adds another
reversible mating. Standard C-to-C cables carry one CC conductor, so the two links
can select different CC paths. An active USB 2.0 hub with separate Type-C upstream
and downstream roles is an option for a standard detachable C-to-C internal cable.
See the [USB Type-C specification, section 2.2](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf#page=31).

Routing through J1 is possible as a separate design trade. The 40-position trial has
ten physical positions unassigned. Reassigning any would require a paired data path,
adjacent return and explicit CC/VBUS/shield treatment. The processing board still
needs a connection to the Seed3 plug. The onboard USB data pair does not appear on
the Seed3's 40-pin headers. Using D29/D30 instead would change the reserved pin plan
and the application and DFU path. See the
[Seed3 interface map](interfaces.md) and [Daisy's bootloader builds](https://daisy.audio/blogs/blog/daisy-bootloader-now-open-source).

### Fixed-opening Amphenol harness trial

![Upper-panel threaded extender clearance and seated USB route depths on both variants](figures/usb-inlet-options.svg)

[CadQuery trial source](../../hardware/eurorack/usb_amphenol_harness_study.py) ·
[Official Seed3 Rev5 CAD](https://docs.daisy.audio/hardware/Seed3/#cad-files)

The Amphenol 12401951E412A model kept the existing inlet centers. The STEP
trial uses a provisional **4.00 × 9.55 mm** opening at
(25.34, 12.25) mm on Mono and (35.50, 12.25) mm on Stereo, 90° rotated.
The visible face remains the depth datum. Restore the I/O PCB at the connector.
Keep the shared processor's upper-right relief. Check the actual shell, panel
outline, insertion stop and retention at the chosen faceplate thickness.

Put the keyed cable header on the rear of the I/O PCB, 0.60 mm inboard of the
front receptacle. The 9.4 × 8.0 × 4.2 mm modeled mated envelope occupies
panel y=21.5–29.5 mm and depth z=13.2–17.4 mm. The cable exits toward the module
top at y=21.5 mm, z=17.0 mm. A side-entry JST SH 7-position plug and header
are the first candidates for that envelope. Use a shielded USB 2.0 round
cable with a 3.2 mm maximum OD and three **R6 mm centerline** bends. Pass
through the processor relief, turn inward behind the processor, then turn back
down into the Seed3. The cable needs a 4.4 mm inside bend radius in this model.
The cable assembly and its bend limit need sample verification.

Use a purpose-built straight Seed plug with a boot no bigger than **11.0 mm
wide × 6.4 mm deep × 14.0 mm from the mating face toward the cable**.
The horizontal GCT USB4155-03-C on a slim rigid paddle is a layout candidate
for that assembly. The A5/B5 contacts remain separately accessible. Budget
keyed harness positions in the order CC1, CC2, VBUS, GND, D−, D+, shield.
Confirm orientation and pin numbering with the actual parts. Preserve the
D+/D− pair, both CC paths and the shield/return through both ends. Use the Seed's
existing device termination and measure both end orientations, including
electronically marked Type-C host cables, preset upload and DFU with USB-only
and rack-powered combinations in #21. Qualify joint strain relief, signal
continuity and VBUS drop on the finished assembly.

| Nominal CAD result                                             | 6 HP Mono     | 8 HP Stereo      |
| ---                                                            |          ---: |             ---: |
| Free flexible cable between rigid housings                     |      43.50 mm |         48.58 mm |
| ADT-Link route depth, seated                                   |      71.30 mm |         68.76 mm |
| Amphenol route depth, seated and through 10 mm Seed withdrawal |      39.78 mm |         39.78 mm |
| Seated depth saved                                             |      31.52 mm |         28.98 mm |
| Depth saved during 10 mm Seed withdrawal                       |      36.52 mm |         33.98 mm |
| Minimum cord/boot clearance to processor in checked poses      |       0.30 mm |          1.00 mm |
| Minimum cord/boot clearance to J1 in checked poses             |       2.05 mm |          7.13 mm |

The bend lane moves 5 mm toward the top as the plug withdraws 10 mm, keeping
the free length and depth constant. The CAD checks cable and boot at five poses,
the rigid plug and blade sweeps, a 16 mm-wide rear jaw approach at the Seed and
4 mm of I/O plug extraction travel. Disconnect the Seed first with the module
removed and unpowered. Test how the cable moves in a loose guide and check the
0.30 mm Mono processor clearance and 0.30 mm nominal gap between the I/O
unplug sweep and the inlet stakes against assembled tolerances in #20/#35.
The measurements cover the USB route. Case depth also depends on the power plug
and the rest of the carrier.

To export both assemblies and travel envelopes, run from the repository root.

```sh
.venv/bin/python hardware/eurorack/usb_amphenol_harness_study.py /tmp/t3k-amphenol \
  --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step
```

### Threaded extender with a lowered opening

Omitting the port legend in this trial creates vertical room. Both openings still sit
**4.84 mm from the right edge**. A round 11 mm mounting hole would break the
edge by **0.66 mm** at any height. A typical 14 mm retaining nut extends
**2.16 mm** past the edge and needs at least **2.66 mm** of inward shift with
a 0.50 mm edge allowance. The [Adafruit 6153](https://www.adafruit.com/product/6153)
provides those fit dimensions. Its local CC pull-downs make it a mechanical
stand-in. The [Adafruit 6069](https://www.adafruit.com/product/6069)
preterminated extension needs a 12 mm hole at minimum.

On Mono, even at the furthest-out legal center of a bare 11 mm hole
(x=24.68 mm, zero edge margin), the barrel needs y≥20.73 mm to clear the
display carrier and y≤15.35 mm to stay above SEL. A sleeve that reaches
J1 would need y≥21.17 mm at that x. Moving below SEL reaches the LOW pot.
A new round-bulkhead pocket would require relocation of hardware.

The [SparkFun CAB-15455](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)
has two M3 threaded inserts and an 8.0 × 26.4 mm flange. A trial y=19.70 mm
gives 0.50 mm from the flange to the upper rail and puts the fasteners at
y=10.70 and 28.70 mm. At the existing x, that flange reaches 0.25 mm into
the Mono SEL working envelope and 1.89 mm into the Stereo envelope.
Moving 0.45 mm outward on Mono gives 0.20 mm nominal to SEL and 0.39 mm to
the edge. Even with zero edge allowance, the Stereo flange would intrude at
least 1.05 mm into its SEL envelope. The rigid overmold also reaches
through both board planes and would require deeper reliefs. This option needs
changes to more than the USB legend and center height to work on both variants.

The [GCT USB4085-GF-A](https://gct.co/connector/usb4085) gives a hand-soldering
option with all signal pins through-hole, USB 2.0 data and separate CC contacts.
Its right-angle mounting needs a small supported PCB perpendicular to the I/O
board, with a plug-in harness and load support at the face. Check the carrier,
solder tails, rail, display and insertion travel at the existing centers before
selecting it. The retained ADT-Link remains the preterminated assembly option
at the current center with the route depth shown above.

### Fixed-opening through-hole GCT carrier trial

![GCT carrier clearances, perpendicular joint and depth comparison](figures/usb-gct-carrier.svg)

[Editable CadQuery study](../../hardware/eurorack/usb_gct_carrier_study.py) ·
[GCT USB4085 Rev B drawing](https://gct.co/files/drawings/usb4085.pdf) ·
[GCT Rev B form-and-fit notice](https://gct.co/files/pcns/gct%20usb4085%20b%20pcn%2020230426.pdf)

Place the USB4085-GF-A mouth flush and keep the current vertical opening
centers at (25.34, 12.25) mm on Mono and (35.50, 12.25) mm on Stereo. The
nominal 8.94 × 3.16 mm shell fits the 4.00 × 9.00 mm concept slot with
only 0.03 mm to each end. The trial uses the same **4.00 × 9.55 mm** cutout
as the Amphenol study at those centers. This gives 0.305 mm nominal to
each end before tolerance and assembly offset. The CAD uses the KiCad
USB4085 part and Daisy's Seed3 Rev5 STEP.

The connector's PCB lies perpendicular to the I/O PCB. Mount the housing
inboard and expose its solder side toward the right edge. Use one shared
**0.80 mm FR-4 daughterboard** per module. Its main outline is about
10.7 × 9.1 mm, with two tabs extending its maximum depth dimension to 11.3 mm.
The tabs locate in routed slots on the I/O PCB. Separate structural joint
lands transfer push and pull through the I/O PCB and its panel standoffs.
Seven accessible solder lands at the 90° corner carry the same USB nets as
the rear harness. This assembly uses a fixed soldered joint. A detachable
version could use a through-hole right-angle header on the daughterboard
and a straight mating socket on I/O, with separate retention. Place that
pair below the shell and check its tails against the existing rear header.
It adds two connector parts to the BOM.

The 0.85 mm-pitch GCT through-hole contacts have 1.60 mm tails and remain
accessible for soldering and inspection. Check fill on the 0.80 mm front
shield stakes and reinforce the structural tabs as needed on the coupon.
Test repeated plug insertion and extraction up to the connector's 20 N rating,
including the I/O standoffs. The mechanical diagram reserves solder and
retention envelopes. Test the actual joints and tolerance stack before layout
freeze. Reuse the rear I/O cable header and short Seed harness, including
the separate CC paths and shield. This bypasses J1 electrically.

| Nominal CAD measurement                                      | 6 HP Mono     | 8 HP Stereo      |
| ---                                                          |          ---: |             ---: |
| GCT inlet assembly to display carrier                        |       3.26 mm |         13.42 mm |
| GCT inlet assembly to compact J1                             |       4.86 mm |          8.75 mm |
| Inlet assembly to upper rail                                 |       0.90 mm |          0.90 mm |
| Inlet assembly to right edge, including solder working space |       0.64 mm |          0.64 mm |
| GCT receptacle body depth from face                          |       9.17 mm |          9.17 mm |
| Amphenol receptacle body depth from face                     |      11.60 mm |         11.60 mm |
| Complete installed USB route, either inlet                   |      39.78 mm |         39.78 mm |

The clearances for the inlet are 3D minimum distances to the working display
and J1 envelopes. The full installed depth is still set by the Seed boot.
The cable and boot clear at five poses over 10 mm Seed withdrawal. Minimum
cable/boot clearance to J1 is 2.05 / 7.13 mm and to the processor is
0.30 / 1.00 mm (Mono / Stereo). The I/O plug withdrawal sweep also clears.
Check the narrow Mono processor relief, the solder envelope at the right
edge and USB seating with the coupon when available. Use #20/#35 for mechanical
design review and #107 for assembled fit, enumeration, both cable orientations,
preset upload and DFU.

To export both assembled variants, the carrier details and service envelopes, run
from the repository root and point the last flag at the installed KiCad model.

```sh
.venv/bin/python hardware/eurorack/usb_gct_carrier_study.py /tmp/t3k-usb-gct \
  --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step \
  --gct-step /path/to/USB_C_Receptacle_GCT_USB4085.step
```

#### Direct Seed3 harness and mechanical-only I/O mount

![Direct plug-in harness on the GCT carrier](figures/usb-gct-direct-harness.svg)

[Editable CadQuery study](../../hardware/eurorack/usb_gct_direct_harness_study.py) ·
[Hirose DF13 header](https://www.hirose.com/en/product/p/CL0536-0156-0-25) ·
[Matching cable housing](https://www.hirose.com/product/p/CL0536-0006-8-00)

This earlier GCT model plugged a dedicated harness directly into a 0.80 mm
carrier. Its inboard face held the 7-position DF13-7P-1.25DS(25), with the
pin row along module depth and the matching keyed housing toward the module
top. The modeled carrier extended through the I/O plane on both variants
while keeping the 4.00 × 9.55 mm front opening fixed.

The I/O PCB captures the carrier at its two locating tabs. Use isolated
mechanical retention and an I/O-to-panel standoff load path. Remove the seven
90° signal lands and the I/O-board harness header from the direct version.
The I/O PCB and J1 carry no USB nets. Route both CC paths independently,
keep D+/D− together, and carry VBUS, ground and the shield through the
dedicated harness to the existing Seed3 receptacle.

The nominal **4.99 × 15.80 mm** routed I/O clearance pocket sits immediately
below the original tab slots. Its right boundary leaves 1.35 mm of I/O
laminate to the board edge. The header's 10.4 mm-wide housing spans depths
12.35–22.75 mm. It uses the pocket for the overlap with the I/O depth plane.
The cable exits toward the module top at y=22.00 mm and z=17.55 mm,
0.46 mm inboard of the USB center. Allow a 4.30 mm non-round wire breakout
between the housing and the 3.2 mm cable jacket. Keep the pair symmetric and
retain the shield up to the practical breakout. The inherited three R6
bends still use the existing processor relief.

| Nominal CAD quantity                                           | 6 HP Mono     | 8 HP Stereo      |
| ---                                                            |          ---: |             ---: |
| Maximum USB depth, seated and throughout 10 mm Seed withdrawal |      39.78 mm |         39.78 mm |
| Free flexible span between connector transitions               |      42.59 mm |         47.67 mm |
| Closest cable or Seed boot to processor PCB                    |       0.38 mm |          0.57 mm |
| Closest cable or Seed boot to J1                               |       2.19 mm |          7.27 mm |
| Direct carrier assembly clearance to display                   |       3.26 mm |         13.42 mm |
| Direct carrier assembly clearance to J1                        |       4.86 mm |          8.75 mm |
| Carrier plug withdrawal envelope to I/O pocket                 |       0.24 mm |          0.24 mm |
| Carrier plug withdrawal envelope to SEL rear pin budget        |       1.65 mm |          0.20 mm |

The service cutouts below allow the carrier plug to disconnect, reconnect
and slide out of the side with both boards in place. The model checks
five poses of the Seed plug through 10 mm of withdrawal. Check the
fitted crimps, strain relief, retention and tolerance stack on the
#20/#35 coupon. Check supply drop, orientation, serial, DFU and preset
upload in #21.

Generate the assemblies, carrier details, withdrawals and measurement JSON
from the repository root. Use the installed KiCad USB4085 STEP and the
Seed3 Rev5 model.

```sh
.venv/bin/python hardware/eurorack/usb_gct_direct_harness_study.py /tmp/t3k-gct-direct \
  --seed-step hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step \
  --gct-step /path/to/USB_C_Receptacle_GCT_USB4085.step
```

#### Side access with the boards assembled

![Side-access pickup and rigid carrier plug removal](figures/usb-gct-side-service.svg)

The front USB-C openings keep their centers and dimensions. The installed
USB route stays 39.78 mm deep on both variants. Cut a rear-edge scallop in the carrier from panel y=17.75
to 27.25 mm, starting at depth z=12.00 mm. Leave **3.25 mm** of carrier
PCB toward the front beside the scallop. The DF13's mounting area
and both mechanical tabs keep their support.

Open the existing I/O pocket to the right edge over **5.00 mm of panel
height**, y=21.85–26.85 mm. This narrow opening lets the released 10.40 mm
plug housing pass outboard through the I/O plane. The 10.0 mm gap alone
would block sideways removal. Leave an open side approach in the case
near the pickup and keep the slot clear of standoffs and other hardware.
Check board stiffness and local copper routing before the first release.

The stock DF13 exposes about 1 mm of its plug housing when mated. Fit a
nonconductive push/pull saddle to the cable-entry lip of the plug housing
and validate its mechanical capture and strain relief on a sample. The
trial saddle adds a **1.10 mm** side-facing pickup for a **0.80 mm**
insulated tool pin. The model places the tool into that pickup and checks
straight movement over the full **4.0 mm** connector release stroke.
Use axial force through the captured saddle. Hirose calls for parallel
insertion and withdrawal. [DF13 handling guide](https://www.hirose.com/product/series/catalogdownload?category=DF13)

With the module out of the rack and unpowered, disconnect the Seed end
to free the cable. Engage the DF13 pickup from the module's right side,
move the plug 4 mm toward the panel top, then grip the saddle and slide
the released plug out of the side notch. Reverse these motions to refit
it. The STEP files check the rigid socket, saddle, tool and short wire
breakout. Handle the freed cable by hand during sideways removal.
The DF13 envelope and tool fit are modeled. The final saddle details,
operating force and ability to grip during release/reseat need a bench check.

| Minimum nominal service clearance                                   | 6 HP Mono     | 8 HP Stereo      |
| ---                                                                 |          ---: |             ---: |
| Tool during the axial stroke to carrier                             |       0.44 mm |          0.44 mm |
| Released plug during lateral travel to I/O PCB                      |       0.24 mm |          0.24 mm |
| Released plug during lateral travel to processor PCB                |       0.45 mm |          0.45 mm |
| Released plug, saddle and breakout during lateral travel to carrier |       0.25 mm |          0.25 mm |

The direct-harness study command above also exports a side-service STEP
for each variant, with the tool approach, released plug and side-travel volumes.

#### Mechanical-only support and a rear USB-C receptacle

This earlier two-receptacle package was screened with a straight rear plug.
The [factory extender reference](usb-c-adapter.md#kit-assembly) carries the two
CC contacts independently through the cable assembly.

For a second inline GCT receptacle, the compact arrangement at a rear mouth
depth of 18.84 mm puts the rear housing through the I/O PCB and the plug boot
through the processor PCB on both variants. Moving the rear housing behind
the I/O PCB, with its mouth at **22.87 mm depth**, clears both boards and J1
with a longer blade through a local I/O slot. Using the
[SparkFun ACCA-2517 plug envelope](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)
as the straight-plug example gives **46.97 mm to the cable exit**, before
routing, bend radius or service room. A right-angle or sideways rear port
would need a separate plug-and-cable model.

A passive female-to-female carrier with an ordinary rear C-to-C cable adds
an independently reversible attachment. A standard cable carries one CC
wire. Simple CC1-to-CC1 and CC2-to-CC2 wiring works only when the two carrier
plugs select the same path. With the internal plug fixed, one external
orientation can lose host attach and VBUS. Shorting the CC pins can interfere
with VCONN. A powered USB 2.0 hub with independent upstream and downstream
Type-C attach and VBUS control can support a standard rear cable. A dedicated
Seed harness can present both CC paths without an intervening C-to-C cable.
See [USB Type-C Release 2.5, §§2.2–2.3.1](https://usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-25)
and the [USB-IF keyed desktop front-panel cable, §3.2.1](https://www.usb.org/sites/default/files/USB3p1_Front_Panel_CabCon_Implment_Doc_Rev1p1.pdf#page=20).

### 3.5 mm USB service-connector comparison

The [AiM MXL data cable](https://www.aim-sportline.com/download/doc/eng/mxl/MXL_124_eng.pdf#page=45)
is a commercial example of USB D+, D− and GND carried on a 3.5 mm TRS jack.
Its shielded cable leaves host VBUS disconnected. The
[Apple iPod shuffle](https://support.apple.com/en-us/103823) used its headset
jack for USB data and charging. The [Delock 83182](https://www.delock.com/produkt/83182/pdf.html?sprache=en)
is a four-contact sync/charge cable for that device. These are application-specific
connections. The related Eurorack examples found use either a
[standard USB extender](https://intellijel.com/shop/eurorack/usb-extender/)
or [audio-encoded firmware transfer](https://pichenettes.github.io/mutable-instruments-documentation/modules/plaits/manual/#firmware-update-procedure).

T3K uses the Seed's internal full-speed USB interface with VBUS sensing enabled.
A three-contact TRS link drops VBUS, including on a rack-powered module. A
dedicated four-contact harness could carry D+/D−, VBUS and ground if the
adapters handle USB-C configuration-channel signaling at the ends. See the
[pinned libDaisy configuration](https://github.com/electro-smith/libDaisy/blob/08087203debc646d3710ec8caa35bac6cf20ab5e/src/usbd/usbd_conf.c#L415-L425).

A short jack transition may work at 12 Mbit/s. Use a shielded 90 Ω USB
twisted pair and keep both conductors close and symmetric up to the contacts.
The jack introduces a local impedance discontinuity and can connect unintended
contacts during insertion and mispatching. A bench study would need hot-plug,
wrong-plug and power-state checks as well as repeated enumeration, serial-to-DFU
handoff and preset upload across hosts. Keep native front USB-C as the lead
option for #21. See the [USB hardware layout guide](https://www.silabs.com/documents/public/application-notes/an0046-efm32-usb-hardware-design-guidelines.pdf).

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

| Trial               | `SEL` with 7 mm bushing                                                                                                                                                                                                                                                                                             | Parameter pots and jacks                                                                                                                                                                                                                                                              |
| ---                 | ---                                                                                                                                                                                                                                                                                                                 | ---                                                                                                                                                                                                                                                                                   |
| **10 mm I/O plane** | A 2.5 mm rear spacer leaves a 1.0 mm body gap, 1.4 mm of nominal signal lead beyond the PCB and 0.4 mm of bushing beyond the assumed nut. The 1.5 mm anodized target leaves 0.5 mm. A 2.0 mm faceplate would leave zero nominal bushing beyond the nut. Compare thinner rear spacers if the lead tolerances permit. | Standard Alpha pots sit at roughly their nominal plane. Seat the Qingpu jack shoulder against the faceplate so its body floats 1.0 mm. This leaves 0.9 mm nominal lead past the I/O PCB. Raising the PCB plane to 10.5 mm to accommodate tall pots reduces jack projection to 0.4 mm. |
| **9 mm I/O plane**  | A 2.0 mm rear spacer leaves a 0.5 mm body gap, 1.9 mm of nominal signal lead beyond the PCB and 0.9 mm of bushing beyond the assumed nut.                                                                                                                                                                           | Qingpu jacks seat at their nominal height. The shorter CTS pot can float 0.5 mm with 1.0 mm nominal tail beyond the PCB. Check the M9 cutout, nut and washer and decide where a center detent is desirable.                                                                           |

Start with the 10 mm trial and the standard Alpha/Qingpu parts. The table above
uses the original 2.5 mm spacer estimate. For the coupon, try the stock aluminum
`AS50-16-6` ring, 8.1 mm ID × 12.7 mm OD × 2.38 ± 0.125 mm thick. It gives
1.28 mm nominal lead projection and 0.52 mm nominal bushing margin with
1.6 mm FR-4. The exact encoder's locating feature, clearance to nearby parts,
and anti-rotation under normal knob use are #107 bench checks. The custom spacer
template on the rev-A drill sheet is historical. [Coupon procedure](../../hardware/eurorack/fit-coupon/README.md) ·
[Stock spacer dimensions](https://www.aluminumspacers.com/as50-16-6)

Compare the 9 mm trial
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
Check rotation of the encoder and spacer and verify bushing engagement with the
actual hardware. For a first knob check, a nominal 9.9 mm insertion on the long D-shaft and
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

In #20 and #35, record the chosen dimensions and reviewed tolerances. In #107,
record each actual assembly's measured standoff, materials and thicknesses, exact
hardware and manufacturer drawing revision. For each row, log the assembled thread
engagement or other retention, front-side clearance through its full travel, and rear-side
clearance to the PCB, connectors and rail. Review a populated, torqued mock-up in the rack
with knobs, lens, USB and representative patch cables. Verify that the panel and its
supports take the forces from operating controls and removing plugs. Carry relevant
measurements and remaining overlaps into any follow-up footprint or placement changes.
