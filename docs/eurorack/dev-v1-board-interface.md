# Shared processing board and v1 I/O interface

This draft defines the board split, connector contacts and trial placement for one Seed3
processing PCB and three interchangeable I/O PCBs. First build Dev v1 as a flat bench
fixture with short keyed harnesses. Mono v1 and Stereo v1 use the same electrical interface in a
stack behind their 6 HP and 8 HP panels. Mate or exchange boards with all power removed, including USB.

Start design work from the [four KiCad projects](../../hardware/eurorack/README.md). The
[frozen Seed3 allocation](decisions/0005-seed3-resource-allocation.md) and
[accepted jack-domain electrical requirements](decisions/0002-electrical-interface-contract.md)
apply across all four projects. Work through [#3](https://github.com/tahoma/t3k-diy-euro/issues/3)
for the bench fixture, [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) for the stack and
[#34](https://github.com/tahoma/t3k-diy-euro/issues/34) for the circuit/interface review.
Connector contacts, board envelopes and power distribution here are proposed.

## Board ownership

| PCB                    | Owns                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ---                    | ---                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Shared processing      | Seed3 socketing, core decoupling and VIN service access, codec and ADC connections, the reference-side ID pull-up, and Seed-side receiver bias or protection. Hosts the DNP MIDI RX logic header and BOOT/RESET service access. The Seed3 onboard USB-C remains the USB device port.                                                                                                                                                                        |
| All three I/O boards   | Own external-facing circuits. Put audio jack normaling, attenuation/protection and output gain/drivers here, along with parameter pot/CV selection and conditioning, PRESET CV conditioning and insertion sensing, bypass gate conditioning/normaling, encoder, display, FX LED drivers, and the ID coding resistor. Put rail entry, protection and local I/O rail generation here. Export conditioned audio/control and regulated core power across J1/J2. |
| Dev v1 I/O (ID 0x0)    | Use accessible, current-limited bench power entry, test points, and labeled access to both codec channels, CV/pot replacement, PRESET insertion, bypass and display/encoder signals. Provide isolation or depopulation options so stages can be brought up one at a time. Mount beside the processor, with cable egress and scope access. Profile capabilities are unqualified.                                                                             |
| Mono v1 I/O (ID 0x1)   | Fit the 6 HP mono controls and one set of audio, bypass and FX circuits. Give the unused right codec input a quiet, codec-compatible state. Leave its output unloaded and right FX output open, and keep unused right bypass/sense inputs at reviewed defaults. Keep the right contacts assigned to the right path for interchangeability.                                                                                                                  |
| Stereo v1 I/O (ID 0x2) | Fit the 8 HP stereo controls with two audio paths, bypass gate/toggle pairs and FX indicators. Implement LEFT/MONO normaling when RIGHT is unpatched. The six parameter settings and PRESET selection are shared.                                                                                                                                                                                                                                           |

For the final Mono and Stereo assemblies, prefer parts soldered directly to a PCB and
through-hole controls suited to hand assembly. Use panel hardware and standoffs to transfer
insertion and push loads. Where a cable is needed, prefer a preterminated plug-in assembly.
See the [front-panel assembly preference](requirements.md#accepted-requirements) and the
[fixed-position encoder study](front-panel-sketch.md#fixed-position-encoder-study).

The I/O board owns the entire raw-to-conditioned transfer. Rack-level CV, gate and audio never
reach the Seed3 contacts. Preserve the signed EQ mapping across both the pot and jack source, and
the six ADC scan indices independently of physical order. The effective bypass pins carry the
post-normaling command. Apply toggle debounce upstream so it cannot swallow short external gates.
PRESET jack presence is a separate digital signal that must detect a patched 0 V. The other eight
presence contacts are routed reserves, with no v1 sensing dependency. A low from an unequipped
front end conveys no patch-state information.

The [Daisy Pod push-encoder circuit](hardware-compatibility.md#daisy-pod-push-encoder-reference)
is a candidate for the PRESET A/B/push inputs on J1. Dev v1 can test the contacts and debounce
over its bench harness before selecting the product parts and pull-ups.

### Power, service and reference

- Generate the proposed nominal +5 V **CORE_VIN** on the I/O PCB and qualify the full voltage window
  at Seed3 VIN (H39), including current, contact drop, USB and partial-power cases in
  [#14](https://github.com/tahoma/t3k-diy-euro/issues/14).
  In the product, the I/O board accepts rack ±12 V. Each I/O PCB supplies its own local analog
  and digital loads, including display, LEDs and logic. Rack rails and 3.3 V supply rails do not
  cross J1/J2. Seed3 H21/H38 are analog/digital **outputs**, with no external regulator driving them.
  Any independent bench VIN source requires a reviewed disconnect or isolation from I/O-sourced VIN.
- The 3.3 V logic interface uses DGND. Qualify reset defaults, inactive drive, and injection with
  either board unpowered. Allocate one set of I²C pull-ups after choosing the display and its
  power sequencing in [#19](https://github.com/tahoma/t3k-diy-euro/issues/19). Check bus loading,
  timing and display-related audio noise over the actual interconnect.
- Codec audio and ADC signals use AGND. The core biases FRONTEND_ID_ADC from its qualified ADC
  reference. Each I/O board returns its coding resistor via J2.20, a quiet AGND contact alongside
  the sense contact. An open connection must continue to resolve to the guarded invalid-high region.
  Verify return drop, ADC loading and settling against [the permanent ID bands](frontend-identification.md).
  Repeated return contacts are the respective AGND/DGND nets. Their connection, current paths and
  any shielding are layout/power decisions, including when both boards and USB are attached.
- Use a separate short shielded extender from the panel USB-C inlet straight to the Seed3 USB-C
  port. The [PCB-mounted inlet option](front-panel-z-stackup.md#pcb-mounted-usb-c-inlet-option)
  uses a short dedicated harness as the first trial. J1 still has no assigned USB contacts.
  [#21](https://github.com/tahoma/t3k-diy-euro/issues/21) verifies orientation, CC/data,
  VBUS/backfeed, shielding and routine updates. Keep rear access to BOOT/RESET for forced recovery.
  [#80](https://github.com/tahoma/t3k-diy-euro/issues/80) can qualify the received Seed3 standalone
  before attaching Dev v1. Verify the connected USB-only, rack-only, both-supplied and off states
  before treating the assembled circuit as qualified.
- Keep the separate processor-local DNP MIDI logic header with pin 1 `DGND`, pin 2
  `MIDI_RX_EXP` (D14/H15) and pin 3 `+3V3_EXP` (10 mA allocation subject to #14).
  [#55](https://github.com/tahoma/t3k-diy-euro/issues/55) owns its part, conditioning and keepout.
  The four generic SPI-capable spares cross
  J1 with nearby DGND and no add-on supply assignment. SD, Select Bus and rack bus CV/gate have no
  allocated contacts.

## Draft numbered pinout

34 signals cross the interface. J1 adds two VIN and six DGND contacts. J2 adds eight AGND contacts.
`Hn` is a physical Seed3 header contact. `I/O → core` means the fitted I/O board drives the signal.
The three front ends reuse each contact number. Reserved and right-channel contacts retain their
roles on boards where the hardware is unpopulated.

### J1, upper connector, 2 × 15 at 1.27 mm

Logic signals are in the 3.3 V domain and reference DGND. Pair the two VIN contacts with the nearby
power returns. The selected connector and harness must be rated with margin for startup and
continuous current. Parallel contact count alone does not establish that rating.

|   J1 | Net                   | Direction / use                   | Seed3     |
| ---: | ---                   | ---                               | ---       |
|    1 | DGND                  | Power return                      | H40       |
|    2 | CORE_VIN              | I/O → core                        | H39 VIN   |
|    3 | DGND                  | Power return                      | H40       |
|    4 | CORE_VIN              | I/O → core                        | H39 VIN   |
|    5 | DGND                  | Logic return                      | H40       |
|    6 | DISPLAY_SCL           | Bidirectional, open-drain         | H12 / D11 |
|    7 | DISPLAY_SDA           | Bidirectional, open-drain         | H13 / D12 |
|    8 | DGND                  | Logic return                      | H40       |
|    9 | PRESET_ENCODER_A      | I/O → core                        | H4 / D3   |
|   10 | PRESET_ENCODER_B      | I/O → core                        | H5 / D4   |
|   11 | PRESET_ENCODER_PUSH   | I/O → core                        | H6 / D5   |
|   12 | CV_PRESET_PRESENT     | I/O → core, required              | H33 / D26 |
|   13 | DGND                  | Logic return                      | H40       |
|   14 | BYPASS_EFFECTIVE_L    | I/O → core                        | H30 / D23 |
|   15 | BYPASS_EFFECTIVE_R    | I/O → core                        | H31 / D24 |
|   16 | PROCESS_LED_L         | Core → I/O                        | H35 / D28 |
|   17 | PROCESS_LED_R         | Core → I/O                        | H34 / D27 |
|   18 | CV_INPUT_GAIN_PRESENT | I/O → core, reserved              | H1 / D0   |
|   19 | CV_OUTPUT_PRESENT     | I/O → core, reserved              | H8 / D7   |
|   20 | CV_BASS_PRESENT       | I/O → core, reserved              | H9 / D8   |
|   21 | CV_MID_PRESENT        | I/O → core, reserved              | H10 / D9  |
|   22 | CV_TREBLE_PRESENT     | I/O → core, reserved              | H11 / D10 |
|   23 | CV_NOISE_GATE_PRESENT | I/O → core, reserved              | H14 / D13 |
|   24 | BYPASS_GATE_PRESENT_L | I/O → core, reserved              | H36 / D29 |
|   25 | BYPASS_GATE_PRESENT_R | I/O → core, reserved              | H37 / D30 |
|   26 | DGND                  | Expansion return                  | H40       |
|   27 | EXP_GPIO_D1           | Spare, preferred SPI3 MISO        | H2 / D1   |
|   28 | EXP_GPIO_D2           | Spare, preferred SPI3 SCLK        | H3 / D2   |
|   29 | EXP_GPIO_D6           | Spare, preferred SPI3 MOSI        | H7 / D6   |
|   30 | EXP_GPIO_D25          | Spare, preferred SPI3 software CS | H32 / D25 |

### J2, lower connector, 2 × 10 at 1.27 mm

Audio contacts use the codec-domain swing and bias. ADC contacts use the qualified unipolar Seed3
ADC range, bounded by its local reference. [#15](https://github.com/tahoma/t3k-diy-euro/issues/15),
[#17](https://github.com/tahoma/t3k-diy-euro/issues/17) and
[#24](https://github.com/tahoma/t3k-diy-euro/issues/24) establish actual voltage limits, bias, source
and load impedances, and powered/unpowered tolerance. Retain adjacent AGND paths. Verify clean audio,
channel isolation, preset CV acquisition and ID margins with the actual cable or mating connector.

|   J2 | Net                    | Direction / use                    | Seed3                    |
| ---: | ---                    | ---                                | ---                      |
|    1 | AGND                   | Audio input L return               | H20                      |
|    2 | SEED_AUDIO_IN_L        | I/O → core                         | H16                      |
|    3 | SEED_AUDIO_IN_R        | I/O → core                         | H17                      |
|    4 | AGND                   | Audio input R return               | H20                      |
|    5 | AGND                   | Audio output L return              | H20                      |
|    6 | SEED_AUDIO_OUT_L       | Core → I/O                         | H18                      |
|    7 | SEED_AUDIO_OUT_R       | Core → I/O                         | H19                      |
|    8 | AGND                   | Audio output R return              | H20                      |
|    9 | CONTROL_INPUT_GAIN_ADC | I/O → core                         | H22 / D15 / A0 / index 0 |
|   10 | CONTROL_OUTPUT_ADC     | I/O → core                         | H23 / D16 / A1 / index 1 |
|   11 | AGND                   | ADC return                         | H20                      |
|   12 | CONTROL_BASS_ADC       | I/O → core                         | H24 / D17 / A2 / index 2 |
|   13 | CONTROL_MID_ADC        | I/O → core                         | H25 / D18 / A3 / index 3 |
|   14 | CONTROL_TREBLE_ADC     | I/O → core                         | H26 / D19 / A4 / index 4 |
|   15 | AGND                   | ADC return                         | H20                      |
|   16 | CONTROL_NOISE_GATE_ADC | I/O → core                         | H27 / D20 / A5 / index 5 |
|   17 | CONTROL_PRESET_ADC     | I/O → core                         | H28 / D21 / A6 / index 6 |
|   18 | AGND                   | PRESET ADC return                  | H20                      |
|   19 | FRONTEND_ID_ADC        | Core-biased sense, resistor on I/O | H29 / D22 / A7 / index 7 |
|   20 | AGND                   | ID coding resistor return          | H20                      |

### Numbering and mating

In the panel-aligned projection as viewed from the **processor-side mating face**, the odd row
is nearest its respective panel edge. J1 has pin 1 at upper left. J2 is rotated 180° relative
to J1 and has pin 1 at lower right. Derive pad mapping from the exact footprint drawings before
capture. The view below runs from panel left to right on both connectors.

~~~text
             TOP EDGE
J1 odd     1   3   5  …  29
J1 even    2   4   6  …  30

J2 even   20  18  …   4   2
J2 odd    19  17  …   3   1
            BOTTOM EDGE
~~~

Wire `J1.n → J1.n` and `J2.n → J2.n`. Mirror the opposite face as required by the mating or
harness drawing. Use shrouded, polarized pairs, distinct lengths, pin-1 silk and cable labels.
Check pad-to-pin continuity and demonstrate resistance to reversed, offset and wrong-header mating
before applying power. The [Samtec SHF header](https://suddendocs.samtec.com/catalog_english/shf.pdf)
and [FFSD cable](https://suddendocs.samtec.com/catalog_english/ffsd.pdf) drawings illustrate the
1.27 mm bench form factor. The SHF body lengths from the drawing are 25.40 mm for J1 and
19.05 mm for J2. This header mates the FFSD without the factory strain-relief option. Secure
the harness to the fixture and specify its keying, cable exit and wire map with exact parts.
Product connector choice is open.

## Placement and spacing study

### Centered connector baseline

[Earlier connector and processor envelope study](figures/interboard-envelope-study.png) ·
[Editable drawing](figures/interboard-envelope-study.svg)

Panel coordinates follow the [working front-panel study](front-panel-sketch.md), measured in mm
from the upper-left corner. Trial processor outline is **28.0 × 113.0 mm**, centered horizontally
on each panel with its top at panel y = 8.0 and bottom at y = 121.0. This leaves 1.09 mm per side
to the nominal 6 HP panel edges and 6.17 mm to the 8 HP edges. Neither figure is an assembled
tolerance allowance.

| Item       | PCB-local center (x, y) | Panel y | Row pitch and long span                      | Trial projected area |
| ---        |                    ---: |    ---: | ---                                          | ---                  |
| J1, top    |             (14.0, 5.0) |    13.0 | 1.27 mm pitch, 17.78 mm between end contacts | 27.0 × 8.0 mm        |
| J2, bottom |           (14.0, 108.0) |   116.0 | 1.27 mm pitch, 11.43 mm between end contacts | 20.5 × 8.0 mm        |

**There are 103.0 mm between connector centers**, with both axes horizontal. In this earlier centered
stack trial, panel x = 15.09 mm on Mono and x = 20.17 mm on Stereo for both connectors. The
trial projected areas include the connector body and working room at the footprint. Cable bend,
standoffs and latch/finger access require additional clearance. For Dev v1, use the same pinout
on a flat, side-by-side fixture and place the mating ends independently for probe and cable
access. Use the shortest practical harness and record the tested length and topology.

The [Stereo selector stack-up check](stereo-preset-stackup.md#j1-in-the-panel-plane)
compares the current encoder pad projection with this centered J1 trial. Use the same final center
on both mates.

The centered baseline zones clear the illustrative rack rail bands at y = 0–6 and 122.5–128.5 mm.
On both panels, J1 overlaps the rear display and vertical USB-C envelopes in projection.
Both USB-C inlets are 4.84 mm from the right edge in the
[working panel study](front-panel-sketch.md). The provisional USB-C rear body extends
3.16 mm past the right edge on both panels, and intersects the Mono display rear body
by 3.16 × 10.00 mm. Check a compact or asymmetric right-angle receptacle, actual display
housing, inward cable bend, plug insertion path and J1 mating clearance in #20 and #21.

J2 overlaps all three bottom-row jack envelopes on Mono, including `SELECT.CV`, and the
two inner audio jack envelopes on Stereo. The outer Stereo audio jack envelopes have
about 0.25 mm plan-view clearance to J2.

Use the [front-panel Z check](front-panel-z-stackup.md) to set the separate faceplate-to-I/O
spacing from the actual controls and mounting hardware.

Start with connector bodies on the inward PCB faces, controls to the panel side and Seed3
facing outward. Sketch the 18 × 51 mm Seed3 body with its long axis vertical and reserve more
room for sockets and USB plug travel. See the [Seed3 dimension drawing, p. 8](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf).
Include through-hole leads, board thickness, connector tails and insulation
when checking those projections in depth. Try a **10 mm nominal gap between facing PCB surfaces**
in the first CAD mock-up. Derive production spacing from the selected mated pair and actual
standoffs. [#20](https://github.com/tahoma/t3k-diy-euro/issues/20) and
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35) must check the selected rear body depths,
rack rails, mounting hardware, plug bend/extraction, mating access, encoder push load and
width/depth in both panels. Standoffs should support assembly loads independently of contacts.
[#81](https://github.com/tahoma/t3k-diy-euro/issues/81) covers assembled carrier continuity,
reference/ID, sensing and timing. Dimensions here are layout inputs and remain subject to
that clearance review and hardware evidence.

### Compact product J1 and USB relief trial

The [USB-C and J1 stack study](front-panel-z-stackup.md#usb-c-and-j1-3d-stack-trial) keeps
the panel jack centers at (25.34, 12.25) mm on Mono and (35.50, 12.25) mm on Stereo. The
ADT-Link UT2H-UT4F sleeve clears the display rear envelope in plan and crosses the old
centered J1 reservation and board slabs in depth. For the product trial, use a more compact
J1 and a relief at the upper right of both boards.

| Item                    | Product trial                                                                                                                                                                                                                                                                          |
| ---                     | ---                                                                                                                                                                                                                                                                                    |
| J1 candidate            | Samtec `ERM5-020-05.0-L-DV-K-TR` and `ERF5-020-05.0-L-DV-K-TR`. The [manufacturer pairing](https://www.samtec.com/products/erm5?technicalDetailsblock=true) specifies 40 positions, 0.50 mm pitch and 10.00 mm nominal stack height. The modeled mating envelope is 19 × 8 mm in plan. |
| J1 location             | Processor-local (10.50, 5.00) mm on both product builds. Panel x is 11.59 mm on Mono and 16.67 mm on Stereo at y=13.00 mm. J1 and J2 stay 103 mm apart along panel y.                                                                                                                  |
| USB board passage       | Allow 5.00 × 11.50 mm for the sleeve, with y=6.50–18.00 mm on both panels, x=22.84–27.84 mm on Mono and x=33.00–38.00 mm on Stereo. Open the I/O cutout from the passage to the right board edge.                                                                                      |
| Shared processor relief | Open the upper-right corner from processor-local x=21.75 mm to the right edge, through y=0–10.00 mm. This clears the USB passage with the existing common centered processor position on both variants.                                                                                |
| J1-to-USB passage       | 1.75 mm plan gap on Mono and 6.83 mm on Stereo at those trial positions.                                                                                                                                                                                                               |

Keep the Dev v1 SHF/FFSD 1.27 mm bench harness and the 30 logical J1 contacts above. Map those
assignments to the 40 physical contacts after choosing the exact product pair and checking
the two mating orientations. Use an adapter to mate the Dev v1 harness to a populated compact
product J1. Leave ten positions unassigned in the trial. Review polarization,
wrong-mate prevention, standoffs, footprint assembly, contact-current derating and rail drop.
Choose a J2 pair that matches the final mated height. The
[full USB-C routing trial](front-panel-z-stackup.md#full-usb-c-route-and-retainer) places
the Seed3 USB mouth at processor-local x=10.50 mm, panel y=42.00 mm, pointing toward the
panel top. It uses an 8.50 mm socket seating budget and a rearward exit from the right-angle plug.
Check the depth against the target case and power connection before fixing Seed placement. Confirm the physical display tails,
carrier, Seed3, regulator, strain relief and cable service path with the selected parts under
[#20](https://github.com/tahoma/t3k-diy-euro/issues/20),
[#21](https://github.com/tahoma/t3k-diy-euro/issues/21) and
[#35](https://github.com/tahoma/t3k-diy-euro/issues/35). The diagram shows the product
envelopes at nominal dimensions. [3D stack drawing](figures/usb-c-j1-stack.svg)
