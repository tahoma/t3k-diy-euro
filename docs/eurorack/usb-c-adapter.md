# PROG USB-C extender

## Kit assembly

PROG uses a factory-terminated female-to-male USB-C extender and a mechanical
clip that attaches directly to the product I/O board. Kit assembly consists of
capturing the front receptacle in the clip and plugging the male end into
Seed3. The clip transfers insertion and extraction loads through the I/O
standoffs. All USB connections stay inside the terminated cable assembly, and
neither J1 nor J2 carries USB signals.

The current bench candidate is the 50 mm visible-ribbon ADT-Link `UT2D-UT4D`.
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
keeps both PROG openings fixed, with 38.49 mm peak nominal depth through 5 mm
of Seed plug withdrawal. It includes the proposed processor relief and the
clip's two I/O mounting holes. Use the CAD as a coupon starting point. The
sleeve fit, minimum bend, twist, tool grip, and wiring of the supplied cable
require physical verification before part selection.

## Bench qualification

1. Establish direct-to-Seed3 USB behavior as the control. With the assembly
   unpowered, meter CC1 and CC2 end to end and check isolation between them.
   Verify USB 2.0 data polarity, VBUS, ground, shield continuity, and the
   absence of added CC terminations on the exact sample.
2. Fit the clip and the 50 mm extender with the Seed plug exiting toward the
   panel. Confirm that mating and extracting a front plug loads the clip and
   the I/O standoffs. Check the Seed plug grip and the ribbon in the processor
   relief through seating and withdrawal with the boards assembled.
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

Mechanical qualification belongs to [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).
Cable, power coexistence and update qualification belong to [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).
