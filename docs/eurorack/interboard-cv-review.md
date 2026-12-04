# J1/J2 review for the two-board CV layout

The compact layout can keep the existing **30-contact J1 and 20-contact
J2**, with one selected analog signal per parameter. Use the contact
assignments below as the next schematic trial for Processing, Mono,
Stereo and Dev v2. The trial changes the electrical domain of the
six ordinary CV contacts and puts the final SEL.CV protection on
Processing. It needs a capture and placement pass before the
[numbered interface](dev-v1-board-interface.md#draft-numbered-pinout)
can be frozen. [#16 CV integration](https://github.com/tahoma/t3k-diy-euro/issues/16) ·
[#34 schematic review](https://github.com/tahoma/t3k-diy-euro/issues/34) ·
[#35 placement](https://github.com/tahoma/t3k-diy-euro/issues/35)

## Contact assignments and current capture

Keep J1's three supplies, five DGND returns and 22 signal positions.
J2 keeps eight AGND returns, four audio contacts, seven control contacts
and panel ID. All 50 positions have assignments. Mono grounds J2.3 at
its I/O board and leaves right audio out, right bypass and right FX open.
Retain every CV and bypass presence route, J1.27 MIDI receive, J1.29 MIDI plug detect,
and J1.30/D25 continuity for Processor ID. J1.28/D2 remains generic GPIO and J1.6/.7 I²C
serve the display and future expansion. [MIDI reservation](decisions/0004-midi-expansion-reservation.md)

| Contact | Trial net across the mate | Supply and receiver boundary                               | Seed endpoint           |
| ------- | ------------------------- | ---------------------------------------------------------- | ----------------------- |
| J2.9    | `CONTROL_INPUT_GAIN_ATT`  | Selected attenuated GAIN to Processing receiver            | H22 / A0 / ADC 0        |
| J2.10   | `CONTROL_OUTPUT_ATT`      | Selected attenuated VOL to Processing receiver             | H23 / A1 / ADC 1        |
| J2.12   | `CONTROL_BASS_ATT`        | Selected attenuated LOW to Processing receiver             | H24 / A2 / ADC 2        |
| J2.13   | `CONTROL_MID_ATT`         | Selected attenuated MID to Processing receiver             | H25 / A3 / ADC 3        |
| J2.14   | `CONTROL_TREBLE_ATT`      | Selected attenuated HIGH to Processing receiver            | H26 / A4 / ADC 4        |
| J2.16   | `CONTROL_NOISE_GATE_ATT`  | Selected attenuated THRSH to Processing receiver           | H27 / A5 / ADC 5        |
| J2.17   | `SEL_CV_BUFFERED`         | Low-impedance I/O buffer output to Processing ADC guard    | H28 / A6 / ADC 6        |
| J1.12   | `SEL_CV_PRESENT_PANEL`    | Qualified active-HIGH logic to H38-powered core receiver   | H33 / D26, active HIGH  |

The four mated schematics use the same signal and return assignments.
The two product I/O boards leave the optional MIDI contacts locally open.
Keep each ADC pin's net name separate from the connector net. Dev v1 can
exercise the corresponding circuits with its local isolation links. See the
[native routing proof](two-board-cv-feasibility.md#native-kicad-proof-of-concept)
for the remaining layout connections.

## Six ordinary CV links

```mermaid
flowchart LR
  subgraph IO[I/O board]
    Pot[Buffered pot] --> Limit[2.2 kΩ overlap limiter]
    Limit --> Jack[Switched jack normal]
    Jack --> Divider[86.6 kΩ series / 20 kΩ to AGND]
  end
  Divider --> J2[J2 attenuated CV]
  subgraph Core[Processing]
    Input[Input PhotoMOS] --> Amp[Gain and offset]
    Amp --> Output[Filter and output PhotoMOS]
    Output --> Guard[Limiter and default-on ADC shunt]
    Guard --> ADC[Seed3 ADC]
  end
  J2 --> Input
```

The mechanical jack selects the pot or the patch. Both PhotoMOS contacts
stay on Processing and isolate the conditioner during invalid supply
states. The 47 kΩ drain, reference summing, gain, filter and final ADC
limiting are also local to Processing. With the input contact open,
the I/O divider sets `VATT = VTIP × 20 / (86.6 + 20)` and presents
about 16.25 kΩ Thevenin resistance. Closing the contact adds the drain
and bias network. Nominal powered jack loading is about 99.68 kΩ and
the closed-link Thevenin resistance at J2 is about 11.36 kΩ. The table
uses voltage applied at the jack tip and nominal components.

| Jack tip | J2, contact open | J2, contact closed, 2.5 V reference valid  |
| -------: | ---------------: | -----------------------------------------: |
| −15 V    | −2.814 V         | −1.821 V                                   |
| −5 V     | −0.938 V         | −0.509 V                                   |
| 0 V      | 0.000 V          | +0.147 V                                   |
| +5 V     | +0.938 V         | +0.803 V                                   |
| +15 V    | +2.814 V         | +2.115 V                                   |

The negative connector swing at normal −5 V EQ requires the
Processing receiver ahead of the Seed ADC. Capture both sides of
the same interface together before releasing the first mated build.
[STM32H750 electrical limits](https://www.st.com/resource/en/datasheet/stm32h750vb.pdf)

The powered test is favorable, and supply transitions still need work.
An independent ngspice-47 comparison inserted an illustrative 50 mΩ
series contact and 100 pF shunt from the Processing side of the connector
to AGND at `ATT` in the
[parameter model](../../hardware/eurorack/dev-v1-io/cv-input-prototype/parameter/parameter-cell-through-hole.cir).
With a 1 kΩ source, modeled ADC endpoint changes stayed within 2 µV and
GAIN step settling moved from 138.3 to 139.4 µs. The deck predicts 42 mV
above the falling Seed rail for a 50 µs ramp and 2.485 V for a 0.5 µs
ramp with the same imposed shunt delay. It uses ideal devices and does
not qualify connector parasitics, clamp timing or ADC sampling.

- With the relay still closed and the 2.5 V reference gone, a −15 V tip
  gives about −0.949 V at the amplifier's noninverting input in the
  unloaded nominal model. With the contact already open and the
  reference still up, the same pin can sit at about +1.53 V with its
  2.8 V supply off. Qualify the reference against its amplifier rail
  and gate the relays and default-on ADC shunts independently. Use
  measured or worst-case device and rail timing for the design check.
  The AQW212EHAX has a 1 ms maximum turn-off delay. [MCP6022](https://ww1.microchip.com/downloads/en/DeviceDoc/20001685E.pdf) ·
  [AQW212EHAX](https://na.industrial.panasonic.com/products/relays-contactors/semiconductor-relays/lineup/photomos-relays/series/12512/model/12520)
- The 0603 2.2 kΩ overlap limiters see a nominal upper estimate of
  9.14 mA and 184 mW if the jack normal bridges a +5.11 V pot and a
  −15 V patch. This assumes zero source impedance. Select the resistor
  for actual insertion pulse energy and repetition. Review a sustained
  overlap separately. The 0.33 W Panasonic ERJPA3F2201V is a 0603
  candidate available as cut tape. Verify its permitted landing,
  temperature derating and behavior on the compact PCB before selection.
  [Panasonic part data](https://industrial.panasonic.com/ww/products/pt/small-and-high-power-chip-resistors/models/ERJPA3F2201V) ·
  [Cut-tape listing](https://www.digikey.com/en/products/detail/panasonic-electronic-components/ERJ-PA3F2201V/5035889)
- Use J2 AGND returns for the divider, pot references and ADC path, and
  preserve the single AGND/DGND bond on Processing. Keep display and
  FX switching current on J1 DGND. A nominal 1 mV I/O AGND shift gives
  about 2.5 mV at the GAIN ADC and 1.25 mV at an EQ ADC if the source
  and divider reference the I/O return. Review the routed return paths
  and measure this with audio, display and controls running together.

## SEL.CV and power

Use J1.5 `CTRL_5V` to make the quiet 3.0 V SEL.CV supply and its own
2.5 V reference on the I/O board. Keep the guard, high-impedance summing
node and jack-normal detector local. Keep the ordinary 2.8 V rail and
its reference on Processing. J1 exports neither the analog H21 nor
the digital H38 3.3 V rails. The three existing supply contacts carry
the new loads. Budget CV relay current, local references, right audio
where fitted, display/FX activity, connector drop and rail turn-on under
[#14](https://github.com/tahoma/t3k-diy-euro/issues/14).

Send only the positive-slope, low-impedance SEL.CV output across J2.17
with the quiet J2.18 return. Put the output isolation, limiter, pulldown,
filter and fast-acting default-on shunt beside A6. Include the series
limiter, pulldown and connector return offset in the SEL.CV calibration.
At nominal 0.5 V/V before the ADC load, 1 mV of differential return error
is about 2 mV input-referred. Allocate measured residual within the
[selector error budget](preset-capacity-and-selection.md#address-margin).
Qualify the J1.12
logic drive with the local panel supplies and keep the core receiver
default LOW. Gate availability on the relevant rail and reference
validity so D26 cannot claim a CV request from an invalid A6 path.
The `SN74LVC1G17DBVR` powered by H38 is a Schmitt receiver candidate
with specified power-off leakage at zero VCC. Review transition
behavior and output contention separately. Isolate D26 and the other
repurposed pedal LED pins when using the stock pedal firmware.
[Selector fixture](protected-cv-prototypes.md#bench-verification) ·
[TI receiver datasheet](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf)

The 247-site packing trial assumed all 42 SEL.CV sites on I/O and all
58 shared support sites on Processing. Move eight reserved SEL output
guard sites (`CVSK01`, `CVSQ01`, `CVSR05`/`06`/`15`/`16`/`17`, `CVSC02`)
toward A6 in the next placement. Move the 3.0 V regulator and decoupling
to I/O and cost the separate local 2.5 V reference, bias, and D26 receiver.
Run placement with the resulting footprints, returns and routing, the
overlap-resistor sizing, and the PROG service envelope. [Placement screen](two-board-cv-feasibility.md)

## Mating and qualification

The 50 same-number pad centers match across each native Processor
mate: Dev v2, Mono and Stereo. In the common frame J1 is at
(106.00, 39.65) mm at 0° and J2 is at (97.25, 49.50) mm at −90°.
An offset can connect +12 V to −12 V or DGND. A 180° J2 reversal can
put rack audio on the ID contact. The through-hole strips and silk
marks offer no positive key by themselves. Check stock asymmetric
guides or standoffs that constrain rotation and tilt before pins touch.
The connector's optional missing pin would consume an assigned contact.

The SLM/DWM STEP files are family envelopes. For the modeled `-01`
DWM lead and a 10.00 mm PCB gap, nominal insertion into the 4.57 mm
SLM body is 2.95 mm, only 0.10 mm below its 3.05 mm published maximum
before stack tolerances. The family catalog specifies lead wave only
for SLM. A DWM `-52` lead and `-205` shoulder has about 2.32 mm
nominal insertion and 0.22 mm of body clearance in that 10 mm gap.
Confirm exact order codes, stock and the solder process before using
that combination. The lead-free SMS double-row socket has the same row
pitch but needs at least 13.59 mm with the minimum 5.08 mm DWM shoulder.
Amphenol Minitek127 lists a through-hole stacking family that spans 10 mm
with 1.27 mm row spacing, which requires new footprints and a new fit
check. Exact small-quantity stacker supply remains open. Evaluate
contact wipe, simultaneous insertion force, plated tails, contact drop
and sample availability before choosing a pair. [Samtec socket catalog](https://suddendocs.samtec.com/catalog_english/slm_th.pdf) ·
[SMS drawing](https://suddendocs.samtec.com/prints/sms-1xx-xx-xx-d-mkt.pdf) ·
[Minitek127 stacking matrix](https://cdn.amphenol-cs.com/media/wysiwyg/files/documentation/customerpresentation/minitek127_productpresentation.pdf#page=16) ·
[Samtec stacker catalog](https://suddendocs.samtec.com/catalog_english/dwm.pdf)

| Owner  | Evidence before moving on                                                                                                               |
| ------ | --------------------------------------------------------------------------------------------------------------------------------------- |
| #15/16 | Capture GAIN and LOW across both sheets and the SEL analog/D26 paths. Use the ±15 V fault, overlap, powered/off and acquisition checks. |
| #34/35 | Compare pin/net lists on all boards, check matching domains, then repack and verify returns, routing, PROG service and stack fit.       |
| #110   | Draw the exact through-hole pair and guide features with tolerance and pin-to-pin continuity checks.                                    |
| #111   | On the passive coupon, verify seating, withdrawal, resistance and offset/reverse/partial-mating prevention before powered use.          |
| #128   | On the mated bench pair, check lost/partial supply, missing mate/return, both shutdown orders and rack-only/USB-only/both/off.          |
| #106   | On assembled product boards, verify six control transfers, SEL.CV ≤4.0 µA, and all 61 addresses from 1 kΩ including patched 0 V.        |

During isolated power-state checks, start with a substitute ADC load and
current-limited sources. Record the pin voltages, rail rise/backfeed and
recovery before connecting the Seed. Mate, unmate and move jumpers with
rack and USB power removed. The physical checks use the existing
post-fabrication issues. [#110 coupon design](https://github.com/tahoma/t3k-diy-euro/issues/110) ·
[#111 coupon checks](https://github.com/tahoma/t3k-diy-euro/issues/111) ·
[#128 powered pair](https://github.com/tahoma/t3k-diy-euro/issues/128) ·
[#106 product circuits](https://github.com/tahoma/t3k-diy-euro/issues/106)
