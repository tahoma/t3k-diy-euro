# Front faceplate to I/O PCB stack-up

This is the working design depth check for [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
Measure the fabricated stack and mounted PROG route in
[#107](https://github.com/tahoma/t3k-diy-euro/issues/107).
Review the [8 HP euT3K and 10 HP euT3Ks working panels](front-panel-sketch.md#working-bottom-prog-layout)
with the [shared bottom-PROG stack](usb-c-adapter.md#shared-mechanical-placement-and-seating).
The faceplate carries the artwork and supports panel hardware. Controls solder directly to the
I/O PCB. **The display and PROG extender block release.** The placeholder
display has no confirmed retail order code. The routed Seed3 seat exceeds
the depth target, and the cable still needs an exact stock part and a
fit check on both stacks. See the [retail audit](retail-sourcing-audit.md).

## Working bottom-PROG stack

Use a nominal 10 mm faceplate-back to I/O-front gap and a nominal 10 mm gap between
facing circuit boards. With 1.60 mm boards throughout the FR-4 screen, the I/O front,
I/O rear, Processing front and Processing rear are respectively 11.60, 13.20, 23.20 and
24.80 mm from the user-facing panel surface. The 1.50 mm aluminum panel uses the same
back-to-board datums. Check hardware clamping and depth with the fitted parts and rack.

Physical J1/J2/J3 carry 22/14/14 contacts, and the threaded M2 standoff sits at panel-relative
X+6.35/Y40.90 mm. Fit and retain both boards first. Plug into the loose Seed3,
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
The [native board placements](product-placement.md#mating-and-panel-registration)
use the vertical toggle and direct LED on both panels.

![Nominal sections through the bypass toggle and direct-mount LED in both stacks](figures/compact-bypass-stack.png)

[Editable section drawing](figures/compact-bypass-stack.svg)

The **E-Switch `200MSP1T1B1M2RE`** is a maintained SPDT with straight
through-hole pins. Orient the three pins along panel Y. On the drawing
the 8.13 × 5.08 mm body extends 8.64 ± 0.25 mm behind the shoulder.
The pins add 3.30 ± 0.25 mm. Mounting the shoulder directly against the
faceplate leaves 0.34 mm nominal pin projection and allows the shortest
pins to stop inside the board. A **5 mm ID × 8 mm OD × 0.80 mm steel shim**
between the shoulder and faceplate moves the shoulder closer to the PCB. The matching #10-48 hex nut clamps the assembly from
the front. For the keyed bushing, the drawing gives a Ø4.95 mm hole with
4.55 mm from the flat to the opposite edge. The flat faces down with the
chosen up-for-FX installation. Check that the panel supplier
can hold that profile and that a stock nut driver fits around the gate jack.
[E-Switch drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/200MSP1T1B1M2RE.pdf) ·
[Matching nut](https://www.digikey.com/en/products/detail/e-switch/HDW211048UNSHEXNUT/7203863) ·
[Shim candidate](https://supergdrift.com/collections/chassis-parts-everything-needed/products/5x8x0-8mm-steel-spacer-silver-8-pack-yokomo-zc-s580)

| Toggle fit with rear shim        | Nominal | Calculated minimum |
| -------------------------------- | ------- | ------------------ |
| Body to front of I/O PCB         | 0.56 mm | 0.16 mm            |
| Pin out of solder side of I/O    | 1.14 mm | 0.33 mm            |
| Thread outside FR-4 before nut   | 3.19 mm | 2.73 mm            |

The screen assumes a rear washer or shim measuring 0.75–0.85 mm,
a 10.00 ± 0.10 mm gap and 1.60 ± 0.16 mm PCBs and FR-4 faceplate.
The 1.32 mm nut fits in the available thread, with room for a thin stock lockwasher if
needed. The 1.5 mm aluminum faceplate gains 0.10 mm of thread at the same
tolerance. Check the supplied washers first. The illustrated shim remains
a dimensional candidate pending [small-quantity verification](retail-sourcing-inventory.csv).
Clamp the switch to the faceplate before soldering. Verify
that all three pins project far enough to form a fillet and that the
body is free of the I/O PCB. The panel hardware takes toggle forces.

For the indicator, use a **SunLED `XLVG13D`** green through-hole LED.
Its Ø2 mm nominal lens has a 4.50 mm cylindrical nose, which reaches
through either faceplate while keeping the wider molded body behind it.
Use a **plain Ø2.70 mm through-hole** for the lens. The hole and LED center
sit 0.60 mm toward the toggle so the flange clears the gate jack.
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
are at least 27 mm long.
[LED listing](https://www.digikey.com/en/products/detail/sunled/XLVG13D/13559298)

| Minimum modeled lateral clearance                | Mono    | Stereo, worst side |
| ------------------------------------------------ | ------- | ------------------ |
| Max-size LED flange to gate jack body            | 0.94 mm | 0.73 mm            |
| Vertical toggle body to max-size LED flange      | 1.82 mm | 1.36 mm            |

These modeled gaps include package-size allowances and use nominal XY
registration. Check the drill size and actual lens alignment, patched
access, brightness and viewing angle on a fitted coupon.

Throw up for processing and down for bypass. The switch closes the
end terminal opposite the lever throw to common pin 2. Check both
positions with a continuity meter and confirm that a patched gate
overrides the manual switch.

## Reference planes and checks

For the control fit calculation, S measures from the **back of the finished
faceplate** to the I/O PCB front. Add the finished plate thickness T at each
hole to get the distance from the front face used in the PROG model.
Target 1.6 mm finished FR-4 or 1.5 mm black anodized aluminum. Include
any bezel, lens, washers or artwork overlay in the local depth.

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
  and the physical J1/J2/J3 mates. The [10 mm PCB-to-PCB gap](usb-c-adapter.md#shared-mechanical-placement-and-seating)
  is measured from the two facing PCB surfaces. Set the faceplate-to-I/O distance separately.

Set the mechanical support height with the actual parts before tightening. Load-bearing
standoffs and panel hardware should establish the assembly spacing. The joints should have
sufficient pin projection and clearance in the relaxed stack. Use an assembled sample to
verify that plates and spacers seat without force and that tightening the hardware leaves
the PCB flat, with the controls still seated.

## Control fit at the 10 mm gap

Both widths have the same through-hole encoder and six pots. Mono has
10 jacks and one toggle/LED pair. Stereo has 13 jacks and two pairs.
Each board carries one display. The faceplate carries PROG.

For a nut-mounted part, let R be the thickness of any rear spacer, L the
lead length from the body, P the I/O PCB thickness and B the threaded
bushing projection. The body-to-PCB gap is **G = S − h − R**. The lead
projects **L − G − P** behind the board. The thread available at the
front face is **B − R − T** before the washer, nut and thread runout.

| Part                                    | Nominal fit with 1.6 mm FR-4 plate and PCB                      | Bench check                                                         |
| --------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------- |
| Same Sky `ACZ11BR2E-20FD1-20CZ-0546`    | 6.5 mm body, 7 mm bushing, 20 mm D-shaft and 4 mm signal tails. | Check retaining tabs, knob grip, push stroke and nut clearance.     |
| Alpha `RD901F-40-15F-B10K`              | 10 mm family seat, 5 mm M7 × 0.75 bushing and 15 mm shaft.      | Check washer clearance, shoulder height, tabs and knob travel.      |
| Qingpu `WQP-WQP518MA` with `W-QP-NUT-H` | 9 mm body, 5.5 mm bushing with 4.5 mm of thread, 3.5 mm tails.  | Check the nut, full plug seating, switch action and rear clearance. |

[Encoder drawing](https://www.sameskydevices.com/product/resource/acz11.pdf#page=4) ·
[Alpha family drawing](https://www.taydaelectronics.com/datasheets/files/A-4728-1.pdf#page=5) ·
[Qingpu drawing](https://www.taydaelectronics.com/datasheets/files/w-qp-518ma_drawings.pdf) ·
[Retail parts and quantities](retail-sourcing-inventory.csv)

For `SEL`, a trial [AS50-16-6 aluminum ring](https://www.aluminumspacers.com/as50-16-6)
has an 8.1 mm ID, 12.7 mm OD and 2.38 ± 0.125 mm thickness. Its nominal
dimensions give a 1.12 mm body gap and 1.28 mm lead projection. Assuming
a 0.50 mm front washer and a 2.00 mm nut leaves 0.52 mm of thread on
1.60 mm FR-4 or 0.62 mm on 1.50 mm aluminum. Check availability, clearance
to the locating feature, resistance to rotation and full push travel
with the final knob before selecting hardware.

At the nominal gap the pot sits on the PCB. Seating the jack shoulder
against the faceplate lets the body float 1.00 mm above the PCB with
0.90 mm nominal tail projection. A 10.50 mm gap for a taller pot would
reduce jack projection to 0.40 mm. Dry-fit all controls, inspect the
shortest lead and retaining tabs, and check both boards for preload
before soldering. Check rear solder tails near each mated connector.

## Preset display on the I/O PCB

The two-digit PRESET window measures **16 × 8.50 mm**. Its center is
**(11.35, 13.05) mm** on Mono and **(11.70, 13.05) mm** on Stereo, from
the upper-left panel corner. The routed DS1230 footprint uses the Houkem
2521 family envelope. **Do not buy or release this footprint.** No exact
red common-anode version has a verified small-quantity source.

The shared PCA9531D drives the two digits over I²C with decimal points
unused. Check the [display candidates](bom-alternates.md#preset-displays)
against the 10 mm gap and rear J1 before selecting a part in
[#19](https://github.com/tahoma/t3k-diy-euro/issues/19). For each candidate,
record the full-digit sightline, face recess, usable lead length, solder
projection and clearance to J1. Confirm visibility and fit in #107.
The ±25° sightline below is an illustrative comparison target.

### Stocked Lite-On LTD-2601WC fit check

![Lite-On body, J1 and full-digit viewing angles](figures/lite-on-display-fit.png)

[Editable section and viewing-angle diagram](figures/lite-on-display-fit.svg)

**The `LTD-2601WC` interferes with J1 in both stacks.** The native routed
Mono and Stereo layouts at `d5839c6` put DS1230 at Y35.05 mm and rear J1
at Y41.00 mm. The 15.02 × 10.00 × 6.10 mm display seats on the front of
the I/O board. Its body reaches Y40.05 mm, past the forward-projecting J1
pin row at Y39.73 mm on both boards. The display's lower pin row exits the
back of the board at Y38.86 mm, inside the J1 housing projection starting
at Y38.51 mm. A 1.55 mm land and 0.45 mm placement allowance call for about
1.6 mm more relative Y clearance. Moving J1 that far would require a
placement and routing change at the shared interface. Moving the display
up by the same amount would bring the larger housing into the modeled
upper-rail band. [Lite-On mechanical and pin drawing](https://www.mouser.com/datasheet/2/239/liteon_LTD-2601WC-1175086.pdf) ·
[Samtec SLM drawing](https://suddendocs.samtec.com/prints/slm-1xx-01-x-x-mkt.pdf)

The 16 × 8.50 mm window shows the centered digit strokes head-on.
The body is 10 mm tall and must sit behind the faceplate. A direct seat
leaves the emitting face 5.50 mm from the front surface. A hypothetical
3.35 mm socket lift would reduce that to 2.15 mm, but the socket
itself crosses the front J1 pin row and the same lower row still reaches
the rear J1 housing. The socket lead fit would also need qualification.
With the existing ±0.25 mm edge and depth allowances, the full 7 mm glyph
has about ±5.0° of vertical view when seated directly and ±11.8° at that
socket height. Even flush with the faceplate rear it reaches
only ±15.1° against the prior illustrative ±25° target. These are geometric
sightlines through an open aperture. [Lite-On dimensions](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/42/LTD-2601WC_11-14-00.pdf#page=3)

The standalone Dev v1 quote board at `3aaff1c` has room for a local
placement and routing change. At the current DS1230 center the widened
courtyard overlaps JP32/JP33 by 0.61 mm. A trial center of X197.15/Y122.05 mm
with R1230 moved 2.20 mm left and R65 moved 0.60 mm down leaves 0.245 mm
nominal courtyard clearance to the unshunted header sites. The widened
lead rows cross display and neighboring routes. A Dev v1-only installation
would need a local reroute, shunt access check and fresh DRC and quote
outputs. The routed footprint remains unchanged. The `LTD-2601WC`
maps the nine connected pins to the same segment and anode functions.
Pin 5 is the unused decimal point. The PCA9531 interface can be retained.
[Pin assignments](https://www.mouser.com/datasheet/2/239/liteon_LTD-2601WC-1175086.pdf#page=3)

### Stocked display placement trial

This trial holds the display center fixed and moves the shared J1 center
2.00 mm down to Y43.00 mm in native product board coordinates. It has
not been applied to the routed boards. The Lite-On's lower
land then has 0.875 mm nominal separation from the rear J1 housing, or
0.425 mm after the 0.45 mm placement allowance used above. The nearest
J1 and pot pin centers are 3.48 mm apart. A courtyard and pad screen of
the routed boards at `d5839c6` found no overlapping fixed through-hole
pads. The J1 courtyard encroaches on Processing R205/R201/R202, Mono
R1240, and Stereo R1103/R1102/D1102. Reposition those parts and move
Dev v2's matching J1 using its mating transform. Review the three mates
and retainer as a set before adopting the change.

The trial uses a 16 × 10.8 mm window and the Preci-Dip
`110-87-310-41-001101` socket. Its drawing shows 7.62 mm row spacing and a
4.2 mm seat envelope. At that lift the display face is recessed about
1.3 mm. The nominal window edge is 1.15 mm below the modeled upper rail
band and the body can enter the window. Verify actual socket engagement
with the Lite-On's 0.50 × 0.30 mm leads, solder tail clearances, window
tolerances and full-digit visibility on both faces. DigiKey listed the
display at $2.34 and the socket at $0.92 in singles before delivery.
This drawing screen supports a local layout trial. Final selection
requires native stack checks and rerouting in both products, then the
same display and PCA9531 circuit on both Dev boards.
[Display](https://www.digikey.com/en/products/detail/liteon/LTD-2601WC/3199017) ·
[Socket drawing](https://precidip.com/product/110-87-310-41-001101/) ·
[Socket at DigiKey](https://www.digikey.com/en/products/detail/preci-dip/110-87-310-41-001101/3757256)

### Retail display options after the Lite-On check

The native Mono and Stereo checks use the current rear J1, the 16 × 8.5 mm
opening and the same sightline allowances as the Lite-On check. The PCA9531
can still drive the two common-anode LED candidates with a pin remap. Both
need mechanical changes.

- **ARKLED `SN430281N`.** The 15 × 10 × 6.1 mm display has 6.20 ± 0.50 mm
  leads. At the existing center the lower row is 0.24 mm inside the J1
  projection. Allow about 1.47 mm more separation for the pad and placement
  margin. The leads permit some lift, but a favorable raised position still
  gives only about ±13° of full-digit view through the existing window. LCSC
  showed 3,283 pieces and a $0.39 unit price. [LCSC](https://www.lcsc.com/product-detail/C182258.html) ·
  [Drawing](https://xonstorage.z8.web.core.windows.net/pdf/arktech_sn430281n_apr22_xonlink.pdf#page=5)
- **Kingbright `ACDA02-41SURKWA-F01`.** The 14.1 × 10 × 3 mm SMT package
  fits within the horizontal opening envelope, but the pad row conflicts with
  J1 pins on both I/O boards. At the direct seat the display face is recessed
  about 8.6 mm. The existing window gives about ±9.4° of full-digit view.
  At that seat a window about 13.8 mm high would be needed for ±25°. DigiKey
  showed 5,072 pieces at $5.04 each. [DigiKey](https://www.digikey.com/en/products/detail/kingbright/ACDA02-41SURKWA-F01/3084667) ·
  [Drawing](https://www.kingbrightusa.com/images/catalog/spec/ACDA02-41SURKWA-F01.pdf)

The **Midas `MDOB064032AV-WI`** 64 × 32 OLED fits the drawing screen on both
stacks with the window and J1 fixed. The trial orients the leads up and shifts
the body 1.75 mm down behind the unchanged window. This leaves 1.00 mm nominal to the
upper rail, 0.25 mm after the allowances, and 2.65 mm to the lower pot body.
A stock `SLW-104-01-F-S` socket on the I/O board gives a nominal 3.17 mm
face recess. Use 3.0 mm high digits in the upper part of the pixel matrix.
The screened vertical view is ±26° at the maximum modeled 4.17 mm recess.
Confirm the drawing's undimensioned post cross-section, trim to 2.55 ±
0.20 mm of exposed post, and check retention and access with real parts.
The SSD1306 uses the existing I²C bus and requires a shared firmware display
backend across the four I/O boards. RS UK and Enrgtech showed small stock
lots. U.S. single-unit delivery and replenishment remain open, and Newark
U.S. showed a 48-piece minimum. [Module drawing](https://www.farnell.com/datasheets/2822941.pdf#page=3) ·
[Socket at DigiKey](https://www.digikey.com/en/products/detail/samtec-inc/SLW-104-01-F-S/6678684) ·
[RS UK](https://uk.rs-online.com/web/p/oled-displays/2256195) ·
[Enrgtech](https://www.enrgtech.co.uk/product/oled-displays/ET21640048/MDOB064032AV-WI) ·
[Newark U.S.](https://www.newark.com/midas-displays/mdob064032av-wi/oled-graphic-display-cob-64-x/dp/21AH3299)

## Evidence for the mechanical review

In #20 and #35, record the chosen dimensions and reviewed tolerances. In #107,
record each actual assembly's measured standoff, materials and thicknesses, exact
hardware and manufacturer drawing revision. For each row, log the assembled thread
engagement or other retention, front-side clearance through its full travel, and rear-side
clearance to the PCB, connectors and rail. Review a populated, torqued mock-up in the rack
with knobs, lens, USB and representative patch cables. Verify that the panel and its
supports take the forces from operating controls and removing plugs. Carry relevant
measurements and remaining overlaps into any follow-up footprint or placement changes.
