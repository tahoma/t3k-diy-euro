# Bottom PROG USB-C extender

**Fit is open on both products.** The routed Processing board places the
Seed3 receptacle beyond the 39.8 mm rigid depth target. The ribbon in the
drawing is a sizing model. None of the [screened retail assemblies](retail-sourcing-audit.md#prog-cable-evidence)
fits this stack. Keep the reliefs provisional under
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) and hold Dev v1
fabrication until the [product buildability review](fabrication-waves.md#before-the-first-fabrication-wave)
covers the complete assembly.

## Kit assembly

The working panel uses a horizontal screw-mounted USB-C receptacle at
the lower edge. Route its ribbon above Processing and between the
factory-header Seed3 sockets. Use a complete factory-terminated cable
stocked in singles for delivery to the builder by a major authorized
distributor, with stock fasteners and a faceplate-mounted flange that
carries front plug loads. The inter-board connectors carry
no USB signals. The [service contract](decisions/0003-front-usb-updates-and-service-recovery.md)
uses the Seed3 USB port for serial, preset uploads and software-triggered
firmware updates while mounted.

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

The factory Seed3 headers seat in two single-row, through-hole Samtec
`SSW-120-01-G-S` strips at 2.54 mm pitch and 15.24 mm between rows. The socket
body is **8.51 mm** high. The factory header shoulder adds **2.055 mm** in
Daisy's STEP, giving a nominal PCB-to-PCB seat of **10.565 mm**. The Seed3 USB
mouth is at **Y62.02 mm** from the top and **Z38.633 mm** from the front face.
The two published pin projections (7.56 mm in Daisy's STEP and 8.40 mm in its
technical drawing) imply **5.50–6.35 mm** of nominal insertion versus Samtec's
**3.68–6.35 mm** range. Measure the received module and fit both rows squarely
before release.
[Samtec SSW product](https://www.samtec.com/products/ssw-120-01-g-s) ·
[Insertion specifications](https://suddendocs.samtec.com/catalog_english/ssw_th.pdf) ·
[Daisy Seed3 CAD](https://docs.daisy.audio/hardware/Seed3/#cad-files) ·
[Daisy drawing, p. 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=8)

Assuming a first flex at **Z21.60 mm**, a 7 × 1.5 mm ribbon, a 22 mm
male transition, 3 mm of straight ribbon beside the plug and R3.50 mm
turns, the sizing model needs **103.5 mm of exposed ribbon**. The under-Seed straight span
is **Z31.63 mm**. The 7.00 mm plug envelope reaches **42.13 mm** from the face,
**2.33 mm beyond the 39.8 mm target**. These dimensions screen the two single-row
sockets with a provisional cable path. Refit the stock cable, plug profile and
bend with the rack power ribbon in place. Preserve the PROG and mating datums
where possible.

The model keeps **8.00 × 4.36 mm** of local relief on Processing and
**13.50 × 8.50 mm** on each I/O board. The rest of the cable path runs
above Processing. Use the measured boots, the actual cable shape and
the fabricator's attainable relief corner radii before fixing either relief.
Compare exposed length between the ends of the rigid boots. A nominal 100 mm
overall assembly cannot provide the 103.5 mm required by this model.

## Shared mechanical placement and seating

![Mono and Stereo connector and support positions with the shared Seed3 seating section](figures/under-seed-stack.png)

[Current stack isometrics and front art](board-mockups.md#working-product-stack)

Both panels use the same Processing board, three through-hole mating bodies
and one M2 retainer. X is relative to the panel center, increasing to the
right as viewed from the front. Y is down from the top edge. Both display
centers are at **Y13.05 mm**. The 16 × 8.5 mm
window still clears the modeled upper rail band by **2.30 mm**. The
centered Seed3 landing and outward lower mates clear the stock-header
socket rows.
[Samtec SLM](https://www.samtec.com/products/slm) ·
[Samtec DWM](https://www.samtec.com/products/dwm)

| Body               | Panel-relative center (mm) | Processing KiCad (mm) | Orientation | Nominal clearance from envelope screen                  |
| ------------------ | -------------------------- | --------------------- | ----------- | ------------------------------------------------------- |
| J1 upper, 22       | X−11.60/Y19.00             | 102.40/41.00          | Horizontal  | 3.89 mm to nearest pot, 0.93 mm to display tail         |
| J2 lower left, 14  | X−16.475/Y115.85           | 97.525/137.85         | Vertical    | 0.535 mm to Processing side edge                        |
| J3 lower right, 14 | X+16.475/Y115.85           | 130.475/137.85        | Vertical    | 0.535 mm to Processing side edge                        |
| M2 standoff        | X+6.35/Y40.90              | 120.35/62.90          | Through Z   | 0.63 mm at the hex body and 1.10 mm beside the ribbon   |

The J1 tail clearance applies only to the placeholder display. The
[Lite-On display check](front-panel-z-stackup.md#stocked-lite-on-ltd-2601wc-fit-check)
shows interference at J1 on both I/O boards.
The nearest Stereo right bypass gate land projects 0.570 mm from the J3
body in native CAD. Check socket solder tails, the selected plug boot,
and simultaneous engagement on the mated coupon.
[Native placement review](product-placement.md#clearance-review-before-routing)

| Physical mate      | Physical pads  | Contacts from the logical pinout      |
| ------------------ | -------------- | ------------------------------------- |
| J1 upper, 22       | 1–20, 21, 22   | J2.1–20, J1.5 (CTRL_5V), J1.8 (DGND)  |
| J2 lower left, 14  | 1–4, 5–6, 7–14 | J1.1–4, J1.6–7, J1.9–16               |
| J3 lower right, 14 | 1–14           | J1.17–30                              |

The three native product schematics and PCBs use this 50-contact permutation.
The I²C pair on physical J2.5/.6 sits in the same 2 × 2 group as DGND on J2.3.
On Mono, J1.3 grounds the unused right converter input at the I/O board and J1.7
is open. Processing J30 carries Seed3 physical contacts H1–H40. The 1.27 mm
Samtec trials use a 2.54 mm row spacing, 0.66 mm finished holes on DWM and 0.80
mm on SLM. Check polarization or assembly marking, actual engagement and contact
alignment with #110/#111.
[Native seat and circuitry](board-mockups.md#native-product-placement) · [SLM land pattern](https://suddendocs.samtec.com/prints/slm-d.pdf) · [DWM land pattern](https://suddendocs.samtec.com/prints/dwm-th.pdf)

The model uses a **10 mm Würth `970100244` M2 female/female brass standoff** and
two M2 × 5 button-head screws on both stacks. The modeled Bossard `1726552`
screws [lack small-quantity stock](bom-alternates.md#open-small-quantity-sourcing-checks).
Check a stocked
alternative against the Ø3.5 × 1.3 mm head envelope, thread engagement and tool
access. Verify the clearance to the nearest pot land at any clocking of the
4 mm across-flats body. The screws engage **3.40 mm** per end
through 1.60 mm PCBs. The modeled rear head sits **1.10 mm** laterally from the
ribbon. The front head has **0.70 mm** nominal clearance on both stacks and
takes a straight 1.3 mm hex key. Keep **Ø5.90 mm** all-layer copper clearances
around both Ø2.20 mm unplated holes.
[Standoff drawing](https://www.we-online.com/components/products/datasheet/970100244.pdf) ·
[Button-head screw drawing](https://www.tme.com/Document/39047ca762e4aa9000ec95ec5cd2c564/BN_8699.pdf#page=1)

Confirm the standoff height against the seated connector gap.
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
4. Fit the unpowered rack ribbon. Verify the relaxed route clears the
   rails, solder tails and power ribbon throughout the assembly. Open the stack for
   internal USB plug service.

[Mechanical coordinates](../../hardware/panel/concept/wide-placement/bottom-prog.json) ·
[Editable placement and seating drawing](figures/under-seed-stack.svg) ·
[Figure generator](figures/render-under-seed-stack.py)

## Review and qualification

| Check                      | Current result                                                                                                         | Remaining evidence                                                                                                                                                                                                                                                        |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Front panels               | Both panels share two rows of pots. The display and PROG hardware remain open.                                         | [#107](https://github.com/tahoma/t3k-diy-euro/issues/107) checks 1:1 artwork, knobs, display sightlines, fasteners, adjacent modules and patched access.                                                                                                                  |
| Stock PROG cable           | The sizing path reaches 42.13 mm with the assumed plug and requires 103.5 mm exposed ribbon. Refit the cable and plug. | [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) resolves exact stock part, first flex, free span, bend limit, rear mold, retention and routing around the power ribbon.                                                                                           |
| Three mates                | 22 / 14 / 14 fits nominally, with all 50 electrical contacts preserved. Lower body margins are 0.535 mm nominal.       | [#110](https://github.com/tahoma/t3k-diy-euro/issues/110) selects exact mates, pad order, pin-1 orientation and tolerance envelope. [#111](https://github.com/tahoma/t3k-diy-euro/issues/111) checks insertion, anti-offset fit, solder tails, continuity and board flex. |
| Seed3 and standoff         | At the 10.565 mm seat the USB receptacle reaches Z40.23 mm. The screw needs an orderable substitute.                   | Measure both pin rows, seating force and solder protrusion. Repeat the loose-flange assembly and check M2/tool access in both stacks.                                                                                                                                     |
| Native CAD and fabrication | The three routed products share the mating datums. Both stacks need an exact cable fit.                                | Check the [placement findings](product-placement.md#clearance-review-before-routing) and verify the actual cable and system before board release.                                                                                                                         |

### Retail cable screening

The ChenYang `CMST-CFPCB` shape remains a dimensional reference. Its
published 5, 10 and 20 cm labels lack a free-ribbon datum, and we have
no qualified source. The baseline shape assumes a 20 mm flange-to-flex
distance and a 20 × 6.7 mm flange with 16 mm screw spacing. At the
30 mm end of the estimated boot envelope the boot crosses the proposed
lower turn plane.

The SparkFun `15455` requires different openings and routing because of its 18
mm screw pitch and Ø4.3 mm round jacket. The drawing shows about 32 mm from
flange to first flex and implies about 86 mm free between the two rigid ends.
With the present Seed orientation, even the modeled lower socket seat needs 98.3
mm of exposed flat ribbon. With a modeled 8.6 mm bend radius, the front turn
reaches 44.4 mm from the face. Staying within 39.8 mm with 0.5 mm allowance at
the present flange depth would require a 3.5 mm radius, which the drawing does
not specify. Moving the Seed3 does not affect the front turn. The Adafruit
`6069` has a shorter front mold. Its thread and shoulder require more lower-rail
clearance and its 300 mm cable needs room for the extra length.
[Retail and drawing evidence](retail-sourcing-audit.md#prog-cable-evidence) ·
[PROG fit #21](https://github.com/tahoma/t3k-diy-euro/issues/21)

### Fit limits for the exact retail variants

On the [routed product boards](product-placement.md#mating-and-panel-registration),
the stock single-row Samtec seat puts the USB mating axis at Z38.633 mm.
The Seed's own GCT `USB4110-GF-A` receptacle envelope reaches about Z40.23 mm.
The bare mating plug shell independently reaches at least Z39.83 mm nominal.
The 39.8 mm rigid depth screen therefore requires a lower Seed3 seat or a
different board stack before cable overmold and installation tolerances can
be accommodated. [GCT receptacle drawing](https://gct.co/files/drawings/usb4110.pdf#page=1) ·
[USB-IF plug dimensions](https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019_0.pdf#page=58)

A lower-seat trial uses ten Mill-Max `834-47-004-10-001000` through-hole
sections, five per 20-position row at 2.54 mm pitch. These 3.30 mm
pass-through sockets would keep the 0.64 mm square factory pins intact. Allow
1.17 ±0.08 mm finished holes per the footprint drawing and check the
0.61–1.45 mm modeled pin protrusion beyond the 1.6 mm Processing PCB.
The prototype socket subtotal is $23.60. The current routed footprint and
the BOM still use the Samtec seat. [Drawing](https://www.mill-max.com/sites/default/files/external/catalog/2018-07/029-087.pdf#page=44) ·
[Stocked four-position section](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/834-47-004-10-001000/7364126)

With the 3.30 mm seat, the model moves the USB axis to Z33.423 mm. The
assumed 7 mm centered overmold reaches Z36.92 mm. Recording the rearward
projection from the mating axis directly allows a 5.88 mm maximum at a
0.50 mm design margin. With a 1.50 mm flat ribbon and a 3.50 mm centerline
bend radius, the modeled path needs 98.30 mm of exposed ribbon and the
first flexible point must be no deeper than Z21.92 mm with a 1 mm straight
lead before the bend. These are fit criteria for a sample. Keeping the same
mount and lengthening the upper return accommodates up to 149.83 mm of
free ribbon at the current Seed Y with 0.50 mm allowance to the upper rail.
About 150–152 mm of free ribbon would need a 0.17–2.17 mm down-panel Seed
shift. The actual front flange and cable clearance still set the local
relief sizes. The mating connectors and bottom PROG center can stay put in
this dimensional check.

At the native placement the centered ribbon also overlaps rear `C80` by
about 2.80 mm in plan. A move of its body center from X117.20/Y56.10 to
X120.50/Y57.50 in Processing coordinates leaves 0.50 mm to the modeled
ribbon, 0.50 mm courtyard clearance to U80 and 0.65 mm to J5, before
checking the fitted power ribbon. Move the TP80 pad out of the new C80
courtyard. This is a local placement trial pending the sample. The bare
PCB margin under the ribbon is about 0.87 mm on the straight run. Check
the underside features and assembly motion with the exact parts.

For the selected stock cable, record face-to-first-flex depth, free
length and cross-section, both rigid envelopes and flange pitch. Check
the relaxed cable shape, strain relief and the fit while seating the
loose Seed3. Confirm the exact assembly's CC mapping and operation with
either front plug orientation in the bench sequence below. Verify fit
and supply before releasing the product reliefs under
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21).

## Bench qualification

1. Establish direct-to-Seed3 USB behavior as the control. With the assembly
   unpowered, meter CC1 and CC2 end to end and check isolation between them.
   Verify USB 2.0 data polarity, VBUS, ground, shield continuity, and the
   absence of added CC terminations on the exact sample.
2. Fit the candidate mount and terminated cable. Confirm that mating and
   extracting a front plug loads the flange and faceplate without pulling
   on the Seed3 receptacle.
   Check Seed plug seating with the flange loose and repeatable cable
   placement using the [bench assembly order](#bench-assembly-order).
3. Start USB-only with a protected host supply. Test both front plug
   orientations with ordinary and electronically marked C-to-C host cables,
   then include an A-to-C data cable. Record CC attach, VCONN behavior, VBUS,
   enumeration, and the measured effect of the production-depth route.
4. Use the [product rack-power checks](dev-v1-board-interface.md#product-rack-power-checkout)
   for USB-only, rack-only, both-supplied and all-off states. Check backfeed
   and rail behavior before leaving the assembly connected.
5. Reproduce the direct-to-Seed3 serial, preset upload and software-triggered
   DFU results through mounted PROG. Confirm forced recovery by accessing
   Seed3 BOOT/RESET with the module removed. Record results for each
   stack, extender order code and external cable.

[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) own pre-fabrication fit,
hardware selection and the test procedure. Measure the mounted fit and upload/DFU
workflow in [#107](https://github.com/tahoma/t3k-diy-euro/issues/107). Measure power
coexistence in [#105](https://github.com/tahoma/t3k-diy-euro/issues/105).
