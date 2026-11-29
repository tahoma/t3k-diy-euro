# Stereo selector and J1 stack-up check

[#20](https://github.com/tahoma/t3k-diy-euro/issues/20) uses Same Sky
`ACZ11BR1E-15FD1-20C` as the provisional `SELECT` encoder for Mono and Stereo.
The Stereo shaft center is **(26.89, 26.90) mm** from the upper-left panel corner.
This drawing check for the mechanical mock-up uses the
[front-panel models](front-panel-sketch.md) and the [trial board stack](dev-v1-board-interface.md#placement-and-spacing-study).

The [all-component Z check](front-panel-z-stackup.md) compares this shoulder-seated encoder
trial with the taller pot and jack examples before choosing a common faceplate-to-I/O plane.

## J1 in the panel plane

![Earlier Stereo PRESET and projected J1 clearance study](figures/stereo-preset-j1-clearance.png)

The figure shows the original 7.0 mm setback used before the illustrated panel rearrangement.

Orient the ACZ11 with the shorter D/E push-switch row toward the top. The
[encoder drawing, sheet 4](https://www.sameskydevices.com/product/resource/acz11.pdf#page=4)
puts that row 7.0 mm from the shaft and 5.0 mm between the two pins. In the current sketch
their centers are (24.39, 19.90) and (29.39, 19.90) mm. With Ø1.2 mm drills and 0.30 mm
radial copper, both pads reach up to y=19.00 mm. The body reaches y=19.65 mm before tolerance.

| J1 trial center on panel (x, y), mm         | Lower edge of 27 × 8 mm reservation | Gap to nearest switch pad |
| ---                                         | ---                                 | ---                       |
| (20.17, 13.0)                               | y=17.0 mm                           | 2.00 mm                   |
| (20.17, 12.0), earlier railward alternative | y=16.0 mm                           | 3.00 mm                   |

The earlier (32.59, 25.0) mm shaft trial had 0.10 mm to the closest pad at J1 y=13.0.
The current selector location gives more room at the switch pads. Both J1 trial locations
still project over the display and the vertical USB-C inlet. The right-edge inlet at
(35.50, 12.25) mm has a provisional rear body that extends 3.16 mm past the panel
edge. In #20/#21, check a compact or asymmetric right-angle receptacle, the installed
connector and display depths, and the inward USB cable bend and extraction path.
Use the 103.0 mm source spacing for the current J1/J2 trial. The earlier railward
alternative would put J1 at processor-local (14.0, 4.0) mm and change the J1/J2
spacing to 104.0 mm. Its reservation would reach the processor top edge at panel y=8.0,
2.0 mm below the illustrative rail band. The cabled Dev fixture can place J1 independently.

## Rear clearance and board faces

The encoder drawing puts the bushing shoulder 6.5 mm ahead of its I/O mounting face.
With the shoulder seated against the back of a 1.6 mm trial faceplate, the I/O mounting
face is 8.1 mm behind the visible panel. A 1.6 mm trial I/O PCB puts its inward face at
9.7 mm and the shared processor's inward face at 19.7 mm for the 10 mm trial gap.
The ~4.0 mm encoder pins can project ~2.4 mm into that gap before trimming and solder
allowance, leaving ~7.6 mm to the bare opposing board. Measure the finished pins and solder joints against the actual mate and any
nearby support hardware. Set the panel-to-board support height from the real controls
so tightening the encoder nut does not bend the I/O board or load its solder joints.

The [Samtec SHF through-hole drawing](https://suddendocs.samtec.com/prints/shf-1xx-01-x-d-xx-xx-xx-mkt.pdf#page=1)
gives a 5.59 mm transverse body and 5.33 mm height. Its bare body would end at about
y=15.80 mm if its body were centered on y=13.0. Depending on orientation, the key lip
can reach about y=16.05 mm. Two opposed SHF through-hole bodies alone occupy
10.66 mm, before FFSD plugs and cable bend. Use SHF/FFSD on the flat bench fixture.
The product stack still needs a mating pair whose actual mating height sets the
standoffs, and whose bodies, leads and extraction path fit at both J1 and J2.

## Front-side knob travel

Use the encoder's bushing shoulder as zero, positive toward the user's hand. The
encoder has a 5.0 mm M7 × 0.75 bushing, a 15.0 mm released shaft tip, an 8.0 mm D-flat
and a 0.5 mm nominal push stroke. Budget 0.8 mm for the first mock-up. That is a trial
allowance based on the drawing's general dimension tolerance. Measure actual stroke.

Use 1.6 mm FR-4 for the first faceplate trial and target 1.5 mm black anodized aluminum
for a metal faceplate. With a 0.5 mm washer and 2.0 mm nut **assumed for trial**, those
plates leave 0.9 and 1.0 mm of bushing above the nut in this shoulder-seated 5 mm-bushing
study. A 2.0 mm plate would leave 0.5 mm. Same Sky names the
replacement nut and washer but does not dimension them on the encoder drawing.
Verify the actual nut, washer, thread engagement and shoulder seating.

The [Same Sky SPK-023A drawing](https://www.sameskydevices.com/product/resource/spk-023a.pdf)
gives an unmarked 10.8 × 13 mm push-on D-shaft knob with 9.9 mm nominal socket depth,
and a Ø7.6 × 2.9 mm recess at the skirt. The knob clears the Stereo right panel edge
by 8.05 mm nominal at the current center. It is a
[quantity-one mock-up part](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/SPK-023A/26004449).
The drawing qualifies retention tests with a narrower shaft tolerance than the
encoder's full tolerance. Verify the fit and the grip at the proposed insertion.

| Knob insertion from shaft tip            | Rest skirt above shoulder | Skirt after 0.8 mm push | Nominal skirt clearance above bushing after press |
| ---                                      |                      ---: |                    ---: |                                              ---: |
| 9.9 mm, seated to socket depth           |                    5.1 mm |                  4.3 mm |             −0.7 mm without relying on the relief |
| 8.0–8.5 mm, controlled mock-up insertion |                7.0–6.5 mm |              6.2–5.7 mm |                                        1.2–0.7 mm |

At full insertion, the skirt-to-nut clearance after the trial push is nominally
+0.2 mm with the FR-4 trial and +0.3 mm with 1.5 mm aluminum before tolerances. The recess
can surround a bushing in nominal geometry, but the nut can stop the skirt. For the
mock-up, set the measured insertion to 8.0–8.5 mm with a removable depth gauge or stop.
This nominally leaves about 5.1–5.6 mm of D-flat contact past the recess and places
the front of the knob about 17.9–18.4 mm ahead of the 1.6 mm faceplate at rest.
Check the assembled rest skirt has at least 1.3 mm over the highest fixed obstruction
as a trial target (0.8 mm assumed stroke and 0.5 mm clearance). Verify switch closure,
release and free rotation with the knob fitted. Check that repeated pushes and pulls
do not move the knob on the shaft, and that the feel and projection work with adjacent
modules. A production attachment needs to hold the measured insertion repeatably.

Record representative samples, panel/nut dimensions, pressed skirt clearance and any
contact in the mated J1 assembly in #20. [#35](https://github.com/tahoma/t3k-diy-euro/issues/35)
carries the checks into final PCB placement.
