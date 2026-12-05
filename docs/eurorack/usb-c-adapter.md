# PROG USB-C extender

## Kit assembly

Use a complete factory-terminated female-to-male USB-C extender available
off the shelf in single quantities. Qualify the catalog length and molded
ends as supplied. The extender mounts directly to the faceplate with
catalog fasteners, and the faceplate carries the insertion and extraction
loads. Part selection is open. The printed-retainer
study is archived below as a cable-routing reference. J1 and J2 carry no USB
signals.

The cable-routing reference is the 50 mm visible-ribbon ADT-Link `UT2D-UT4D`.
The supplier shows separate paths for CC1 and CC2 over ribbon pins 4 and 10,
plus USB 2.0 data and VBUS. Specify the variant with the two CC paths carried
through independently and without added CC terminations. One ordinary C-to-C
cable carries one CC wire, so a detachable cable behind a passive receptacle
coupler previously depended on front plug orientation. The assembled extender
preserves access to both Seed3 CC contacts for routine front plug insertion.
[ADT-Link product and CAD](https://www.adtlink.cn/en/product/UTT2-MF-13P.html) ·
[ADT-Link wiring, sheet 1](https://www.adt.link/download/schematic_usb.pdf#page=1) ·
[ADT-Link sample listing](https://www.adt.link/product/UTT2-MF-13P-Shop.html) ·
[Type-C CC and VCONN reference](https://developerhelp.microchip.com/xwiki/bin/view/applications/usb/typec-features/cc-vconn-signals/)

The [50 mm routing and clip study](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route)
kept both PROG centers fixed at 38.49 mm peak nominal depth through 5 mm of
Seed plug withdrawal with a proposed processor relief. This remains a cable
envelope reference. A replacement mount needs a new check with the selected
through-hole J1/J2 stack. Verify bend, twist, tool grip and cable wiring on a sample.

## Direct faceplate fit study

The [current front panels](front-panel-sketch.md) show **4.00 × 9.55 mm**
vertical openings centered at **y = 20.25 mm** with **17 mm** vertical screw
pitch. The upper screw sits below the rail band. Use the selected cable's
drawing to set the cutout, fasteners and thread engagement. Check external
plug bodies beside an adjacent module. The [combined fit study](front-panel-z-stackup.md#combined-j1-display-and-prog-fit)
checks the socketed display, relocated through-hole J1, PROG board passage
and the two ends of the extender. The 39.8 mm depth target includes the Seed
plug through withdrawal.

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
within that depth through withdrawal. Route and service the exact cable in the
common through-hole stack before releasing either panel.

## Shallow stock cable candidates

The candidates below were screened at the relocated vertical PROG trial
centers, against the through-hole J1 and socketed display. None has dimensional
evidence for the full 39.8 mm stack, so part selection and the machining
pattern remain open. The prices are single-unit listings before tax and any
unlisted shipping.

| Candidate                                  | Published dimensions and stock                                                                                                                                                                                                                    | Remaining fit check                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| USBFever `UF006446`                        | 17 mm screw pitch and 300 mm length. In stock at $9.99. [Listing](https://www.usbfever.com/right-angle-usb-c-male-to-panel-mount-female-cable)                                                                                                    | With the U-turn toward the faceplate, photo scaling estimates 3.1–3.5 mm rear rise, or 39.7–40.1 mm from the face. The front boot estimate straddles the 27.4 mm first-flex limit. The plug heel, processor relief and withdrawal need a sample. [Plug photo](https://www.usbfever.com/image/cache/catalog/USB%20Cables/006446_2-500x500.jpg) |
| win-hezhu `176000574956`, 0.3 m Left Right | 25.3 × 8.0 mm flange, 17 mm M3 pitch and 17 mm female body before the boot. Listed at $8.29 plus $6.99 shipping. [Listing](https://www.ebay.com/itm/176000574956) · [Seller drawing](https://i.ebayimg.com/images/g/DAoAAOSwzgJiCax0/s-l1600.jpg) | First-flex estimate of 21–23 mm from the female face gives an estimated front turn of roughly 34 mm from the panel face. Male rear rise, boot width at Mono J1 and slack for the 300 mm cable remain unmeasured.                                                                                                                              |
| JSADZKJ `QNPK1SQ` / `B0FQNPK1SQ`           | 25.2 × 8.2 mm flange, 17 mm screw pitch and 1.5 mm ribbon. [Drawing](https://images.ibspot.com/90w3xfi40j2m5j71y1fbf4dvnx0b?format=webp&height=800&width=800)                                                                                     | About 31 mm to first flex behind the flange, based on the product image. The male outlet turns sideways in the Seed board plane. Its housing depth and a viable tight ribbon bend remain unverified.                                                                                                                                          |

At the current y = 20.25 mm center, a sample must clear the display and J1, route its full
length, and stay below the rear plane both plugged in and during withdrawal.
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

The forward leg still crosses the processor PCB plane. With the Seed3 at
its present panel Y = 42 mm, a 10 mm service pull also places the estimated
elbow envelope inside J1. Moving the Seed **4.5 mm down the panel** as part
of the trial leaves **1.32 mm** to J1 at full pull. At that position the
round cable leaves the mold below the old ribbon relief. If it immediately
turns rearward at the assumed R8.6, a conservative cutout sweep runs from
about **Y = 21 to 58.2 mm**. It can narrow below the plug to a cable passage.
The modeled width between the under-Seed socket rows is **11.18 mm** with
0.5 mm per side reserved. Measure the actual mold and check copper routing,
board strength, header engagement and access to grip the plug before drawing
a cutout. The 10 mm is a service screening stroke, including clearance past a
standard 6.65 mm nominal USB-C plug blade.
[USBFever connector photo](https://www.usbfever.com/image/cache/catalog/USB%20Cables/006446_2-500x500.jpg) ·
[USB-IF plug dimensions](https://www.usb.org/sites/default/files/USB%20Type-C_Compliance%20Document_Rev_2_1b_June_2021.pdf)

The independent faceplate bend is still **38.4–40.4 mm** by the photo estimates.
With the 1.6 mm FR-4 plate, Ø4.4 mm jacket and assumed R8.6, first flex must
start within **26.9 mm of the back of the faceplate** to leave a 0.5 mm depth
reserve. Verify the exact bend, route for the 300 mm lead at both end
positions, tool access with the boards assembled and USB operation in both
orientations. The front screw positions still use the y = 20.25 mm trial.
A lower Seed socket makes the rear depth credible for #20/#21; the complete
cable and service path still require a sample.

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
usable projection toward the rear from the port axis. Check the entire
straight pull and first bend before restoring Processing material. Verify
both parts against the 4 × 9.55 mm faceplate opening, the two screws, the
Mono display and J1, and front USB in both orientations. These are
candidates for #20/#21, pending the actual sample dimensions.

The 152 mm My Cable Mart `FE-USB2CC-PM-6IN` is a shorter straight-lead
candidate. The supplier specifies a 4.5 mm cable. The screw spacing,
free jacket length and front boot length need measurement.
[Supplier listing](https://www.mycablemart.com/store/cart.php?m=product_detail&p=11336) ·
[Supplier datasheet](https://www.mycablemart.com/products/datasheets/USB2CC-PM_spec.pdf)

## Cable retention and service slack

The gallery's [compact cable study](board-mockups.md#mated-stacks-with-the-prog-extender)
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

Sweeping 0–10 mm of plug travel in 1 mm steps gives a common
**66.5–73.0 mm** free-span range for the modeled round cable route with
0.5 mm side clearance. This screen covers the panel edges. Check the
component, rack and grip clearances separately. Use the actual free
length between rigid strain reliefs when comparing to a sales listing.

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
current model. Verify local board-side clearance through withdrawal,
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

Look for an open-edge ribbon passage that can accept the factory-
terminated cable, clear J1/J2, and accommodate plug withdrawal.
The previous **414 mm²** recovery is a separate round-cable
envelope result. Recovering most of the cutout is plausible with a
small relocated passage, subject to routing the full stock ribbon and
checking both stacks. Keep the active Processing outline provisional.

### Processing routing fit with the local pocket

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

### Sample test on the mated stacks

Test the shortest stock straight or side-exit lead that can reach both
ends with an accessible service bend. Assemble with the actual rack
ribbon and rack rail envelope. Release hand support and any temporary
fixtures. Reorient the module and repeat plug seating and withdrawal.
Check that the jacket stays within 39.8 mm and clear of the boards and
ribbon, preserves a suitable bend radius, and leaves the Seed3 plug
fully seated without sustained side load. Record the actual routing and
withdrawal clearance for both builds in #107.

If the clearance depends on holding the cable in a particular shape,
record that dependency. A retained route needs stock attachment hardware,
fixed anchor locations and a free service loop at the Seed3 end. Check
the loop under plug movement so the anchors take the cable load without
pulling on the Seed3 receptacle. The Mono UF006446 mold interference
still needs its own fit check.

## Bench qualification

1. Establish direct-to-Seed3 USB behavior as the control. With the assembly
   unpowered, meter CC1 and CC2 end to end and check isolation between them.
   Verify USB 2.0 data polarity, VBUS, ground, shield continuity, and the
   absence of added CC terminations on the exact sample.
2. Fit the candidate mount and terminated cable. Confirm that mating and
   extracting a front plug loads the mount and the panel or I/O standoffs.
   Check the Seed plug grip and repeatable cable placement with the boards
   assembled using the [retention and service checks](#cable-retention-and-service-slack).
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
