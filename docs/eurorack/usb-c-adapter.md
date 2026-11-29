# Shared PROG USB-C adapter

The Dev v1 trial uses one passive female-to-female PROG carrier and a stock
USB-C data cable to the Seed3. Both connectors on the carrier are through-hole
and the cable plugs in as supplied. Keep the existing vertical panel openings.
The trial has a marked front plug orientation. The kit target is normal USB-C
insertion in either orientation and a supplier-terminated cable. J1/J2 carry
no USB signals. [Orientation and fit trial](#passive-female-to-female-option) ·
[Kit options](#kit-assembly)

The previously routed detachable harness uses a front receptacle PCB and a
Seed3 plug paddle. Keep those boards for bench comparisons. Building its
harness by hand requires soldering seven conductors at the plug paddle.
[Mechanical study](front-panel-z-stackup.md#direct-seed3-harness-and-mechanical-only-io-mount) ·
[Earlier two-board cost model](v1-design-bom.md)

- [USB-C harness schematic project](../../hardware/eurorack/usb-c-adapter/t3k-euro-usb-c-adapter.kicad_pro) · [Harness overview](figures/usb-c-adapter-draft.png)
- [Front carrier PCB project](../../hardware/eurorack/usb-c-adapter/t3k-euro-usb-c-front-carrier.kicad_pro) · [Seed3 plug paddle PCB project](../../hardware/eurorack/usb-c-adapter/t3k-euro-usb-c-seed-paddle.kicad_pro)
- [Front carrier schematic preview](figures/usb-c-front-carrier-draft.png) · [Seed3 plug paddle schematic preview](figures/usb-c-seed-paddle-draft.png)
- [GCT USB4085 receptacle drawing](https://gct.co/files/drawings/usb4085.pdf)
- [GCT USB4155 plug drawing](https://www.mouser.com/datasheet/2/837/GCT_USB4155-3239711.pdf)
- [Hirose DF13 keyed header](https://www.hirose.com/en/product/p/CL0536-0156-0-25)

The adapter forwards both configuration contacts separately, with USB 2.0 D+/D−,
VBUS, signal return, and an independent shield. USB remains point-to-point
to the Seed3's existing device port. This is a captive, Seed-specific service
harness. Keep the internal plug in its marked test orientation until both
orientations are explicitly qualified. The second plug contact is the VCONN
position in an ordinary Type-C cable. Confirm attach behavior and safe
interaction with USB sources and cables before adopting this wiring. Leave
raw Type-C contact and custom footprint checks visible for #21/#34.
[USB-IF Type-C specification](https://usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-25)

| DF13 contact | Signal | Front USB-C contact | Seed3 paddle contact |
| -----------: | ------ | ------------------- | -------------------- |
|            1 | CC1    | A5                  | A5                   |
|            2 | CC2    | B5                  | B5                   |
|            3 | VBUS   | VBUS contacts       | VBUS contacts        |
|            4 | GND    | GND contacts        | GND contacts         |
|            5 | D−     | A7 and B7           | A7                   |
|            6 | D+     | A6 and B6           | A6                   |
|            7 | SH     | Shell               | Shell                |

## Earlier two-board Dev v1 prototype

Build the shared receptacle carrier, shielded harness and Seed3 plug paddle
as a removable assembly for the flat Dev v1 fixture. Hold the carrier in a
representative panel slot or a small mechanical fixture that takes plug
insertion force. Dev v1 and its J1/J2 connectors carry no USB nets. The
assembly plugs straight into the Seed3 device port and can be removed to
bring up the same Seed3 with its onboard port. This lets the bench validate
the product USB path before either product I/O PCB is ready.
[Dev v1 board interface](dev-v1-board-interface.md)

The two routed PCBs use their corresponding sheets from the harness schematic.
Open the same-named PCB projects for layout work. Keep one set of board sources
for all three assemblies. Build the front carrier at 0.80 mm nominal using
the existing GCT and keyed DF13 pose. The Dev mount can use a different
bracket as long as it supports the same PCB at the tabs and takes the plug
load off its solder joints. The paddle is a compact 0.80 mm nominal prototype.
The USB4155 drawing calls for a 0.8–1.0 mm PCB and a precise placement at
the front edge. Measure the finished board thickness at seating before
fitting the plug. A standard 0.8 mm fabrication tolerance can put some boards
below that window.
[Mechanical study](front-panel-z-stackup.md#direct-seed3-harness-and-mechanical-only-io-mount) ·
[GCT USB4155 layout and assembly, pp. 2–3](https://www.mouser.com/datasheet/2/837/GCT_USB4155-3239711.pdf#page=2) ·
[Example fab capabilities](https://jlcpcb.com/capabilities/Capabilities?type=1)

Route D+/D− as a short, coupled 90 Ω nominal differential pair over a
continuous USB ground reference on both PCBs. Get trace width and spacing
from each actual fabrication stackup. Avoid extra stubs and layer changes,
and carry the twisted pair and shield as close to the connector breakouts as
assembly allows. Keep VBUS and signal return continuous, carry the shield
separately as shown, and preserve both independent CC paths and the
orientation marks. Use the same connector launches on the bench and in the
product so measured results apply to the packaged route.
[TI USB 2.0 layout guidance](https://www.ti.com/lit/an/swca124/swca124.pdf)

## Routed prototype evidence

| PCB                      | Bare outline, nominal   | Main F.Cu pair             | Layout preview                                                              |
| ------------------------ | ----------------------- | -------------------------- | --------------------------------------------------------------------------- |
| Front receptacle carrier | 26.25 × 20.09 × 0.80 mm | 21.93 mm D+ / 23.73 mm D−  | [Carrier, with GCT connector model](figures/usb-c-front-carrier-layout.png) |
| Seed3 plug paddle        | 9.60 × 6.00 × 0.80 mm   | 2.84 mm each, no data vias | [Paddle, bare PCB](figures/usb-c-seed-paddle-layout.png)                    |

Both use a four-layer prototype stack and a nominal 0.0994 mm outer
dielectric over the inner USB ground reference. The uniform trunk uses
0.18 mm traces and 0.18 mm edge-to-edge spacing. Connector launches and
short orientation branches use local geometry. The design target remains
90 Ω. Approximate bare and solder-mask models differ, so confirm the
actual fabrication stack and geometry before relying on an impedance value.
The pedal uses Seed's internal full-speed USB port. Measure the routed
adapter with the chosen harness at the speed the connected host negotiates.
[Fabricator impedance calculator](https://jlcpcb.com/pcb-impedance-calculator)

The KiCad 10.0.8 harness ERC passed. Both routed boards passed PCB DRC
with schematic parity, zero violations, and zero unconnected items.
The drill exports contain the GCT plated shell slots. Ask the fabricator
to review the 0.20 mm paddle copper-to-edge and the 0.40 mm finished holes
on the front carrier before ordering. Confirm the minimum milled radius
and check its fit at the carrier tabs and I/O slot.

The actual carrier outline and drill geometry were substituted into the
nominal stack study for both panels. The route still comes to **39.78 mm**
depth with the modeled cable and plug. The carrier clears the display by
3.26 mm on Mono and 13.42 mm on Stereo. The DF13 and carrier clear J1 by
4.86 mm and 8.75 mm respectively. The modeled paddle substrate has about
0.55 mm of axial space within the Seed-end boot. For #20, check the actual
DF13 body, plug boot, strain relief, and assembled tolerance stack.

## Can the Seed3 plug use a cable termination?

The front carrier handles panel mounting and the receptacle breakout. The
Seed3 end just needs a male plug and strain relief. The prototype paddle
gives that plug solder lands for the custom cable. A direct-to-wire plug
with two separate CC contact terminations can replace the entire paddle.
This retains the same front carrier, DF13 pinout and shielded cable.

Amtek's `5US4C05SM-124SDBUAQ1` 24-contact solder-tail plug is one candidate.
Its drawing shows a 10.4 × 4.5 mm optional cover, inside the 11 × 6.4 mm
cross-section modeled at the Seed3 end. Verify A5/B5 availability at the
solder tails, shell continuity, cover and strain-relief length, solder access,
and sample availability in kit quantities. The sample still needs both
external plug orientations and protected CC/VCONN checks. At the current
five-build budget it would remove the paddle's $1.20 bare-board allocation
per unit. Compare the actual prices of the plugs and strain relief as part of
that trade. Keep the routed paddle as a bench alternative while evaluating the plug.
[Amtek solder-tail plug drawing, p. 6-25](https://alcom.be/uploads/Amtek-USB-3.1-Type-C-Datasheet.pdf) ·
[USB-IF Type-C cable and connector specification](https://usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-25)

## Passive female-to-female option

Keep the existing front GCT location. Prototype the second receptacle on
the same carrier PCB and use a stock short USB 2.0 data cable between
the carrier and Seed3. The carrier forwards D+/D−, 5 V VBUS, ground and
shield, with independent CC paths. The four-layer, 0.80 mm carrier uses
two through-hole GCT `USB4085-GF-A` receptacles. The rear connector turns
90° in the carrier plane. The continuous PCB blade crosses an I/O-board
slot with a nominal 10.7 mm blade height and a 1.10 × 11.0 mm clear opening
(panel Y 6.75–17.75 mm). A clamp or saddle needs to capture the blade and
transfer plug forces to the fixture. The I/O board carries no USB nets.
[KiCad project](../../hardware/eurorack/usb-c-adapter/t3k-euro-usb-c-coupler.kicad_pro) ·
[PCB preview](figures/usb-c-coupler-board.png) ·
[Schematic preview](figures/usb-c-coupler-schematic.png)

KiCad 10.0.8 `sch erc` and `pcb drc --schematic-parity --refill-zones`
reported zero violations, unconnected items and parity differences. A second
DRC run in a temporary copy enabled the default-disabled courtyard,
track-to-via centering, tuning-profile geometry, symbol footprint filter and
footprint component type checks. It also reported zero findings. The
exported netlist independently verified separate shield and signal ground,
USB pair polarity, the VBUS path, both CC links and open SBU contacts.

A regular C-to-C cable carries one CC wire. With the internal plug
seated on rear CC1, the front works when its active contact lands on
front CC1. The opposite front orientation can leave VBUS off. Fix or
mark the internal plug orientation at the carrier. Use a dot at PROG and
a removable dot on the working face of the **module end of the tested
external cable**. Plug molding and logo placement do not establish a
universal side. A replacement cable may need its own orientation check.
With power disconnected, meter both ends of the stock internal cable to
identify the active CC path and check the other contact's isolation. Mark the
installed orientations at both internal ends. Bridge only the corresponding
carrier solder link, `JP1` for A5/CC1 or `JP2` for B5/CC2. Leave the other
open. Use a protected 5 V Type-C source to qualify attach, VBUS and VCONN
in all test orientations, including with an electronically marked cable.
Establish which front orientation enumerates, then compare serial, preset
upload and DFU with the direct Seed3 connection. Check USB-only, rack-only
and simultaneous power for backfeed before leaving the assembly connected.
[USB-IF Type-C specification](https://usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-25) ·
[Microchip's direct-port CC explanation](https://developerhelp.microchip.com/xwiki/bin/view/applications/usb/typec-features/cc-vconn-signals/)

With a direct cable, either Seed3 CC contact can detect the cable's single
CC wire. The coupler contacts are passive traces. For an internal plug fixed
to rear CC1, the two continuous paths at the front are as follows.

| External plug selects | Carrier connection    | Result at the internal plug                                |
| --------------------- | --------------------- | ---------------------------------------------------------- |
| Front CC1             | Front CC1 to rear CC1 | The cable's CC wire reaches a Seed3 attach contact.        |
| Front CC2             | Front CC2 to rear CC2 | The other plug contact, with no CC wire through the cable. |

A desktop front-panel extension can carry both CC conductors all the way
to the controller using its keyed internal header. A standard detachable
C-to-C cable in the middle supplies only one of those conductors. Premier
Cable documents the orientation effect for its own panel-mount coupler.
[USB-IF front-panel wiring, §3.2.1](https://www.usb.org/sites/default/files/USB3p1_Front_Panel_CabCon_Implment_Doc_Rev1p1.pdf#page=19) ·
[Premier Cable panel coupler](https://www.premier-cable.store/products/round-panel-mount-adapter-usb-3-1-c)

### Kit assembly

The preferred product approach is a factory-terminated female-to-male
extension with a mechanical clip mounted directly to the I/O board. The kit
builder secures the receptacle behind PROG and plugs in the Seed3 end. The
clip locates the shell at the existing opening and carries insertion and
extraction loads through the I/O standoffs. USB signals stay inside the
factory cable. The two independent CC paths support the target of normal
front plug insertion in either orientation. Verify this with ordinary and
electronically marked external cables, including USB/backfeed checks.

ADT-Link `UT2D-UT4D` is a complete female-to-male lead with a low-profile
right-angle rear plug. The vendor schematic shows the two CC paths carried
independently over ribbon pins 4 and 10. Confirm the sample has no added
CC terminations and verify shield behavior. The vendor lists 30, 50 and
100 mm visible-ribbon lengths at $4 each and advises securing the lead inside
equipment. Stock and shipping require confirmation. Use a shell retainer and
strain relief for the thin cable. [Product and STEP archive](https://www.adtlink.cn/en/product/UTT2-MF-13P.html) ·
[Schematic, sheet 1](https://www.adt.link/download/schematic_usb.pdf#page=1) ·
[Sample listing](https://www.adt.link/product/UTT2-MF-13P-Shop.html)

The `UT2D-UT4D` STEP from 2026-05-07 clears the two fixed 4.00 × 9.55 mm
openings and existing display, J1 and upper rail envelopes when the female
port is flush. Opening clearance is 0.42 mm per side and 0.31 mm per end.
Use the broader [side relief and shell retainer approach](front-panel-z-stackup.md#full-usb-c-route-and-retainer),
which gives the female body 0.75 mm to the I/O PCB in both variants.
The narrow Dev coupler blade slot overlaps the female shell assembly on both
panels. The Seed3 plug reaches **38.49 mm** at the chosen orientation, with
**1.31 mm** depth remaining around the bare plug. The full vendor STEP also
includes a separate heat-shrink surface at the Seed end. Held straight, that
sleeve crosses the processor PCB. The full sleeve reaches 53.81 mm in the
opposite orientation. The 50 mm exposed ribbon is the provisional fit sample
for both panels with a slot in the shared processor. The [full route and I/O
clip study](front-panel-z-stackup.md#ut2d-ut4d-clip-and-cable-route) records the
CAD fit and bench checks before part selection.
[#20 mechanical qualification](https://github.com/tahoma/t3k-diy-euro/issues/20) ·
[#21 USB qualification](https://github.com/tahoma/t3k-diy-euro/issues/21)

Jinbeili lists a factory female-to-male `USB-20C-F-01E175` with independent
CC1 and CC2 in its six-wire option. The vendor quotes a typical custom minimum
of 500 and its linked drawing depicts a different pigtail. The final plug,
envelope, shielding, mounting dimensions and sample quantity are open. The ADT-Link
`UT2H-UT4F` is also sold as a complete assembly. Its modeled seated depth in
the original rearward route is 71.30 mm on Mono and 68.76 mm on Stereo, and
the exact assembly's CC wiring remains unverified.
[Jinbeili drawing and wiring options](https://www.jbl-ec.com/usb-20c-f-01e175-2p-l-screw-lock-panel-mount-usb-type-c-extension-cable-product/) ·
[ADT-Link assembly](https://www.adtlink.cn/en/product/UTT2-MF-12P.html) ·
[ADT-Link route and clearance](front-panel-z-stackup.md#full-usb-c-route-and-retainer)

The Jinbeili drawing's pictured shell is a 23.5 mm-long screw flange. In the
current vertical openings it would extend into the upper rail on both panels.
Its 10.6 mm-long central shoulder is closer to the space available for a
compact captured shell. Treat these dimensions as a retainer sizing reference
for that pictured part and obtain a drawing for the actual six-wire assembly.
[Drawing of the pictured pigtail](https://www.jbl-ec.com/uploads/USB-20C-F-01E146-100724AWG-100MM_1.png)

### Sideways coupler and stock cable

Both variants keep the front PROG opening and the existing Seed3 seat. The
rear receptacle opens toward the top of the panel at Y 12.25 mm and Z 31.60 mm.
The rear plug exits inboard, and the Seed3 plug exits toward the front panel.
Adafruit `6372` is a 75 mm stock cable with two slim right-angle USB-C plugs.
Photo measurements estimate a 62 mm free ribbon with a 5.7 × 1.5 mm section.
The model keeps the same free length as the plugs withdraw and checks the
ribbon section and its twist against the stack. The nominal bend target is
about 6 mm radius. The finished cable, strain relief, permissible twist and
minimum radius need sample measurements. [Adafruit 6372](https://www.adafruit.com/product/6372)

The modeled withdrawal is toward the panel top at either end, one plug at a
time. A 5 mm stroke clears the estimated 4.55 mm insertion at either end.
The modeled rear elbow reaches Z 38.05 mm. The Seed3 elbow reaches
**39.78 mm** against the **39.8 mm** target on both variants. The **0.02 mm**
remaining depth comes from nominal dimensions and is too small for a release
tolerance. Trial a compact or shallower plug or Seed3 socket before relying on
this stack. Qualify real grip or a pull tool with the assembled boards, and
provide a load-bearing capture for the carrier blade. Routine USB connection
uses the front port. The internal cable motions are bench and service checks.

Across both 5 mm motions, the dense interpolation screen gives a 61.94–62.01 mm
free length and a 5.98 mm minimum centerline radius. The modeled flex reaches
39.74 mm on Mono and 39.47 mm on Stereo. Rigid swept volumes and cable solids
at 23 Mono and 21 Stereo positions clear the modeled stack. The minimum
sampled ribbon-to-processor clearance is 0.07 mm on Mono and 0.08 mm on Stereo.
Keep space for a service pull on the plug body. Finger grip is unverified,
with as little as 1.64 mm to the side of the carrier elbow.

[Route model](../../hardware/eurorack/usb_ff_coupler_study.py) ·
[Cable path data](../../hardware/eurorack/usb_ff_coupler_routes.json) ·
[Side-by-side route preview](figures/usb-ff-coupler-route.png) ·
[Vector route preview](figures/usb-ff-coupler-route.svg)

From the repository root, reproduce the nominal collision report and preview
with CadQuery, NumPy, SciPy and the GCT model from KiCad. Add `--step` to export
the two seated assemblies and their withdrawn states.

```sh
python3 hardware/eurorack/usb_ff_coupler_study.py /tmp/t3k-usb-coupler-fit \
  --gct-step /Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels/Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4085.step \
  --travel-step 0.5
```

### Earlier inline screen

The existing inline rear receptacle position puts its mouth at **22.87 mm**
behind the face, leaving **16.93 mm** before the 39.8 mm limit. The straight
plug screened earlier used **46.97 mm** just to reach the cable exit. A slim
right-angle plug at the rear receptacle should turn toward the panel center.
A 5–7 mm mated depth envelope puts its rigid body at about 28–30 mm.
Check the actual plug and unplug travel with the boards assembled.
[Existing rear receptacle study](front-panel-z-stackup.md#mechanical-only-support-and-a-rear-usb-c-receptacle)

The Seed3 socket center is at **36.58 mm**. The boot, ribbon and any bend
have **3.22 mm** available on its deeper side. Use a Seed-end elbow
whose ribbon exits **toward the panel**. The STEP screen uses a 3.20 mm deep
shoulder from the product photos, giving **39.78 mm** at the Seed3 end.
The rigid envelopes clear both variants when seated and in separate
withdrawal sweeps. The carrier plug reaches 29.87 mm seated or 34.87 mm
after 5 mm of travel. The Seed plug reaches 39.78 mm with 10 mm of travel.
The opposite Seed orientation puts the ribbon start at **40.88 mm**.
The nominal Seed clearance of about **0.02 mm** depends on the
estimated boot geometry. Measure before setting cable or socket tolerances.
This screen covers the rigid bodies and leaves ribbon routing, connector
reach and access with both ends joined for the cable sample.
[Editable CadQuery screen](../../hardware/eurorack/usb_gct_carrier_study.py)

Compare the **Adafruit 6372** and **6369** (75 mm, same- and opposite-side
plugs respectively). Their photos give roughly 62 mm of free ribbon.
The **6370** (100 mm, same-side plugs) allows about 89 mm for routing and
withdrawal trials. Each plug turns along the narrow axis of the
USB shell. At the existing inline rear mouth the ribbon is wide in the
panel Y direction, while at Seed3 it is wide in X. Reserve room for a
gentle quarter twist and easy-axis bends. A centerline pass alone does not
qualify that twist. If the inline arrangement squeezes it, evaluate a rear
receptacle turned within the same carrier plane. Check both panel widths,
the rail, the I/O and processor boards, J1, slack, and access during plug
withdrawal with the measured cable.
[Adafruit 6372](https://www.adafruit.com/product/6372) ·
[Adafruit 6370](https://www.adafruit.com/product/6370) ·
[Adafruit 6369](https://www.adafruit.com/product/6369)

## Assembling the earlier paddle prototype

Solder the receptacle’s through-hole signal tails and shell stakes and the
DF13 header from the outer side of the carrier before installing its mount.
Inspect pin fill and check for bridges between the GCT contacts. Support the
assembled carrier during repeated insertion and extraction.

The Seed3 USB4155 plug has two staggered fine-pitch contact rows. GCT
shows reflow fixtures for this part, and the inner row is obscured once
seated. Plan to apply paste and reflow the plug by hand with a hold-down,
then inspect and meter every contact before soldering the seven harness
wires. Match each conductor to the numbered land and the DF13 map above.
Viewed from the cable end with the labels upright, the lands read
7–2–4–5–6–1–3. An iron-only workflow for the plug remains to be proven. Give the
cable independent strain relief so load stays off the solder lands.
[GCT reflow method, p. 3](https://www.mouser.com/datasheet/2/837/GCT_USB4155-3239711.pdf#page=3)

## Bring-up of the earlier paddle prototype

1. Record a direct-to-Seed3 baseline with a known-good cable. Check attach,
   enumeration, serial, preset upload and DFU at the negotiated USB speed.
2. Before attaching a host, verify connector contact numbering, continuity,
   D+/D− polarity, both CC paths, the shield path and the absence of shorts.
   Use a protected Type-C source or analyzer to check attach, CC/VCONN
   behavior and VBUS for both external plug orientations, with the Seed
   paddle in its marked position. Include an e-marked cable. Resolve any
   unexpected voltage or current on the unused CC/VCONN path before testing
   unrestricted host ports.
3. Repeat the direct baseline tests through the carrier and intended
   harness using the same Seed3, host, firmware and external USB cable.
   Check for transfer retries or link resets during repeated uploads with a
   USB analyzer if available. Check D+/D− waveform quality at the negotiated
   speed with a suitable fixture if link margin is in doubt. Compare VBUS drop
   and backfeed with USB-only, rack-only and dual-source power and during plug
   and power transitions. Record results for the tested service path under #21.
4. Repeat fit and electrical checks in both finished stacks. Verify the
   different I/O clearances, retention and extraction, cable bends and
   accessible plug handling with the actual faceplate and boards. Credit
   the flat fixture for early circuit and routing evidence. Fit and access
   acceptance stay with #20.

[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) ·
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20)
