# T3K Eurorack board previews

## Working product stack

The centered bottom-PROG layout routes the ribbon under Seed3 and uses
the same J1/J2/J3 mates (22/14/14 contacts) on Mono and Stereo. Both use an
inboard M2 standoff at X+6.35 / Y40.90 mm. BYP sits at Y105 mm, between
audio at Y91 mm and PROG at Y118 mm.

![Current 8 HP and 10 HP panels with BYP between audio and PROG](../../hardware/panel/concept/wide-placement/bottom-prog-fronts.png)

![Current Mono and Stereo mechanical envelope isometrics](figures/current-stack-isometric.png)

The isometrics use the working mechanical datums and a provisional cable envelope.
The [dimensioned plan and seating section](figures/under-seed-stack.svg) shows
the plugged-in Seed3 seating motion with the PROG flange loose.
[Editable isometric](figures/current-stack-isometric.svg) ·
[Isometric generator](figures/render-current-stack-isometric.py) ·
[Stack and fit checks](usb-c-adapter.md#shared-mechanical-placement-and-seating)

## Native product placement

![The three native KiCad product floorplans, colored by circuit](figures/product-floorplan.png)

The projected placement groups show the front-panel controls, nearby conditioning
parts, connector bodies, Seed3 sockets and retainer in one coordinate frame. The
Mono and Stereo I/O boards place display and encoder circuitry at the top, CV
parts under their control columns and bypass circuits near the bottom. Processing
puts rack power near J5, left audio near the upper analog mate, and CV receivers
in the remaining area around the two single-row Seed3 socket strips.
[Placement checks and open items](product-placement.md) ·
[Editable floorplan](figures/product-floorplan.svg) ·
[Floorplan generator](figures/render-product-floorplan.py)

The product images use the #35 floorplan with the circuit-local placement
updates below. [#36](https://github.com/tahoma/t3k-diy-euro/issues/36)
routes Processing's protected ±12 V, 5 V regulator, Seed VIN, both Seed 3.3 V
supplies and the 2.8 V receiver rail. In2.Cu carries the supply trunks.
The split In1.Cu ground pours cover about 77.0% of the board area and connect
through NT1 on B.Cu. Small return fills use the available In2.Cu copper around
the supplies. The lower-right DGND fill uses a short B.Cu link past the −12 V
trunk. Both ground nets connect in native DRC. Powered rail drop and ripple
checks remain in [#14](https://github.com/tahoma/t3k-diy-euro/issues/14).

The paired left-audio routes connect J1.2 and J1.6 to the Processing audio stage
and to the Mono jacks. They use F.Cu and avoid Processing's DGND plane boundary.
Mono routes the input and output on opposite sides of the jack field. Its In1.Cu
AGND plane returns both jack sleeves and the unused right-input termination to
J1. AGND lies continuously beneath both audio traces between the terminal
antipads. The In1 plane stays at least 1.00 mm from the Mono PROG notch.
Mono's display, encoder and bypass digital returns use short B.Cu stitches
and a bounded In2.Cu DGND fill. J2.2 (+12 V) and J2.4 (−12 V) feed the CV input
op amps, rail decouplers and TP1/TP2 via In2.Cu trunks with B.Cu escapes.
Refilling after routing the two trunks preserves the return paths and the
In1.Cu analog reference beneath both rack traces. NT1 on Processing remains
the sole AGND–DGND bond. J1.21 now supplies switched 5 V through an In2.Cu
trunk and local outer-layer escapes.

On Processing, all 16 pads of the 2.5 V CV bias net connect to U2902 using F.Cu
and B.Cu with four layer changes. A local AGND stitch supports the layer
transition near the receiver circuits. The short source escape over In1 DGND
has AGND underneath on In2. The gaps in combined AGND coverage are at via
antipads. Check bias settling and noise on hardware.

Processing now connects the AD823 input and output summing and feedback
networks, the input clamps and divider, both codec test points, and Seed3
H16/H18. The summing traces stay on F.Cu. In1.Cu AGND supports the entire
input summing trace, and In2.Cu AGND backs the short overlap with In1.Cu
DGND at the output summing branch. The longer codec runs use both outer
layers and follow the analog return area. Powered audio checks are tracked
in [#105](https://github.com/tahoma/t3k-diy-euro/issues/105).

Stereo now routes both J2 ±12 V supplies to the local CV and right audio
stages, both return networks, the left rack input and output to J1, and the
local right AD823 stage to the right jacks and J1.3/J1.7. Its In1.Cu AGND
plane stays beneath the left rack-level traces between their terminal
antipads. Two short F.Cu DGND links connect the In2.Cu return regions across
the supply trunks. Local right summing segments on B.Cu cross above In2.Cu
DGND with In1.Cu AGND below. Check their noise and stability on hardware
along with the codec paths in [#105](https://github.com/tahoma/t3k-diy-euro/issues/105).

Processing connects Stereo's two codec mates from J1.3 to Seed3 H17 and
from J1.7 to H19. The two outer-layer routes follow the analog reference
area, with five layer transitions and no overlap with adjacent DGND copper.

Protected CV routing starts with GAIN. All 12 local receiver nets connect
J1.9 through U2800/U2801, the filter and the ADC clamp to Seed3 H22. A
shorter C2800.2 AGND stitch frees the PhotoMOS LED escape. The shared
relay and shunt enable nets remain open. The existing placements require
a roughly 42 mm detour on the A-side op-amp reference branch. Review its
noise pickup before applying this routing pattern to the other channels.
[Controls qualification #106](https://github.com/tahoma/t3k-diy-euro/issues/106)

The next pass routes the front-end ID on all three boards. Mono and Stereo
now have their full switched 5 V distribution. Mono closes the raw and
normalled paths on all six parameter inputs and the GAIN, VOL, LOW and HIGH
attenuated links to J1. Stereo closes all six attenuated links, the encoder,
display SCL, preset presence and both FX commands. Stereo's display SDA,
buffered SEL.CV link and right effective bypass still need routing.

Processing routes the filtered encoder outputs to Seed3, the display I²C
pair, both effective bypass signals, both FX commands and the D25
expansion and startup-ID node. It advances the CV receiver and shared
qualification wiring. The low-frequency digital routes and the new
analog segments stay on the outer layers. Several receiver feedback
branches still need closer placement. For example, the HIGH PhotoMOS
output pin U2810.7 is about 72 mm from R2862.1 with the current floorplan.
The panel SEL.CV summing-node parts also need grouping so the high-impedance
node can stay short and guarded. Mono has a separate display fanout and
J2 encoder escape bottleneck.

The routing checkpoint adds local receiver branches and BASS ADC continuity
on Processing. It moves the U2807 feedback resistor R2842 closer to the amp
and routes threshold CV and right bypass presence. Those presence signals use
1.84 mm and 10.52 mm of In2.Cu escapes, respectively. Relay enable,
attenuated VOL and the left bypass switch each gain a branch with a short
In2.Cu escape. The shared shunt-enable wiring closes two more branches.
Its added In2.Cu segments total 19.9 mm and the longest is 6.7 mm.
The J1.1 pad thermal rotates 45° to restore two spokes in both AGND pours.

Processing routes all three encoder signal paths after moving six resistors
toward J2. The R60 encoder A pull-up connects to 3.3 V with 0.200 mm of
drill-to-paste clearance. The two neighboring encoder traces were adjusted
locally. The DNP capacitors stay where they are. The raw A, B and push
routes use 4.02, 12.73 and 4.16 mm of In2.Cu. Their filtered paths use
12.69, 0 and 30.38 mm there. Review the longer escapes and their returns
before fabrication. The right-codec signal traces and their nearest
In1.Cu references stay unchanged. The SEL.CV qualification resistor R1132
moves closer to D1130, closing that control branch.

Mono adds CV and display branches. Pot-bias feedback, display segments A and F,
and the Q1231 base branch use local In2.Cu escapes of about 6.3, 4.3, 4.7 and
4.6 mm. A dedicated return keeps J1.22 DGND linked after the display fanout
changes. Mono’s SEL.CV sum still needs a shorter route and guard review.
Via moves and reroutes clear the paste apertures. Several branches remain
open where the drills need a new escape. The
display segment E resistor R1235 now has 0.387 mm to the nearest plated
drill in the grouped fanout. The display 3.3 V supply
uses a 0.35 mm wide In2.Cu trunk outside the existing digital ground fill.
A short F.Cu rail crossing frees the local Q1232 gate-bias route. The new
2.71 mm B.Cu gate branch has DGND beneath its full run.

Stereo groups its SEL.CV summing parts. The 17.79 mm summing-node tree stays on
B.Cu over AGND without vias. Stereo also advances display, control and analog
wiring, including two pot-wiper connections, encoder B, display reset and
U1104's analog return. The stencil corrections also reopen routes for safer
via escape. The 1.27 mm pitch of the display-side mate leaves too little
clearance between pads for a 0.20 mm trace. Taking the display wires around
the fixed mate requires reflowing the adjacent pot-signal routes.
Stereo now connects switched 5 V and its previously separate digital ground
regions. The regulated trunk uses 26.10 mm on In2.Cu. An outer-layer stitch
links the digital returns. The left bypass comparator and upper display
supply gain local branches without new inner-layer signals. A 1.19 mm back
trace and a local via connect C1101 to In1 AGND. The via clears the C1101
paste aperture by 0.225 mm. Two short jogs free the via site while preserving
the digital returns and both ground pours. Two duplicate track records were
removed from the Stereo file, preserving their copper paths.

Mono connects the D21 bypass input clamp. The 14.13 mm route uses an
8.17 mm In2.Cu escape beside the DGND fill, with nearby ground stitches
at each transition. The local ground connections remain connected after
zone refill.

Processing connects the HIGH PhotoMOS LED drive, the D2900 qualifier
branch and the rail qualifier output. The LED and D2900 routes use 9.08 mm
and 12.83 mm of In2.Cu, with individual sections of at most 3.86 mm and
4.72 mm, respectively. Moving R2911 near the rack power header gives the
qualifier output a direct 11.08 mm run on F.Cu. The attenuated MID signal
routes on the outer layers and a 4.53 mm DGND stitch restores the J5 return
after refill. About 32.70 mm of the 44.34 mm MID route projects over AGND.
Review the remaining reference transitions and local CV feedback paths
before releasing the layout.

## Display fanout and CV feedback

Route In2.Cu power first. Use short signal escapes on In2 only where the
outer layers cannot provide a suitable route, and use the remaining space
for ground fill. In1.Cu remains the ground reference. Refill and check
analog and digital returns after adding each escape.

Mono groups the seven display series resistors around the PCA9531. The
driver-to-resistor routes run 1.68–8.17 mm on B.Cu with no vias. Moving
C700 and C701 opens the local fanout while preserving the analog follower
and the ±12 V connections. Five of the seven short fanout routes have
continuous direct DGND beneath them. The DGND coverage at the LED5 and
LED6 transitions remains part of the display return review. The segment F resistor now reaches the display. The remaining six
resistor-to-display runs are open. The segment F route uses 20.59 mm
of F.Cu and 31.95 mm of B.Cu. A west-edge In2.Cu DGND extension and
two rear stitches keep DGND within 0.80 mm of 50.81 mm of that run.
In1.Cu AGND lies closer to part of the front run. Review the return
with the rest of the display fanout during powered qualification. The outer layers now connect the
Q1230 base and Q1232 drain branches. The D1200 and SEL.CV presence
branches use 5.08 mm and 2.73 mm In2.Cu escapes, respectively. Both stay
within 0.65 mm of DGND and clear of the driven SEL.CV guard.

Stereo connects the SCL transition, display 3.3 V branch at R1240, and
LED0 from the driver to R1231. It also connects the segment A route.
That run is 46.75 mm with seven vias and In2.Cu sections of 2.08 mm and
12.84 mm. About 45.17 mm of the run is within 1 mm of DGND. Review the
longer section with the remaining display routes and their returns.

Processing closes the local VOL inverting feedback and restores the two
divider pads along the board edge. It also connects the MID feedback
branch with a 6.55 mm In2.Cu bypass for the adjacent D25 signal, and
closes the LOW op-amp input at U2807 and connects the treble ADC path.
The LOW route is 17.93 mm on the outer layers. Its 2.5 V reference crosses
the treble path with a short In2.Cu bridge. The treble ADC path runs
51.26 mm in total with
17.04 mm on In2.Cu. HIGH op-amp input A+ uses 3.70 mm on In2.Cu,
with a 6.32 mm escape in the neighboring shunt route. The rail comparator sense connections now join both
sets of input pins, with a 3.02 mm In2.Cu bridge. The R2901/R2902 divider
and R2905/R2906 group connect locally. The remaining link from the
divider to the sense pins is open. Turning R2850 in its current footprint
opens two short top-layer links in the MID receiver. The adjacent 2.5 V
reference stays on the outer layers.

Processing routes the MID relay filter beside U2808. Moving
R2839 toward its LOW op-amp stage frees a nearby seat for R2815. The
THLD detector input then connects to R2815 on F.Cu in 2.53 mm, without
additional drills. The other THLD divider branch remains open. R2907
and R2908 now connect locally on F.Cu, as do R2909 and R2910 in the
D2900 qualifier branch. Both repairs fit with the existing via count.
Rotating R2814 closes the THLD op-amp's noninverting input connection.
The new 24.17 mm path uses five transitions and 14.09 mm of In2.Cu.
The gaps in In1 AGND projection are mainly via antipads. The longest
gap between transitions is 0.36 mm, and the path avoids In1 DGND.
R2870 moves alongside the matching 22 kΩ R2858 pull-down on the shared
CV shunt line. Both resistors retain their connections to the same nets.
The new ties use 3.47 mm of F.Cu with no additional drills. Moving the
Processor ID bias ground drop clears the J3 edge escape for HIGH.CV
presence. That signal runs 37.91 mm on B.Cu without a via. The nearby
D25 startup-ID tap crosses on In2.Cu for 4.12 mm over In1.Cu AGND.

Moving HIGH receiver U2811 and its feedback passives closes both feedback
loops and the remaining local HIGH input branches. C2810 and R2868 now
share a nearby filter position. The R2867–R2868 link uses 7.66 mm
of In2.Cu, with 6.66 mm over In1.Cu AGND. KiCad confirms that the digital
and analog returns remain connected. The rerouted HIGH ADC shares
7.02 mm of rear-layer projection with AGND on In1.Cu and the closer
DGND fill on In2.Cu. Powered control-noise qualification covers this
trace in [#106](https://github.com/tahoma/t3k-diy-euro/issues/106).

Mono connects the buffered LOW pot normal from U700B to R3710. The
40.52 mm run stays on the outer layers and leaves the short op-amp
feedback local. A 0.61 mm B.Cu section projects over the edge of the
In2 DGND extension. Continuous In1 AGND remains under that section.
The left bypass process command and the unused U3B input bias gain
connected routes, including 9.19 mm and 11.40 mm of In2.Cu, respectively.
Both sit within 1 mm of connected DGND for the full run. Moving the
4.7 kΩ R1222 SDA pull-up beside U1230 yields a 12.30 mm SDA branch and
an 8.10 mm 3.3 V feed, both on the outer layers. The local 3.63 mm DGND
tie and In2 extension follow the SDA transition without disturbing
the nearby analog returns. The longer J2-to-driver SDA link is open.
Swapping the R26 and R1202 sites closes the bypass reference with a
2.63 mm B.Cu branch. Mono also connects U1104A to the selector enable
resistor with a 19.60 mm In2 escape. In1 AGND covers 18.56 mm of that
escape, and the existing guarded SEL input retains its ground coverage.
The C707/R3723 potentiometer reference damping branch connects in 18.19 mm.
Its 12.10 mm In2.Cu segment stays beside connected AGND, with 0.274 mm
from the routed copper to the M2 keepout.

Mono connects the PCA9531 digit-switch control to Q1232. An extension to
the In2.Cu DGND fill and three stitched local In1.Cu DGND patches keep the
complete trace within 0.70 mm of the connected digital return. The route
includes 4.22 mm and 10.16 mm of In2.Cu. The seven segment-to-display runs
still need a shared escape past J1 and the pot field. The SEL.CV clamp at
D1103 also connects on the outer layers after rerouting the neighboring
Q1200 base. Its 8.05 mm branch stays within 0.70 mm of AGND.

Stereo connects the SEL.CV analog 3.3 V and qualification supplies and
ties the upper display-side DGND back to the main digital ground. The
17.79 mm guarded SEL.CV summing route stays over AGND. The right bypass
GATE_REF branch uses 3.46 mm of In2.Cu. The GATE_SENSE via fits between
the C51 lands with 0.241 mm of plated-drill-to-paste clearance and has
a 0.98 mm In2.Cu branch. The D1103 clamp and the SEL.CV presence to
the panel both connect on the outer layers. The wiper routes and the
analog reference beneath the guarded summing node keep their coverage.
The Q1100 collector and Q1200 base branches also connect, with 3.31 mm
and 6.70 mm of In2.Cu, respectively. The R3722 negative pot-reference
tap reaches its rail in 5.76 mm, including a 3.25 mm In2.Cu crossover.
Both pot-reference test points remain. The analog SEL.CV 3 V branch
uses a 10.2 mm In2 power run. A 1.46 mm B.Cu stitch reconnects the
nearby DGND fills, and the 17.79 mm guarded summing route stays over AGND.
Moving R22 beside J21 closes the left gate tip with a 6.44 mm B.Cu
trace. Moving R20 closes the left toggle input with a 5.38 mm In2.Cu
escape and a 0.68 mm DGND stitch at SW1. The C20 clamp branch connects
in 8.93 mm, with 2.59 mm on In2.Cu. A short reroute of SEL contact A
frees a 3.97 mm B.Cu link for the right bypass reference without a
via on the reference. The printed rear TP402 and its pad remain in place.
Both U1101 cathode branches in the SEL qualification circuit now
connect. They total 21.71 mm, using 1.75 mm of In2.Cu and four vias.
Of that length, 21.52 mm stays within 0.80 mm of connected AGND.
The left gate sense branch now connects in 6.11 mm, including a 4.89 mm
In2.Cu crossover. Connected DGND stays within 0.65 mm of the entire route.
The bypass jack's normal contact now reaches the receiver in 35.51 mm,
including a 14.89 mm In2.Cu escape. DGND stays within 1 mm for 35.06 mm
of that route. Two local In1.Cu stitches reconnect the receiver's digital
return. The In1.Cu analog pour wraps around the stitches to preserve the
SEL.CV regulator return. The three new plated drills clear the existing
B.Paste apertures by at least 0.20 mm.

The display SDA line now reaches J2. Its 84.11 mm run includes 19.82 mm
on In2.Cu. DGND stays within 0.65 mm along 82.37 mm of the route.
The new DGND stitches and the restored C1102 AGND link keep the returns
connected after refill. The six new SDA-related drill edges clear paste
apertures by at least 0.40 mm.

Mono now routes all seven cathodes from DS1230 to their segment
resistors. The PCA9531 and resistor bank sit beside the cathode launch.
Seven parallel front traces pass J1 at 0.45 mm pitch. A connected digital
return follows the fanout past the potentiometer tabs. The upper display
reflow keeps the U700A/B feedback loops and their AGND reference intact.

The encoder contacts now reach J2. Two east potentiometer tab lands have a
narrower outer annulus with the plated slots and mechanical geometry intact.
Moving the bypass comparator's R33 to an 0805 anti-surge part preserves its
4.7 kΩ value and opens the lower encoder escape. The optional +12 V probe
TP1 gives that route room. +12 V remains measurable at J2.2.
The lower digital ground stitch uses existing vias and the In1 digital pour.

The protected LOW, THLD, HIGH, MID, and buffered SEL.CV paths are connected.
The local SCL reflow makes room for THLD and SEL.CV to share the
display corridor. The MID, THLD and SEL runs have 36.49, 27.44 and 31.48 mm
of In2.Cu respectively. Their longest spans more than 0.65 mm from AGND
are 7.79, 13.52, and 8.75 mm respectively. Include those spans in the powered
CV noise and settling checks. The SEL.CV guard and insertion detector
remain intact.

The left audio output detour stays within 0.8 mm of connected AGND using
three bounded return additions. All seven display cathode paths retain
their local digital reference.

Rotating R1235 at its existing center closes the PCA9531 LED4 output on
B.Cu and keeps the segment E cathode connected. A short In2.Cu bridge
moves SEL.CV clear of that link, and pin 8 of the PCA9531 has a local
DGND stitch. Refilled KiCad DRC reports zero unrouted connections, zero
configured violations, and zero schematic parity findings for Mono.

Processing connects all relay and shunt qualification branches. The pass
also connects the THLD input, the VOL PhotoMOS input, one MID feedback leg,
two PhotoMOS LED feeds, and the U2901A reference divider leg. Moving R2904
next to its reference input shortens that leg and keeps its AGND stitch
local. The existing test points remain available.

In1.Cu remains ground-only. In2.Cu retains power priority and provides
short local signal escapes. The U2808 LED feed uses a 9.74 mm In2.Cu escape. The selector LED crossing uses local
bridges for panel ID, selector presence, and the 2.5 V reference. Review
those return paths and exercise the selector and reference during powered
qualification.

The Processing MIDI receive path now connects from J3 through R4 to the
Seed3. Moving R4 and its bias resistor R5 near the Seed3 lands shortens
the local branch. A short In1.Cu DGND stitch replaces the bottom-layer
stitch to maintain the lower return. The front-panel MIDI receiver remains
a future I/O board option.

Moving R2826 and R2827 next to U2805 closes the VOL reference leg. The
U2803A input crosses the PROG rim on the outer layers with 0.515 mm
minimum clearance to the current board edge. If cable qualification in
#21 changes that edge, recheck this route against the revised relief.
The compensated MID feedback route crosses the existing ground-domain
boundary. Check analog noise and settling with the sequencer and
display active during bench qualification.

The left bypass presence and the U2804A-to-VOL-divider connection
are routed. The VOL route uses two outer-layer spans and local crossings
for the displaced qualification signals. The new 8.54 mm front span
avoids the In1 digital return. The rear span has 26.78 mm of direct
In2 AGND beneath it.

Exchanging the Q2901 and U2903 sites closes both D2901 connections
on F.Cu. The revised reference and supervisor branches retain continuity.
A plated stitch joins the local In2 analog return to In1 AGND. Part of
the D2902 and qualification control path crosses the existing In1
digital return. Check rail transitions and CV behavior on the bench.

The selector's filtered ADC node now reaches J30.28. Its 41.44 mm
route uses 3.18 mm of In2.Cu. A separate crossing keeps left bypass
presence connected and preserves both outer lands and the plated drill
at each Seed3 socket pad. The relocated right codec output segment
remains over In1 AGND for its full 36.20 mm. The buffered panel
input connection is described below.

The reserved LOW.CV presence line now reaches J30.9. It uses 28.74 mm
on the front and a 12.67 mm In2 escape. A local −12 V jog on In2 keeps
the supply trunk intact and connects the digital return through the fill.
The right codec reference coverage is unchanged by this route.

The U2901B reference input is connected with a 17 mm In2 escape. Its
route keeps the 2.8 V feed and relay branch connected. A ground stitch
reconnects U2902 to the main analog return. Include the new crossings
in the CV noise and settling checks on the bench.

GAIN.CV presence now connects J3.2 to J30.1. The route uses the outer
layers and an 11.39 mm In2 escape near J3. The short right codec-output
crossover retains continuous In1 AGND alongside both via antipads.

The attenuated HIGH.CV input now reaches U2810.8. The 21.34 mm signal
uses 6.02 mm on In2. Encoder B is unchanged. A 0.20 mm front jog clears
the process-command track. The C204 audio branch extends by 4.92 mm,
including 3.69 mm on In2. Verify the audio path and CV behavior while
toggling bypass during powered qualification.

The lower VOL ADC link now connects Q2802.1 to Seed socket J30.23.
It uses 8.07 mm on In2 near the Seed field and keeps both left audio
paths and SEL ADC copper and returns intact. The adjacent U2804B
input uses an 8.78 mm In2 crossing with 7.78 mm over In1 analog ground.
Check VOL settling and noise with the digital controls active during
bench qualification.

The U2901C reference input is connected. Its new transition clears
HIGH.CV and retains both relay continuity and the local 2.8 V feed.
A 3.66 mm right codec-output escape on In2 has continuous In1 AGND
between the via antipads. The branch also uses a 6.49 mm, 0.40 mm-wide
outer-layer jog on the switched 5 V route. Check the rail and audio
output during powered CV qualification.

R2836 moves beside the LOW.CV selection relay and closes its LED feed
from the existing qualification 5 V rail. Local GAIN and THLD routing
adjustments keep both input paths connected. The left audio copper is
unchanged, and the closest new via drill is 0.283 mm from paste.

LOW relay output U2806.5 now reaches R2845.1. The 70.71 mm run
uses the left edge and two In2 crossings totaling 8.51 mm. The
local relay-control branch stays connected. About 2.4 mm of the
new rear trace projects onto the In1 digital return boundary.
Check LOW.CV noise and settling with digital activity during
powered qualification.

The THLD receiver’s C2803 now sits 3.3 mm from U2803’s supply pad,
freeing its former site in the central fanout. The new decoupler uses
an existing 2.8 V feed with its own nearby analog ground stitch.
The right process LED reroute stays on the front. Refilled In1 ground
coverage remains essentially the same beneath the four codec routes.
Refill removes about 0.28 mm of projected In2 return at an existing
left-output crossing, where nearby return copper still surrounds the
crossing. Include this area in powered audio checks.

The MID relay’s U2808.6 contact reaches the relocated C2808 in
2.27 mm on F.Cu. C2808 returns to In1 AGND, and R2856 remains
open upstream. The optional 10 nF encoder A filter C60 now sits
near its Seed input on B.Cu. Its 0603 hand-solder lands have no
paste aperture. C60 is DNP in standard builds, which still use a
single SMT assembly face. The shorter connection removes the
long encoder A spur from the qualification and selector fanout.
The replacement
3.3 V feed keeps its 0.35 mm width except for a 3.13 mm
In2 crossing at 0.225 mm between nearby ground vias. Include
this supply crossing and MID.CV settling in powered checks.

The HIGH relay’s U2810.6 now reaches the C2810/R2868 filter
junction. The 74.23 mm path uses 45.87 mm on In2.Cu, including
the central crossing under the Seed socket. Local reroutes keep
the encoder, CV qualification and left bypass presence connected.
The four codec routes keep their existing copper. A local AGND
stitch and a revised central HIGH crossing recover part of the
displaced secondary analog fill. In1 AGND remains continuous
through the affected intervals. Check both codec inputs with
HIGH.CV steps and bypass activity during powered qualification.

The 1.25 V CV qualification sense divider now sits beside U2901.
The B.Cu sense pickup spans 4.25 mm. Moving the 100 nF regulator
bypass C83 to a front 0603 footprint gives R2901 and R2902 room
next to their destination. Rotating D2902 preserves its polarity
and frees the shunt escape. An AGND stitch joins the local bias
return to the In1 plane. Check the qualification thresholds and
rail transitions on the bench.

The THLD relay’s U2802.7 now connects to R2813/R2814.
Repositioning the pair leaves a 0.86 mm ground stitch beside
R2813.2 and frees the gain ADC and right FX crossings. The 45.96 mm
THLD path uses 17.62 mm of In2.Cu. Both codec inputs and the
left codec output keep In1 analog return through the areas where
the combined reflow displaces secondary In2 fill. Check THLD
settling and audio noise with the digital controls active.

The upper VOL ADC now connects R2833.2 to the existing Q2802
branch. The 55.16 mm addition uses four vias and 18.52 mm on In2.
Short local reroutes keep the shunt and adjacent relay signal
connected. The left codec output keeps its In1 analog return where
the new route displaces 0.62 mm of secondary In2 fill. Check VOL
settling and ADC noise with the digital controls active.

The LOW relay’s U2806.7 output now reaches R2837. The 95.11 mm
path uses the west side and three In2 escapes totaling 56.28 mm.
The existing 2.8 V and digital 3.3 V rails keep continuity through
short local crossovers. The left codec output retains In1 analog
return over the 9.10 mm where the new path displaces secondary In2
fill. Include the LOW filter, rail behavior and audio return in
powered CV qualification.

The LOW relay’s U2806.6 now reaches the C2806/R2844 filter.
The route adds seven vias and 64.61 mm on In2. A short 0.28 mm
neck preserves the +12 V feed. Local jogs preserve the shunt,
adjacent LOW output, VOL ADC and left process command. Check LOW
settling with the rail and bypass controls active.

The selector relay’s U1103.3 now reaches R1112.1. Panel ID runs
between R1112’s pads on F.Cu. U1106 moves closer to its local logic
load. Its panel-presence input branches from an existing via, leaving
the paste aperture clear. A 0.16 mm same-layer jog clears the
presence route at the right codec output, which retains In1 analog
ground throughout the jog. The optional encoder push filter C62
moves to the rear near its existing push trace. It uses the same
0603 no-paste land as C60 and stays DNP in standard builds.

The THLD relay’s U2802.5 output now reaches R2821.1 across
43.98 mm of outer-layer copper and four vias. Local reroutes keep
SEL.CV and bypass presence, MIDI detect, and Panel ID connected.
The left codec copper and its reference coverage are unchanged.
Check THLD settling with bypass and the presence inputs exercised.

The THLD relay input at U2802.6 and C2802 now also reaches
R2820. The added 68.68 mm includes 60.29 mm on In2. Of that
inner run, 19.76 mm projects onto In1 AGND and 37.93 mm onto
In1 DGND. The existing audio copper and -12 V feed are unchanged.
Short shunt, LOW receiver, encoder and digital power repairs
retain continuity and the 0.33 mm bias feed. Measure THLD noise
and settling with digital activity and track the result in
powered qualification.

Buffered SEL.CV now connects J1.17 to U1103.4. The 86.68 mm
run uses 42.32 mm on In2 and sixteen vias. Two local 22 kΩ shunt
pull-downs move to existing shunt branches. That removes 69.98 mm
of shunt copper and nine vias from the high-level shunt network.
An AGND stitch near J1.5 and a second near the shared supervisor
return keep both analog ground paths connected. Codec copper is
unchanged. Check selection accuracy and jitter across all 61
positions as part of powered SEL.CV qualification.

Moving R2857 next to the MID relay shortens U2808.5 to R2857.1
to 2.50 mm. Its ADC side reaches Q2804 over 53.07 mm, including
22.67 mm on In2. The −12 V trunk retains its 0.40 mm width. The
codec copper and measured return overlap are unchanged. Include the
MID ADC noise and settling checks with the nearby digital supplies
active.

The shared CV relay and shunt controls shed 99.36 mm of redundant
copper and 17 vias. All pads on both networks remain connected.
The codec routes and their measured analog plane coverage stay
intact.

The HIGH relay output U2810.7 now reaches R2861.1 and R2862.1.
The 100.25 mm path includes 16.09 mm on In2 and nineteen vias.
All of its In2 copper lies within 0.65 mm of AGND. About 10.75 mm
on the outer layers falls outside that envelope. C61 moves beside
the encoder B trace on the rear, using the same optional 0603
no-paste footprint as C60 and C62. D25 moves to F.Cu.

The other HIGH relay output, U2810.5, now reaches R2869.1.
The 86.60 mm path uses 38.92 mm of In2. About 24.41 mm of
the In2 portion falls outside the 0.65 mm AGND proximity
envelope. R2869 sits by the east escape, and the ADC branch
runs around it. The local supply jogs retain their trace
widths. A DGND-only stitch on In1 reconnects all 28 digital
ground pads. A small In1 AGND extension restores reference
under the right codec output. The codec traces and their
reference coverage pass comparison after refill. Include
HIGH settling and right audio noise in powered qualification.

Processing closes the final MID relay input. R2856 sits beside
U2808, and the filtered node including C2808 uses 8.41 mm on the
outer layers. The driven op-amp output reaches R2856 over
84.46 mm, including 18.75 mm on In2. Moving R2850 and R2851 near
U2809 shortens its noninverting bias branch from 92.20 mm to 7.91 mm,
all on the outer layers. Local 2.8 V and 5 V rail jogs preserve the
supply widths. The shared rail qualification signal uses a 4.33 mm
In2 crossover. The codec paths retain their primary In1 references.
The panel-ID routing, mounting keepout and PROG
reliefs are unchanged. Include MID noise, settling and rail
supervisor behavior in powered qualification.
See [#106](https://github.com/tahoma/t3k-diy-euro/issues/106) and
[#128](https://github.com/tahoma/t3k-diy-euro/issues/128).

Stereo connects the THLD attenuator, both CV follower feedback
loops, pot supply ESR and positive reference feedback. The
panel-ID resistor sits beside its quiet return. LOW.CV and HIGH.CV
reach the attenuators, and the left digit’s first driver branch is
connected. The selector’s LED, rail supervisor and second reference
are routed. Encoder push reaches J2, and both bypass channels now
reach the inter-board connectors. C50 sits beside its clamp feed,
and the right gate sense reaches U5.3 after a local encoder via
move. The right jack's DGND tie recovers the encoder reference,
leaving two gaps under 0.90 mm at the transitions. The left gate
receiver and normal contact also pass continuity. A west DGND
stitch and a local In2 AGND tie support the display clock and left
audio returns. Segment G now reaches its series resistor via the west
side. Two local 5 V jogs preserve the supply width. Most of the segment
G route has digital reference copper within 0.65 mm. The widened west
DGND fill recovers clock reference where it can share the same layer.
The ground projection still changes locally along SCL and SDA. R1241
sits near the display and connects to the second digit's base. A 9.02 mm
In1.Cu ground stitch joins the decoupling returns through existing vias.
R1239 now sits on the other side of the display. Its base and drain
branches use a combined 14.10 mm of In2.Cu with nearby digital return
copper along both. Both digit drivers are fully routed. The segment E
resistor moves to the west of the driver, making the run 32.6 mm from
the display and 11.4 mm back to the driver. The moved resistor retains
its package and rating. Existing protected analog and clock traces
retain their combined AGND or DGND coverage after that change.
Segment F now reaches the display through a 34.41 mm In2.Cu escape.
Parts of that escape reference AGND on In1.Cu. The escape stays within
0.81 mm of filled ground copper, with greater separation from DGND in
the central analog area. An upper DGND stitch restores the digital island
without interrupting the audio or clock reference. The SEL_VREF_A ground
projection loses 0.31 mm at one transition. Include selector settling
and audio noise during display scanning in powered qualification.
Segment B now crosses to the east of J1. Its 51.62 mm route uses
8.89 mm of In2.Cu and four vias. The width of the 5 V feed is preserved
as it moves past that crossing. The local reset and second digit drain
paths move clear of the escape, and the LED0 layer change reuses two vias.
The LED1 and POT_NEG rethreads stay on B.Cu. A 5.55 mm front ground stitch
reconnects the upper and lower display returns through their existing
vias. The checked audio, control, and display bus tracks retain their
existing combined same-net ground coverage. Segment C shares the west
fanout and uses 42.49 mm of In2.Cu on its 76.62 mm route. A short
DGND stitch restores the display clock and data return coverage, and a
west dogleg preserves the left audio reference except for 0.09 mm of
projected coverage. The GAIN trace has a 0.75 mm direct projection gap
where connected AGND is within 0.39 mm laterally. Include these crossings
in the powered display noise checks. At the driver, the B via moves
0.13 mm, POT_NEG jogs locally, and C clears the unchanged −12 V route.
Segment D now follows the west corridor to the existing R1234 site.
The route is 82.66 mm long, with 46.02 mm on In2.Cu and 13 vias. The
adjacent digit gate shifts locally while retaining its four terminals.
The THLD crossover stays connected through a 17.62 mm rethread. The
left rail, clock and audio circuits retain continuity. A local In2.Cu
DGND patch ties into the existing display return and adds 3.13 mm of
direct coverage under D on B.Cu, including R1234. A short D jog restores
0.74 mm of combined SDA coverage relative to the first closed route.
The longest remaining changes in direct DGND projection are 5.70 mm on
SCL and 4.73 mm on SDA. SCL's west F.Cu span has In1.Cu AGND beneath it.
Check audio noise, selector settling, and display bus operation with the
display scanning in [#39](https://github.com/tahoma/t3k-diy-euro/issues/39).
The native stencil and mating checks pass. All three boards are fully routed.

| Board      | Previous opens | Current opens | Physical errors | Schematic mismatches |
| ---------- | -------------: | ------------: | --------------: | -------------------: |
| Processing |            107 |             0 |               0 |                    0 |
| Mono       |            116 |             0 |               0 |                    0 |
| Stereo     |             92 |             0 |               0 |                    0 |

Native KiCad DRC with refilled zones confirms the counts above. The
[stencil exporter](../../tools/export_product_stencils.py) checks every
plated via drill against the actual paste flashes. Both I/O layouts required
corrections that ordinary connectivity DRC does not report. The
[footprint-library audit](product-placement.md#footprint-library-audit) records
the existing board-local differences. Panel registration, all 50 mating
contacts and standoff registration pass. The bottom PROG reliefs remain
provisional under [#21](https://github.com/tahoma/t3k-diy-euro/issues/21).

Dev v1 and Dev v2 views use their separate KiCad layouts. The Dev v2 mating
transfer is tracked in [#112](https://github.com/tahoma/t3k-diy-euro/issues/112).

## Copper layers

Each composite shows F.Cu, In1.Cu, In2.Cu, and B.Cu on the same scale and in the same physical front-view orientation. KiCad refills the zones for the plot. The SVGs preserve native copper, drill, and outline geometry, and the images record their PCB hashes.

Ground coverage below is the union of the filled AGND and DGND polygons
divided by the laminate outline area. It excludes discrete tracks and power
pours. Copper clearance around drills, traces and rails, separation between
ground domains, M2 keepouts and removed floating islands all leave visible
gaps. Some areas also lack a zone outline. Mono and Stereo have unassigned
In1 areas above the analog field and around the lower digital controls.
Processing's In1 has a zone outline over 96.5% of the board. Dev v1 uses
In2 mostly for rail distribution with local analog return copper. Dev v2
fills most of In2 using both ground domains around the rails.

| Board      | In1 ground coverage | In2 ground coverage |
| ---------- | ------------------: | ------------------: |
| Dev v1     |               82.6% |                5.8% |
| Dev v2     |               91.6% |               85.5% |
| Processing |               75.2% |               29.1% |
| Mono       |               60.4% |               18.8% |
| Stereo     |               71.5% |               34.1% |

Stereo adds 529.6 mm² of In2 AGND beneath the left and right rear analog
routes. The added pour provides direct reference for 47.25 mm of the west
analog traces and 93.99 mm of the east analog traces evaluated there.
The plane has a 0.65 mm reserve around projected B.Cu digital centerlines.
Four In1 DGND fills add 279.5 mm² across the display, encoder
and lower bypass areas. The upper fills put 21.95 mm of front-layer
display and encoder traces directly over digital ground. KiCad connects
the new pours through existing ground pads. In1 AGND and In2 DGND
retain their filled geometry. Check the remaining open areas with the
signal returns and keep In2 supply routing clear as the routes close.

| Board                   | Four-layer view                                             | Editable plot                                               |
| ----------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| Dev v1                  | [PNG](figures/native-board-layers/dev-v1-copper.png)        | [SVG](figures/native-board-layers/dev-v1-copper.svg)        |
| Dev v2                  | [PNG](figures/native-board-layers/dev-v2-copper.png)        | [SVG](figures/native-board-layers/dev-v2-copper.svg)        |
| Shared Processing v1    | [PNG](figures/native-board-layers/processing-v1-copper.png) | [SVG](figures/native-board-layers/processing-v1-copper.svg) |
| 8 HP euT3K Mono I/O     | [PNG](figures/native-board-layers/mono-v1-copper.png)       | [SVG](figures/native-board-layers/mono-v1-copper.svg)       |
| 10 HP euT3Ks Stereo I/O | [PNG](figures/native-board-layers/stereo-v1-copper.png)     | [SVG](figures/native-board-layers/stereo-v1-copper.svg)     |

```sh
python3 docs/eurorack/figures/native-board-layers/render.py
```

## Bare and assembled board faces

These orthographic views show soldermask, silkscreen, lands and holes in the bare views, then the fitted package models in the assembled views. Front and back follow KiCad’s F.Cu and B.Cu faces. The front of each I/O board faces the controls. The back of Processing faces the rack and carries the Seed3. Dev v1 shows leaded passives at eligible dual-land sites and the shared SMT display and SEL.CV parts. [Dev v1 PCA9531 display circuit](dev-v1-indicators.md#display-circuit-and-assembly)

| Board                   | Bare front                                                         | Bare back                                                        | Assembled front                                                              | Assembled back                                                             |
| ----------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- | ---------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Dev v1                  | [Bare front](figures/native-board-faces/dev-v1-bare-front.webp)    | [Bare back](figures/native-board-faces/dev-v1-bare-back.webp)    | [Assembled front](figures/native-board-faces/dev-v1-assembled-front.webp)    | [Assembled back](figures/native-board-faces/dev-v1-assembled-back.webp)    |
| Dev v2                  | [Bare front](figures/native-board-faces/dev-v2-bare-front.webp)    | [Bare back](figures/native-board-faces/dev-v2-bare-back.webp)    | [Assembled front](figures/native-board-faces/dev-v2-assembled-front.webp)    | [Assembled back](figures/native-board-faces/dev-v2-assembled-back.webp)    |
| Shared Processing v1    | [Bare front](figures/native-board-faces/processor-bare-front.webp) | [Bare back](figures/native-board-faces/processor-bare-back.webp) | [Assembled front](figures/native-board-faces/processor-assembled-front.webp) | [Assembled back](figures/native-board-faces/processor-assembled-back.webp) |
| 8 HP euT3K Mono I/O     | [Bare front](figures/native-board-faces/mono-io-bare-front.webp)   | [Bare back](figures/native-board-faces/mono-io-bare-back.webp)   | [Assembled front](figures/native-board-faces/mono-io-assembled-front.webp)   | [Assembled back](figures/native-board-faces/mono-io-assembled-back.webp)   |
| 10 HP euT3Ks Stereo I/O | [Bare front](figures/native-board-faces/stereo-io-bare-front.webp) | [Bare back](figures/native-board-faces/stereo-io-bare-back.webp) | [Assembled front](figures/native-board-faces/stereo-io-assembled-front.webp) | [Assembled back](figures/native-board-faces/stereo-io-assembled-back.webp) |

```sh
node docs/eurorack/figures/render-native-board-faces.mjs docs/eurorack/figures/native-board-faces
```

The product views show square jack bodies, matching pot angles, compact
vertical toggles and direct-mounted LEDs. SMT assembly is on Processing
F.Cu and I/O B.Cu. Board IDs and serial fields appear on the opposite faces.

The Mono front prints the jack, display, encoder and U1100 outlines.
Its 33 front assembly references include the through-hole positions,
M2 retainer, and two edge probe pads. The rear prints the other 15 probe
IDs and 10 of 12 IC IDs. Locate U1102 and U1105 on B.Fab.

Stereo prints all 38 front through-hole and mechanical references. Its
rear prints all 12 SMT IC IDs and 21 test-point IDs.

Processing prints the through-hole, standoff and probe IDs on the rear.
The SMT face identifies fitted ICs and passives. Use B.SilkS for the
rack-side probe references and the fabrication view for ICs whose silk
has limited room.

### Probe access

Mono exposes attenuated LOW and MID CV at opposite front-face edges
(TP708 and TP710). TP708’s label sits below and to the right of the pad,
clear of the fitted pot housing and washer. TP401 taps the existing
Panel ID route at the top edge. TP706 (attenuated VOL.CV) uses the
front-side space east of J1. TP2 (−12 V) is now just above J2, on a
1.96 mm branch from the existing rail. TP201 (left process command)
uses the space above J3. Check probe access with the faceplate, rack
hardware, and actual probe fitted.

Processing’s rack-side TP203 exposes the Seed3 left codec output at
(101.90, 57.70) mm. TP81 provides a digital ground probe at (113.85,
51.20) mm. Both are bare pads on B.Cu and free their former SMT-face
lands. After routing closure, screen the rack-side edges for access to
the buffered preset ADC, 2.5 V CV reference and rail qualification
nodes, then check probe clearance with the Seed3 and PROG ribbon fitted.

## Assembled isometric boards

![Dev v1 component and rear isometrics, with the Seed3 and SOIC display driver fitted](figures/native-assemblies/dev-v1-isometric-pair.webp)

| Board                   | Front isometric                                          | Back isometric                                        |
| ----------------------- | -------------------------------------------------------- | ----------------------------------------------------- |
| Dev v1                  | [Front](figures/native-assemblies/dev-v1.webp)           | [Back](figures/native-assemblies/dev-v1-back.webp)    |
| Dev v2                  | [Front](figures/native-assemblies/dev-v2.webp)           | [Back](figures/native-assemblies/dev-v2-back.webp)    |
| Shared Processing v1    | [Front](figures/native-assemblies/processor-mating.webp) | [Back](figures/native-assemblies/processor-seed.webp) |
| 8 HP euT3K Mono I/O     | [Front](figures/native-assemblies/mono-io.webp)          | [Back](figures/native-assemblies/mono-io-back.webp)   |
| 10 HP euT3Ks Stereo I/O | [Front](figures/native-assemblies/stereo-io.webp)        | [Back](figures/native-assemblies/stereo-io-back.webp) |

The product renders include the four- and eight-lead PhotoMOS packages. The
plotted pin-1 marks sit beside the mounted bodies.
[Processing pin-1 close-up](figures/processor-pin1-closeup.png)

The Dev v2 renders include the four-lead Panasonic AQY212EHAX PhotoMOS
relay at U1105. Its pin-1 recess aligns with the adjacent silkscreen dot.
The current Dev v2 PCB uses fixed SMT resistor and capacitor footprints.
[Dev v2 assembly choices](dev-v2-mated-fixture.md#passive-assembly-choices)

## Multi-board stacks

The [Dev v2 fixture guide](dev-v2-mated-fixture.md#upward-processor-mount)
documents the J1/J2/J3 bench layout. Its
[assembled front](figures/native-assemblies/dev-v2.webp) shows the three
sockets and M2 support used to mate upward with Processing.

![Mono and Stereo stacks with native KiCad geometry, mated and exploded](figures/native-assemblies/native-stack-overview.webp)

| Stack                                   | Mated view                                                 | Opposite view                                                      | Exploded view                                                    |
| --------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- |
| euT3K Mono with Processing and Seed3    | [Rack side](figures/native-assemblies/mono-mated.webp)     | [Controls side](figures/native-assemblies/mono-mated-front.webp)   | [Exploded](figures/native-assemblies/mono-mated-exploded.webp)   |
| euT3Ks Stereo with Processing and Seed3 | [Rack side](figures/native-assemblies/stereo-mated.webp)   | [Controls side](figures/native-assemblies/stereo-mated-front.webp) | [Exploded](figures/native-assemblies/stereo-mated-exploded.webp) |


The native models use J1/J2/J3, the two single-row Seed3 sockets and a nominal 10 mm board
gap. The exploded views separate the boards by 20 mm for inspection. See
the [working product stack](#working-product-stack) for faceplates,
fasteners and the full under-Seed PROG cable envelope.

Render each standalone board directly in KiCad to show the native solder
mask, copper, pads and silkscreen. Blender uses the exported KiCad geometry
for mated and exploded views. Set `KICAD10_3DMODEL_DIR` if the STEP library is
installed outside its standard macOS location.

```sh
node docs/eurorack/figures/render-native-board-faces.mjs --isometric /path/to/images
node docs/eurorack/figures/export-native-board-models.mjs /path/to/models --products
blender --background --factory-startup --python docs/eurorack/figures/render-native-board-assemblies.py \
  -- /path/to/models /path/to/images
python3 docs/eurorack/figures/publish-native-assembly-previews.py \
  docs/eurorack/figures/native-assemblies /path/to/images
```

## Faceplates and KiCad projects

The [current front-panel sketches](front-panel-sketch.md) show the 8 HP euT3K,
10 HP euT3Ks, and their PROG and SEL positions. Use the KiCad projects
below for layout review in #35.
[Mechanical model sources](../../hardware/eurorack/3d-models/README.md)

- [Standalone Dev v1 KiCad board](../../hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb)
- [Processor-mated Dev v2 KiCad board](../../hardware/eurorack/dev-v2/t3k-euro-dev-v2.kicad_pcb)
- [Shared Processing v1 KiCad board](../../hardware/eurorack/processor/t3k-euro-processor.kicad_pcb)
- [euT3K Mono v1 KiCad board](../../hardware/eurorack/mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb)
- [euT3Ks Stereo v1 KiCad board](../../hardware/eurorack/stereo-v1-io/t3k-euro-stereo-v1-io.kicad_pcb)
