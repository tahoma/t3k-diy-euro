# Dev v1 resistor assembly options

All 241 fixed resistor references on the native Dev v1 PCB have both a
leaded landing pattern and a 0603, 0805 or 1206 SMT option. This includes
DNP positions. Fit the specified value at one land per populated
reference. Potentiometers retain their own through-hole footprints.
The centered 1206 pattern is used at 233 sites, with 203 on the front
and 30 on the back. All 16 Panel ID resistors share the same front
footprint. The top-side designators follow the bank's outer edges,
outside the resistor courtyards. R6 rotated in place around one lead, and
R1230 moved 7.5 mm and rotated. Three additional 1206 alternatives sit
off center in the SEL.CV circuit. [Two-face board drawing](figures/dev-v1-dual-land-faces.svg) ·
[Panel ID detail](figures/dev-v1-panel-id-lands.svg) ·
[Purchasing BOM PR](https://github.com/tahoma/t3k-diy-euro/pull/156)

| Exceptions                 | SMT lands          | Reason                                                                                            |
| -------------------------- | ------------------ | ------------------------------------------------------------------------------------------------- |
| R54                        | 0603 front         | A centered pad would move the bypass return crossover into the return-plane layer.                |
| R61, R65                   | 0603 or 0805       | The encoder, reset and display routes share the same local space as the centered alternate.       |
| R1103, R1104, R1107, R1108 | 0805 or 1206 front | The existing layout preserves the quiet return, driven guard and via-free SEL.CV summing node.    |
| R1703                      | 0805 front         | The centered pads interfere with digital ground on the front and the isolation trace on the rear. |

Preserve the specified tolerance and suitably low temperature
coefficient for panel ID and comparator ratios. Audio feedback, low
noise and leakage-sensitive nodes need equivalent parts when swapping
packages. Check power rating for the chosen package under the circuit's
fault and bench-supply conditions. The compact SMT pads have solder-mask
openings for hand assembly. Support the board before rear-side soldering
and check body and through-hole lead clearance over the bench.

The buffered SEL.CV path retains the specified 2.2 MΩ and 1.10 MΩ
precision resistors. The VREF_A guard and via-free top-layer summing
node still require a cleaned and assembled board to qualify leakage and
slot selection from a 1 kΩ source. [Control circuit and verification](dev-v1-control-sections.md)
