# PROG USB-C extender

## Kit assembly

The working panel uses a horizontal screw-mounted USB-C receptacle at
the lower edge. Route its ribbon above Processing and between the
factory-header Seed3 sockets. Use a complete factory-terminated cable
sold in single quantities, with stock screws and a faceplate-mounted
flange that carries front plug loads. The inter-board connectors carry
no USB signals. The module's own USB port handles normal T3K preset
updates, serial and DFU.

This is the mechanical review baseline. Choose and measure the exact
retail cable before fixing the cutouts. The front sketch models a
**9.55 × 4.00 mm** opening at **Y118.00 mm** with **16.00 mm**
horizontal screw pitch. Treat the opening and screw diameter as
provisional until the female flange and adjacent rack hardware fit.
[Current panel drawings](front-panel-sketch.md#working-bottom-prog-layout)

## Under-Seed ribbon return

The working mechanical layout centers bottom PROG and turns the Seed3 USB
port toward the top of the module. The ribbon passes through the local
lower edge relief and runs between the Seed3 sockets. Beyond the USB end
of the Seed3, a flatwise U-turn brings the ribbon back to the plug. The
seated stack contains the internal run. The bend should sit relaxed
alongside the seated plug.

At Y118.00 for bottom PROG, a **100 mm exposed ribbon** puts the upward
USB mouth at **Y62.02 mm** on the nominal **7.06 mm Harwin seat** in this
section. It assumes first flex at **Z21.60 mm**, a **22.00 mm** male
transition and **3.00 mm** of straight ribbon before that transition.
Both turns use **R3.50 mm** at the ribbon centerline. The straight
under-Seed run sits at **Z28.12 mm**, leaving about **0.95 mm** nominal
clearance to the nearest underside feature in the vendor model. The
Harwin housings leave **12.58 mm** across the nominal ribbon lane.
[Daisy Seed3 CAD](https://docs.daisy.audio/hardware/Seed3/#cad-files)

For this geometry, shifting the Seed3 1 mm down the panel uses roughly
1 mm less exposed ribbon. The 5 cm variant is too short even if its label
means 50 mm of free ribbon. A 10 cm end-to-end cable would provide about
**51 mm** free with these ends, also too short. The 10 cm version is a
candidate if the supplier confirms around **100 mm of exposed ribbon**,
early first flex and a suitable bend limit. The 30 mm first-flex case
leaves the ribbon behind the entrance to the under-Seed gap. The
female bend begins at Z24.62 mm, or **23.02 mm behind the back of the
1.60 mm faceplate**. Subtract the cable's required straight lead
before the bend when screening first flex. The nominal model puts that
first flex 20.00 mm behind the faceplate. The manufacturer has been
asked to confirm the molds, cable length datums and bend limit.

The entrance turn reaches the Processing edge and needs roughly
**8.00 × 4.36 mm** of local relief in the Y118.00 trial. The I/O boot
uses a **13.50 × 8.50 mm** local edge relief in the same model. The
rest of the path stays above Processing. The rectangular Processing allowance is **34.88 mm²**, about
**481.5 mm² reclaimed** relative to the 516.4 mm² native cutout. The
straight run leaves a component-height keepout above the laminate.
Repeat the crossing check with the actual boots, dimensional tolerances,
and the fabricator's achievable relief corner radii.
The seated section reaches **38.62 mm** from the face with the assumed
7.00 mm Seed plug envelope, leaving **1.18 mm** to the 39.8 mm target.
Confirm the plug and rack power cable together on the actual stack.

**Factory-header socket.** Use two Harwin `M20-7852042` through-hole
dual-entry sockets as the fit candidate. Use the inboard row of each
2 × 20 socket and point its unused row outward. The housing is
**5.00 ±0.15 mm** high. The factory header shoulder in Daisy's STEP
adds **2.055 mm**. The socket accepts **0.64 mm square** posts and the
manufacturer footprint gives each pin a **Ø1.20 mm** pass-through hole
separate from the **Ø1.02 mm** solder-tail hole. Model the factory pin tip
**0.50–1.35 mm** into Processing using both nominal Daisy dimensions.
Keep those bores open and check the actual tip and solder protrusion on the
fitted board. Daisy's Rev5 STEP shows **7.56 mm** from the Seed PCB to
the tip, while the dimensioned drawing gives **8.40 mm**. Measure the
received Seed3 and check the force to seat both rows squarely.
[Harwin product](https://www.harwin.com/products/M20-7852042) ·
[Socket drawing](https://www.mouser.com/datasheet/2/181/M20-785-1133483.pdf) ·
[DigiKey](https://www.digikey.com/en/products/detail/harwin-inc/M20-7852042/3919667) ·
[Daisy drawing, p. 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=8)

## Shared mechanical placement and seating

![Mono and Stereo connector and support positions with the shared Seed3 seating section](figures/under-seed-stack.png)

[Current stack isometrics and front art](board-mockups.md#working-product-stack)

Both panels use the same Processing board, three through-hole mating bodies
and one M2 retainer. X is relative to the panel center, increasing to the
right as viewed from the front. Y is down from the top edge. The display
centers shift **1.20 mm up to Y13.05** for the upper mate. The 16 × 8.5 mm
window still clears the modeled upper rail band by **2.30 mm**. The
centered Seed3 landing and outward lower mates clear the stock-header
socket rows.
[Samtec SLM](https://www.samtec.com/products/slm) ·
[Samtec DWM](https://www.samtec.com/products/dwm)

| Body               | Panel-relative center (mm) | Processing KiCad (mm) | Orientation | Nominal clearance from envelope screen                      |
| ------------------ | -------------------------- | --------------------- | ----------- | ----------------------------------------------------------- |
| J1 upper, 22       | X−11.60/Y19.00             | 102.40/41.00          | Horizontal  | 3.89 mm to nearest pot, 0.93 mm to display tail             |
| J2 lower left, 14  | X−16.475/Y115.85           | 97.525/137.85         | Vertical    | 0.535 mm to Harwin solder envelope and Processing side edge |
| J3 lower right, 14 | X+16.475/Y115.85           | 130.475/137.85        | Vertical    | 0.535 mm to Harwin solder envelope and Processing side edge |
| M2 standoff        | X+6.35/Y40.90              | 120.35/62.90          | Through Z   | 0.63 mm at the nylon body and 1.10 mm beside the ribbon     |

The lower clearance assumes **1.50 mm pad width across each outer
Harwin tail row** and a hand-soldered joint contained within that width.
Use the extra pad length along each row. Stereo's right bypass jack
clears the nearest J3 tail by **0.83 mm** and its nominal projected land
edge by about **0.52 mm**. The bypass gate housings clear the modeled PROG
boot by **3.00 mm** on both stacks. Check the selected solder profile,
actual boot and simultaneous engagement on the mated coupon.

| Physical mate      | Physical pads  | Contacts from the logical pinout      |
| ------------------ | -------------- | ------------------------------------- |
| J1 upper, 22       | 1–20, 21, 22   | J2.1–20, J1.5 (CTRL_5V), J1.8 (DGND)  |
| J2 lower left, 14  | 1–4, 5–6, 7–14 | J1.1–4, J1.6–7, J1.9–16               |
| J3 lower right, 14 | 1–14           | J1.17–30                              |

The three native product schematics and PCBs use this 50-contact permutation. The I²C pair on physical J2.5/.6 sits in the same 2 × 2 group as DGND on J2.3. On Mono, J1.3 grounds the unused right converter input at the I/O board and J1.7 is open. Processing J30 carries Seed3 physical contacts H1–H40. The 1.27 mm Samtec trials use a 2.54 mm row spacing, 0.66 mm finished holes on DWM and 0.80 mm on SLM. Check polarization or assembly marking, actual engagement and contact alignment with #110/#111.
[Native seat and circuitry](board-mockups.md#native-product-placement) · [SLM land pattern](https://suddendocs.samtec.com/prints/slm-d.pdf) · [DWM land pattern](https://suddendocs.samtec.com/prints/dwm-th.pdf)

The inboard support is at **X+6.35/Y40.90 mm**. It sits beside the
ribbon and clears both mirrored two-row pot layouts.

Use a **10 mm Essentra `302110059935` M2 female/female nylon standoff** with
two **Bossard `1726552` M2 × 5 button-head screws**. The screws give
**3.40 mm** of nominal thread engagement per end through 1.60 mm PCBs.
The rear head is at most 1.30 mm high and sits **1.10 mm** laterally
from the ribbon. The front head has **0.70 mm** nominal clearance
on both stacks and takes a straight 1.3 mm hex key. Keep **Ø5.90 mm all-layer copper clearances** around both
Ø2.20 mm unplated holes.
[Standoff drawing](https://www.mouser.com/datasheet/2/990/Essentra_462051-3517075.pdf#page=21) ·
[Button-head screw drawing](https://www.tme.com/Document/39047ca762e4aa9000ec95ec5cd2c564/BN_8699.pdf#page=1)

Fasten the standoff to the I/O board with the faceplate off. Engage all
three mates, then install the rear screw before seating Seed3 and routing
the ribbon. Confirm the standoff height against the seated connector gap.
Verify actual joint access, connector engagement and board deflection on
the mated coupon.

### Bench assembly order

1. Fasten the standoff to the I/O board, engage all three mates, then
   install the rear screw with the faceplate off.
2. Plug the cable into the loose Seed3 and leave the female flange free
   below the PCB edge. Guide the ribbon between the socket rows and
   seat Seed3 squarely. The two published factory pin projections imply
   **5.50–6.35 mm** from tip entry to seated. The drawing uses a
   **7.00 mm bench approach**, with the plug and ribbon rising together.
3. Side-feed the ribbon into the local edge reliefs. Put the PROG flange
   behind the faceplate and fit the faceplate to the controls. Fasten
   PROG from the lower edge once the faceplate is seated.
4. Connect rack power. Verify the relaxed route clears the rails, solder
   tails and power ribbon throughout the assembly. Open the stack for
   internal USB plug service.

[Mechanical coordinates](../../hardware/panel/concept/wide-placement/bottom-prog.json) ·
[Editable placement and seating drawing](figures/under-seed-stack.svg) ·
[Figure generator](figures/render-under-seed-stack.py)

## Review and qualification

| Check                      | Current result                                                                                                                   | Remaining evidence                                                                                                                                                                                                                                                        |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Front panels               | Nominal front and mounting envelopes pass on both. Mono and Stereo share the two-row pot layout.                                 | [#107](https://github.com/tahoma/t3k-diy-euro/issues/107) checks 1:1 artwork, knobs, display sightlines, fasteners, adjacent modules and patched access.                                                                                                                  |
| Stock PROG cable           | No dimensioned stock match has been confirmed. The straight ChenYang 10 cm is a candidate if it has about 100 mm exposed ribbon. | [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) resolves part, first flex, free span, bend limit, rear mold, retention and routing around the power ribbon.                                                                                                       |
| Three mates                | 22 / 14 / 14 fits nominally, with all 50 electrical contacts preserved. Lower body margins are 0.535 mm nominal.                 | [#110](https://github.com/tahoma/t3k-diy-euro/issues/110) selects exact mates, pad order, pin-1 orientation and tolerance envelope. [#111](https://github.com/tahoma/t3k-diy-euro/issues/111) checks insertion, anti-offset fit, solder tails, continuity and board flex. |
| Seed3 and standoff         | The Harwin landing and loose-flange seating fit nominally. Rear screw sits 1.10 mm beside the ribbon.                              | Measure stock header pin projection, add plated-tail and clearance-hole geometry, check lead seating and repeat assembly on the coupon and product stacks.                                                                                                                |
| Native CAD and fabrication | This review establishes mechanical datums.                                                                                       | [#35](https://github.com/tahoma/t3k-diy-euro/issues/35) transfers them into KiCad after review. Keep the unsampled envelope and pocket clear of irreversible fabrication commitments.                                                                                     |

### Retail cable screening

The ChenYang CMST-CFPCB listing shows **20–30 mm** from flange to
first flex and the photos show a **20 × 6.7 mm** flange at **16 mm**
pitch. The 20 mm case is the current model. At 30 mm the boot itself
extends past the plane where the under-Seed turn needs to begin.
The 5 cm variant is too short for this path. An end-to-end 10 cm
assembly is also too short. Orderable alternatives have longer or
larger molds, different faceplate cutouts, or a free-length datum
that needs confirmation. No earlier cable trial certifies this path.
[ChenYang 5 cm listing](https://phonesxposure.com/products/50cm-type-c-to-usb-c-90-angled-adapter-cable-power-bank-flexible-cable-pd-cable-charging-cable-usb-c-bend-flat-silicone-cable?variant=45842091999334) ·
[ChenYang 10 cm listing](https://phonesxposure.com/products/50cm-type-c-to-usb-c-90-angled-adapter-cable-power-bank-flexible-cable-pd-cable-charging-cable-usb-c-bend-flat-silicone-cable?variant=45842092425318)

## Bench qualification

1. Establish direct-to-Seed3 USB behavior as the control. With the assembly
   unpowered, meter CC1 and CC2 end to end and check isolation between them.
   Verify USB 2.0 data polarity, VBUS, ground, shield continuity, and the
   absence of added CC terminations on the exact sample.
2. Fit the candidate mount and terminated cable. Confirm that mating and
   extracting a front plug loads the mount and the panel or I/O standoffs.
   Check Seed plug seating with the flange loose and repeatable cable
   placement using the [bench assembly order](#bench-assembly-order).
3. Start USB-only with a protected host supply. Test both front plug
   orientations with ordinary and electronically marked C-to-C host cables,
   then include an A-to-C data cable. Record CC attach, VCONN behavior, VBUS,
   enumeration, and the measured effect of the production-depth route.
4. Use the [power isolation procedure](dev-v1-board-interface.md#dev-v1-bench-power-draft-14)
   for USB-only, rack-only, both-supplied and all-off states. Check backfeed
   and rail behavior before leaving the assembly connected.
5. Reproduce the direct-to-Seed3 serial, preset upload and software-triggered
   DFU results through mounted PROG. Confirm forced recovery by accessing
   Seed3 BOOT/RESET with the module removed.

[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) own pre-fabrication fit,
hardware selection and the test procedure. Measure the mounted fit and upload/DFU
workflow in [#107](https://github.com/tahoma/t3k-diy-euro/issues/107). Measure power
coexistence in [#105](https://github.com/tahoma/t3k-diy-euro/issues/105).

<details>
<summary>Catalog and fit evidence from the upper-PROG routing proof</summary>

## Direct faceplate fit study

The [upper-PROG reference panels](front-panel-sketch.md) show **4.00 × 9.55 mm**
vertical openings centered at **y = 20.25 mm** with **17 mm** vertical screw
pitch. The upper screw sits below the rail band. Use the selected cable's
drawing to set the cutout, fasteners and thread engagement. Check external
plug bodies beside an adjacent module. The [combined fit study](front-panel-z-stackup.md#combined-j1-display-and-prog-fit)
checks the socketed display, relocated through-hole J1, PROG board passage
and the two ends of the extender. The 39.8 mm depth target applies with the
Seed3 plug seated and the boards mated.

| Stock part                        | Catalog fit evidence                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| SparkFun `CAB-15455`              | The drawing gives an 8.0 × 26.4 mm flange and 18 mm M3 pitch. The socket and boot reach 32 mm behind the flange. With 1.6 mm FR-4, Ø4.4 mm cable and an 8.6 mm screening bend radius, even an immediate turn takes 44.4 mm from the face. [Drawing](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)                                                                                                                                                                               |
| DataPro `1678-0006R`              | The 152 mm lead has 4-40 inserts and an angled Seed plug, listed at $20.45 for one. The vendor's cutout image suggests about 19.9 mm pitch. The straight socket boot in its product photo appears too long for the required bend. Exact body and boot dimensions require the vendor drawing or a sample. [Product and CAD access](https://www.datapro.net/products/panel-mount-usb-c-extension-cable-right-angle.html), [cutout image](https://www.datapro.net/images/plates/cutout_usbc_v2.png) |
| Chenyang `UC-171-0.3M`            | The 300 mm assembly has a rear elbow at the socket, taking the first bend out of the depth budget. Scaling the product photos gives roughly 36 × 11 mm for the flange and 27 mm screw pitch. That exceeds the available rail and edge envelope. [Product and photos](https://www.chenyangcable.com/ProductView.asp?ID=1718&SortID=286)                                                                                                                                                           |
| Adafruit `6069`                   | The Ø12 mm cutout crosses the panel edge by 1.16 mm at the original centers, before nut clearance. [Product and drawing](https://www.adafruit.com/product/6069)                                                                                                                                                                                                                                                                                                                                  |
| Premier Cable `PCM-S-0659`        | The flat lead helps depth but the keyed threaded bulkhead needs a 15.6 × 14.6 mm opening with additional room for a nut. Its wiring shows components on the CC path. [Product](https://www.premier-cable.store/products/panel-mount-usb-3-1-type-c-fpc-cable), [drawing](https://cdn.shopify.com/s/files/1/0688/6598/2600/files/PCM-S-0659.jpg?v=1757068910)                                                                                                                                     |

A stock part still needs to pass the whole 39.8 mm stack. For a rear-exit
round cable of Ø4.4 mm at an assumed 8.6 mm bend radius, the flexible section
must start within **27.4 mm of the back of 1.6 mm FR-4**. An in-plane rear
elbow or a flat cable changes that constraint. The existing model puts the
Seed mouth at 36.58 mm behind the face, leaving 3.22 mm behind its centerline
for a straight plug mold. Bring the cable forward or keep the back of the plug
within that depth when seated. Verify the assembly order and the route of the
exact cable in the common through-hole stack before releasing either panel.

## Shallow stock cable candidates

The candidates below were screened at the relocated vertical PROG trial
centers, against the through-hole J1 and socketed display. None has dimensional
evidence for the full 39.8 mm stack, so part selection and the machining
pattern remain open. The prices are single-unit listings before tax and any
unlisted shipping.

| Candidate                                  | Published dimensions and stock                                                                                                                                                                                                                    | Remaining fit check                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| USBFever `UF006446`                        | 17 mm screw pitch and 300 mm length. In stock at $9.99. [Listing](https://www.usbfever.com/right-angle-usb-c-male-to-panel-mount-female-cable)                                                                                                    | With the U-turn toward the faceplate, photo scaling estimates 3.1–3.5 mm rear rise, or 39.7–40.1 mm from the face. The front boot estimate straddles the 27.4 mm first-flex limit. Check the heel, relief and assembly path with a sample.       [Plug photo](https://www.usbfever.com/image/cache/catalog/USB%20Cables/006446_2-500x500.jpg) |
| win-hezhu `176000574956`, 0.3 m Left Right | 25.3 × 8.0 mm flange, 17 mm M3 pitch and 17 mm female body before the boot. Listed at $8.29 plus $6.99 shipping. [Listing](https://www.ebay.com/itm/176000574956) · [Seller drawing](https://i.ebayimg.com/images/g/DAoAAOSwzgJiCax0/s-l1600.jpg) | First-flex estimate of 21–23 mm from the female face gives an estimated front turn of roughly 34 mm from the panel face. Male rear rise, boot width at Mono J1 and slack for the 300 mm cable remain unmeasured.                                                                                                                              |
| JSADZKJ `QNPK1SQ` / `B0FQNPK1SQ`           | 25.2 × 8.2 mm flange, 17 mm screw pitch and 1.5 mm ribbon. [Drawing](https://images.ibspot.com/90w3xfi40j2m5j71y1fbf4dvnx0b?format=webp&height=800&width=800)                                                                                     | About 31 mm to first flex behind the flange, based on the product image. The male outlet turns sideways in the Seed board plane. Its housing depth and a viable tight ribbon bend remain unverified.                                                                                                                                          |

At the current y = 20.25 mm center, a sample must clear the display and J1,
route its full length, and stay below the rear plane with the plug seated.
Measure the Seed plug rise against 3.22 mm maximum or 2.72 mm with a 0.50 mm
clearance allowance. Check front-plug seating through the 1.6 mm plate, then
meter CC wiring and test USB in both orientations as below.

### Moving the Seed3 toward the face

A 7.11 mm carrier-to-Seed seating height moves the USB-C mouth **1.39 mm
toward the face** on both panels. The photo-derived heel moves to
**38.29–38.69 mm** from the face, leaving at least **1.11 mm** to the 39.8 mm
plane. Straight withdrawal is along the panel length, toward the top rail.
It adds no depth to the rigid plug. About 0.78 mm forward would meet a 0.50 mm
rear allowance for the largest estimated heel alone.

A stock through-hole seating trial uses Samtec `TSW-120-05-G-S` pin strips
and `SLW-120-01-G-S` sockets. The nominal height adds the 2.54 mm header
insulator and 4.57 mm socket. The 2.67 mm mating posts are in the SLW
insertion range. Fit the short posts on an unheadered sample or verify
rework and fit before modifying a Seed3 with factory headers.
[TSW drawing](https://suddendocs.samtec.com/catalog_english/tsw_th.pdf) ·
[SLW drawing](https://suddendocs.samtec.com/catalog_english/slw.pdf) ·
[Seed3 technical drawing, p. 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=8)

![UF006446 heel and J1 clearance through axial withdrawal](figures/uf006446-seed-clearance.png)

[Editable section](figures/uf006446-seed-clearance.svg) ·
[Screening script](../../hardware/eurorack/usb_uf006446_clearance_study.py)

With the plug seated at the present Seed3 Y = 42 mm, the screen leaves
**6.82 mm** to J1. The earlier 4.5 mm down-panel Seed move was for a
10 mm service pull and can be dropped. The rigid forward leg still crosses
the Processing board plane. With the 7.11 mm Seed seat and an immediate
R8.6 turn, the seated relief spans about **Y = 26.50–53.67 mm**. It can
narrow below the plug to a cable passage. The modeled width between the
under-Seed socket rows is **11.18 mm** with 0.5 mm per side reserved.
Measure the actual mold and check the assembly path, copper routing, board
strength and header engagement before drawing the cutout.
[USBFever connector photo](https://www.usbfever.com/image/cache/catalog/USB%20Cables/006446_2-500x500.jpg) ·
[USB-IF plug dimensions](https://www.usb.org/sites/default/files/USB%20Type-C_Compliance%20Document_Rev_2_1b_June_2021.pdf)

The independent faceplate bend is still **38.4–40.4 mm** by the photo estimates.
With the 1.6 mm FR-4 plate, Ø4.4 mm jacket and assumed R8.6, first flex must
start within **26.9 mm of the back of the faceplate** to leave a 0.5 mm depth
reserve. Verify the exact bend, the full 300 mm route, the assembly order
and USB operation in both orientations. The front screw positions still use
the y = 20.25 mm trial. A lower Seed socket makes the rear depth credible
for #20/#21. The full cable route still requires a sample.

## Stock extensions with straight and side-exit plugs

A straight male plug exits along the Seed3 mating axis toward the top
rail. A low-profile 90° side-exit plug can send the jacket across the
module in the Seed3 board plane. Either geometry can avoid the rigid
forward leg that drives the deep central Processing cut for the UF006446.
The faceplate receptacle still needs its own rear passage.

- USBFever `UF006484` is the straight trial candidate. The listing gives
  a 17 mm panel-mount pitch and offers a 30 cm assembly. The plug mold,
  flange aperture and first-flex position remain to be measured.
  [Stock listing](https://www.usbfever.com/Panel-Mount-USB-C-Female-to-USB-C-male-Extender-Cable)
- USBFever `UF006382` offers a 30 cm **Left-Angled** variant in the same
  approximate 17 mm mounting family. Its dimensioned seller image shows
  a 25 × 8 mm flange and a 12.5 × 8 mm rear body. The 18.5 mm dimension
  omits the strain-relief tail. Check the physical exit direction in the
  Seed3 and the first-flex point on a sample. [Stock listing](https://www.usbfever.com/panel-mount-usb-cables/right-angle-usb-c-male-to-panel-mount-usb-c-female-cable) ·
  [Dimensioned vendor image](https://www.usbfever.com/image/cache/catalog/USB%20Cables/006382-4-500x500.jpg)
- MODDIY `CO1083` (`USB31-C-PM`) is a shorter straight-male trial at
  20 cm with 17 mm screw spacing. The listing gives no depths for the
  front boot or the Seed plug. [Stock listing](https://www.moddiy.com/products/5836/USB-3.1-Type-C-Male-to-Female-Extension-Cable-with-Panel-Mount-20cm.html)

- MODDIY `CO1086` (`USB31C-FPC-A`) is a 30 cm side-exit alternative.
  The dimensioned product images show the 17 mm M3 panel pattern and a
  20 × 16 mm side-exit male mold in plan. The depth dimension and
  first-flex position remain open. [Stock listing](https://www.moddiy.com/products/5932/USB-3.1-Type-C-10Gbps-90-Degree-Angle-Panel-Mount-Extension-Cable-30cm.html)

The previously screened [win-hezhu Left Right variant](https://www.ebay.com/itm/176000574956)
has the shorter estimated front mold among these round-cable leads.
Use the [seller drawing](https://i.ebayimg.com/images/g/DAoAAOSwzgJiCax0/s-l1600.jpg)
to identify the matching 25.3 × 8 mm flange. Its 21–23 mm first-flex
estimate still depends on the strain relief in the shipped sample.

For the trial Seed3 seat, the USB mouth is 35.19 mm behind the face. A
0.5 mm allowance to the 39.8 mm limit gives either mold **4.11 mm** of
usable projection toward the rear from the port axis. Check the first bend
and the assembly motion before restoring Processing material. Verify
both parts against the 4 × 9.55 mm faceplate opening, the two screws, the
Mono display and J1, and front USB in both orientations. These are
candidates for #20/#21, pending the actual sample dimensions.

The 152 mm My Cable Mart `FE-USB2CC-PM-6IN` is a shorter straight-lead
candidate. The supplier specifies a 4.5 mm cable. The screw spacing,
free jacket length and front boot length need measurement.
[Supplier listing](https://www.mycablemart.com/store/cart.php?m=product_detail&p=11336) ·
[Supplier datasheet](https://www.mycablemart.com/products/datasheets/USB2CC-PM_spec.pdf)

## Cable retention and service slack

The [compact upper-port cable study](figures/prog-short-cutout.svg)
uses a 72 mm free jacket and one broad service bend. It specifies a left-exit
male and a first-flex depth of 26.59 mm at the fixed front opening. The
shallow plug lets the shared processor use an illustrative 8.52 × 12.00 mm
edge pocket and recover 414.2 mm² of laminate. Verify the full molded
assembly and cable free length before changing the Processing outline.

The 200 mm MODDIY CO1083 uses the correct bolt pitch. Its front mold is
estimated by photo to reach about 30.6–34.6 mm from the face before it can
bend. The 39.8 mm envelope leaves 28.5 mm for that first-flex point with
an 8.6 mm radius, 4.4 mm jacket and 0.5 mm margin. This screen needs an
actual sample to establish mold depth and usable free span.
[Editable stock-cable section](figures/prog-stock-co1083.svg)

### Stock cable screen for the short route

Screen the two current vertical PROG openings at their 17 mm screw pitch.
The short-seat trial puts the Seed3 port axis at 35.19 mm behind the
face, giving a plug up to **4.11 mm** rear projection with 0.5 mm
clearance to the 39.8 mm plane. Treat 28.5 mm from the face as the
first-flex limit for a rear-exit Ø4.4 mm round cable and the modeled
8.6 mm bend radius. Measure from the faceplate to the end of the rigid
strain relief. A front boot that redirects the cable, or a flat cable,
needs its own bend and component clearance check.

With the plug seated, the modeled round cable route accepts about
**66.5–83.0 mm** of free span on both panels with 0.50 mm side clearance.
The earlier 10 mm pull limited this same route to about 73.0 mm of free span.
This screen covers the panel edges. Check the components, rack ribbon and
bench assembly motion separately. Use the free length between rigid strain
reliefs when comparing with a sales listing.

- **ADT-Link `UT9B-UT8T-NC+BK`, side exit.** Manufacturer STEP puts the
  14.0 mm male transition across the rear depth axis when plugged into
  the Seed. Its rear edge reaches **42.19 mm** with the short seat.
  The bundled mount has 19 mm pitch. MODDIY CAB123 photos show the same
  adapter family in shorter lengths. [ADT-Link product and STEP archive](https://www.adt.link/product/UTT3-MF-20P.html) ·
  [MODDIY CAB123](https://www.moddiy.com/products/6026/USB-3.2-Gen-2x2-20G-Type-C-Male-to-Female-Panel-Mount-Angled-Cable.html)
- **ADT-Link `UT6A-UT8T-NC`, straight.** The rigid Seed plug stays within
  **37.8 mm**, but the female end rules out a direct mount. The PCB slots
  can take the existing 17 mm screw pitch with spacers. With the nose
  flush, the rigid inward exit crosses the display/encoder and J1
  envelopes on Mono and the encoder and J1 envelopes on Stereo. Reversing
  the exit points it outside both panel widths. Retail photos of MODDIY
  CAB122 show the same UT8T female board. The retail listing leaves the
  exact wiring unspecified. [ADT-Link product and STEP archive](https://www.adt.link/product/UTT3-MF-20P.html) ·
  [MODDIY CAB122](https://www.moddiy.com/products/6025/USB-3.2-Gen-2x2-20G-Type-C-Male-to-Female-Data-Power-Panel-Mount-Cable.html)
- **ADT-Link `UT6L-UT8T-NC`, coplanar side exit.** Manufacturer CAD puts
  the Seed plug within **37.17 mm**, but the female sleeve overlaps the
  Mono display and both SEL encoder housings. Recessing the receptacle
  1 mm still leaves those conflicts. Reversing the ribbon exit places it
  outside both panel widths. [ADT-Link STEP archive](https://www.adt.link/download/UTT3-MF-20P.ZIP)
- **USBFever `UF006382-SS`, side exit.** The supplier offers a left-angle
  plug and lists about 17 mm pitch. Its length specification starts at
  0.3 m. Request the exact free length and molded-end drawing before
  treating the short plug as a short assembly. [USBFever listing](https://www.usbfever.com/short-right-angle-usb-c-male-to-panel-mount-usb-c-female-cable)

A fit at the current openings remains unverified. If a stock assembly
requires a different mount, review its envelope on both panels before
changing the front openings or the active Processing outline.

The 100 mm Conrad/Tru Components `TC-13543620` is a catalog flat-cable
alternative with a straight, low-profile male. Its drawing shows direct
A5/B5 connections and a keyed **15.8 × 15.0 mm** panel opening. The 100 ±10 mm
dimension is tip to tip and gives about **67 mm** of exposed ribbon at nominal
length by drawing scale. The mounting hardware and shell are considerably
larger than the aperture. The matching CAZN family drawing puts the hex at
about **22.5 mm** across corners and the rear flange at **20.5 mm**. Use
those dimensions for fit screening until the exact Conrad sample is measured.
The trial places the aperture clear of the nearby controls only by bringing
it inward and upward. The supplied flange then conflicts with the rail or the
selector region. Check USB 2.0 in both front orientations on any sample, as the
pin table shows A6/A7 and leaves the female B6/B7 treatment unspecified.
[Conrad one-piece listing](https://www.conrad.de/de/p/usb-c-buchse-stecker-fpc-flachkabel-3-1-geschwindigkeit-mit-gewinde-kabel-0-1-m-tc-e10t-ft3-1-pwf-mt3-1-nwa-0-1fpc-tc-3385905.html) ·
[Drawing](https://asset.conrad.com/media10/add/160267/c1/-/en/003385905DS00/fiche-technique-3385905-prise-usb-cprise-fpc-cable-plat-31-vitesse-filetage-cable-01-m-tc-e10t-ft31-pwfmt31-nwa-01fpc-tc-13543620-tru-components-contenu-1-pc-s.pdf#page=1) ·
[CAZN family mounting dimensions](https://atta.szlcsc.com/upload/public/pdf/source/20240809/B378C2BE3FD5DD8E229D3F2AD044ADB6.pdf#page=2)

### UT8T inlet layout limits

The rigid UT8T front sleeve is shared by the UT6L and UT9B builds. With a
flush socket and the ribbon exiting inward, the sleeve occupies roughly
15.6 mm along the panel height and overlaps the Mono display and SEL
encoder. It also overlaps Stereo's SEL encoder and SEL.CV jack. The
female PCB is 27.2 mm tall in that orientation. Its top clears the
illustrative rail band by 0.64 mm at the current centers, leaving about
0.14 mm of upward movement with 0.50 mm clearance. A translation and
rotation screen found no fit with the current controls and rail.

Changing the mount spacers alone also fails. Recessing the socket by
4 mm clears some front controls but puts it beyond ordinary plug reach
through the current shell-sized hole, and drives the sleeve toward the
I/O PCB and J1. A forward projection of about 6 mm still intersects
nearby bushing or jack geometry. At about 6.35 mm forward, the
12.00 × 5.21 mm socket shoulder reaches the plate and exceeds the
4.00 × 9.55 mm opening. Keeping the existing centers would require a
coordinated rework of the inlet mount and neighboring hardware.
[ADT-Link STEP archive](https://www.adt.link/download/UTT3-MF-20P.ZIP) ·
[USB-IF mating dimensions](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf)

### UT9B lower Seed3 seat

![UT9B sleeve depth compared with the Processing board and rack limit](figures/ut9b-depth-study.png)

With the 7.11 mm Seed3 seat, the UT9B sleeve reaches 42.19 mm from
the face. Clearing the 39.8 mm limit by 0.50 mm takes at least **2.89 mm**
of forward movement. A **4.22 mm** Seed3 seat places the 14.0 mm sleeve
between the Processing rear face at 24.8 mm and the rack depth limit,
with approximately 0.50 mm each side before tolerances. The Samtec
short-seat trial uses a 4.57 mm socket body before the pin header.

The Mill-Max 315…004 socket with 335…160 male strip demonstrates a
**3.94 mm** replaceable through-hole seat. In the model this leaves
**0.78 mm** to the rack depth limit and **0.22 mm** to bare Processing.
The Seed3 underside itself clears bare Processing by 1.91 mm in the
current model. Verify local board-side clearance through assembly,
including the nearby J2 solder tails. A trial also needs round pins on the Seed3
and a carrier thickness within the maker's 1.57 mm socket limit.
Treat the pair as geometry evidence until single-unit availability
is confirmed.
[Mill-Max stack dimensions](https://www.mill-max.com/sites/default/files/external/assets/2018-03/PR685%20-%20Super%20Low%20Profile%20sockets%20315%20-%20415.pdf)

Moving the whole Processing PCB forward by 2.89 mm would require
different J1/J2 engagement and put its front face at about 20.31 mm.
Both native I/O assemblies have modeled rear packages reaching
20.59 mm within the board footprint. Consider a smaller carrier move
combined with a lower Seed seat only if the rest of the UT9B assembly
justifies revisiting the board gap. An in-plane Seed3 move can change
plug and ribbon access. The depth limit requires a change along Z.

### Ribbon passage and recovered board area

The UT8T front sleeve stays ahead of the Processing PCB at the flush
position. Its ribbon exits inboard from the front and at the left of
the Seed3 on the rear. The Mono gap beside Processing is 0.67 mm
against about 1.4 mm of ribbon thickness. A 50 mm stock UT6L would
also need at least 56 mm to reach the previous right-edge pocket, or
about 51 mm to cross over the top with the current openings, before
bend radius. The UT9B has a comparable right-pocket length bound. A
100 mm assembly gives more reach and needs room for the service bend.

Look for an open-edge ribbon passage that can accept the factory-terminated
cable before J1/J2 mate and keep the ribbon clear after assembly.
The previous **414 mm²** recovery is a separate round-cable
envelope result. Recovering most of the cutout is plausible with a
small relocated passage, subject to routing the full stock ribbon and
checking both stacks. Keep the active Processing outline provisional.

### Processing routing fit with the local pocket

The rigid connector bodies and strain reliefs set the board crossing.
At a horizontal bottom PROG opening, the visible mouth and its screws
need about 3 mm of bank movement on the existing faces. The UT8T
sleeve reaches about 24 mm above that opening behind the panel.
Screening orientations and offsets with the intact jack banks,
including Mono SEL.CV between IN and OUT, takes at least 25.8 mm of
upward movement with that adapter. Routing flexibility starts only
where the sleeve ends.

At the current upper opening, the 72 mm reference route puts the jacket
and its bend behind the Processing plane. Seated, it reaches **37.39 mm**
from the face and leaves **2.64 mm** to each panel's nearest side edge.
The rigid front end sets the local board crossing. This is a cable envelope
for screening complete stock assemblies.

A tighter **8.02 × 10.00 mm** right-edge Processing pocket spans
panel **X11.48–19.50 mm, Y15.25–25.25 mm**. A native KiCad
outline-only test with zone refill has no additional flags and keeps
the same 79 open connections and nine footprint-library warnings.
It reclaims **436.22 mm²**, about **84.5%** of the existing cutout.
At the current Mono mouth center, a symmetric rigid body crossing
this pocket can be **6.70 × 9.00 mm** at the Processing plane with a
0.50 mm allowance at the cut edges. The actual mold profile can be
asymmetric. Size the pocket to the chosen part and its installation
sweep.

Tested the **8.52 × 12.00 mm** pocket on a temporary Processing PCB with
the native J1/J2 and Seed3 socket locations. With zones refilled, the
pocket alone leaves the same **79 open connections** and adds three edge
clearance flags on one F.Cu `SEL_CONTACT_PUSH` dogleg. The nominal
clearance there is 0.351 mm against the 0.50 mm rule.

A short B.Cu detour between the same F.Cu anchors clears the pocket.
The trial uses 0.60/0.30 mm vias at (123.2834, 36.2539) and
(123.75, 41.6625) mm, with a corner at (123.2834, 41.1959) mm.
Check its return path before adopting the detour because the adjacent
plane changes from In1.Cu DGND to In2.Cu AGND along the B.Cu segment.
The recovered material also takes a 0.20 mm F.Cu route from the existing
`CV_RX_SHUNT_N` track at (115.896, 62.0043) mm via (121.4003, 56.50) mm
to R2834.1. That closes one connection without a layer change and stays
over In1.Cu DGND. The native trial goes from **79 to 78** open connections
with the same nine library-footprint warnings and zero schematic-parity
findings. Apply the routing to the active PCB after the cable sample sets
the actual pocket geometry.

</details>
