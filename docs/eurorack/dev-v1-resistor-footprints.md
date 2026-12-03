# Dev v1 resistor assembly options

All 241 fixed resistor references on the native Dev v1 PCB have both a
leaded landing pattern and a 0603, 0805 or 1206 SMT option. This includes
DNP positions. Fit the specified value at one land per populated
reference. Potentiometers retain their own through-hole footprints.
Use the same centered 1206 pads across all 16 Panel ID resistors and as\nthe placement default elsewhere. The selector footprint has centered\nreference designators with clearance breaks in the top silkscreen.\nThe [two-face board drawing](figures/dev-v1-dual-land-faces.svg) marks
the locations, and the [purchasing BOM PR](https://github.com/tahoma/t3k-diy-euro/pull/156)
records the actual SMT package and face at each reference.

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
