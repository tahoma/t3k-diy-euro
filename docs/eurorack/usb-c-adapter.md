# PROG USB-C extender

## Kit assembly

Use a stock, factory-terminated female-to-male USB-C extender that mounts
directly to the faceplate with catalog fasteners. The faceplate carries the
insertion and extraction loads. Part selection is open. The printed-retainer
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

The current 4.00 × 9.55 mm vertical openings are 4.84 mm from the right
edges of both panels. The nominal centered body allowance is 9.18 × 12.00 mm
behind the face. The 39.8 mm depth check includes the Seed plug and its
withdrawal path. These dimensions screen mount candidates before any change
to the artwork.

The existing centers put the upper screw of a narrow two-screw flange in the
rack rail band. Turning the flange horizontally puts the outer screw off the
panel. A trial at **y = 20.25 mm** on both panels fits an **8.0 × 26.4 mm**
flange envelope with 0.75 mm to either encoder, 1.05 mm to the rail and Mono
display carrier, and 0.63 mm or more to the panel edge. These are nominal plan
gaps. The diagram shows an illustrative 19.9 mm screw pitch and Ø3.3 mm holes.
Use the selected cable's actual drawing for the aperture, fasteners, engagement
and seating, including thicker external plug bodies beside an adjacent module.

| Trial center in mm from top left | T3K Mono        | ST3K Stereo    |
| -------------------------------- | --------------- | -------------- |
| Vertical PROG                    | (25.55, 20.25)  | (35.50, 20.25) |
| SEL encoder                      | (14.30, 26.90)  | (24.25, 26.90) |
| SEL.CV                           | (15.09, 115.60) | (10.26, 26.90) |

![Direct faceplate mount trial on the top 48 mm of both panels](figures/prog-face-mount-screen.png)

[Editable drawing](figures/prog-face-mount-screen.svg)

The current artwork still records the original holes. The trial moves the
Mono encoder 0.79 mm left and the Stereo encoder/CV pair 2.64 mm left. The
display and six parameter pots stay at their current centers. The [combined
fit study](front-panel-z-stackup.md#combined-j1-display-and-prog-fit) checks the
socketed display and relocated through-hole J1 together with the PROG board
passage, screws and both ends of the extender.

The [full-height panel trial](front-panel-sketch.md#lower-prog-fit-trial) shows
the same lower PROG centers with the 17 mm screw pitch of the stock cable
candidate and the revised SEL positions from the combined fit study.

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

The 17 mm screw pattern can be screened at the y = 20.25 mm trial. At the
original y = 12.25 mm both variants put the upper screw at y = 3.75 mm, in the
rack rail band. A sample must clear the actual display and J1, route its full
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

## Bench qualification

1. Establish direct-to-Seed3 USB behavior as the control. With the assembly
   unpowered, meter CC1 and CC2 end to end and check isolation between them.
   Verify USB 2.0 data polarity, VBUS, ground, shield continuity, and the
   absence of added CC terminations on the exact sample.
2. Fit the candidate mount and terminated cable. Confirm that mating and
   extracting a front plug loads the mount and the panel or I/O standoffs.
   Check the Seed plug grip and cable through seating and withdrawal with
   the boards assembled.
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
