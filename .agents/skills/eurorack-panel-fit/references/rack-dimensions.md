# Eurorack panel and rail dimensions

Identify the row by the case drawing or by measuring the vertical distance
between screw centers. A case labeled **1U** can use either of two incompatible
patterns. Check the rail section and power connection independently.
[Intellijel compatibility note](https://intellijel.zendesk.com/hc/en-us/articles/360000967294-Can-I-use-third-party-modules-in-the-1U-row-of-my-Intellijel-case)

## Select the drawing

The formal 19-inch rack standards cover basic frame and panel dimensions
in [IEC 60297-3-100](https://webstore.iec.ch/en/publication/1283) and subracks
and plug-in units in [IEC 60297-3-101](https://webstore.iec.ch/en/publication/1284).
The latter supersedes [IEC 60297-3](https://webstore.iec.ch/en/publication/14605).
Use Doepfer's A-100 drawing for the 3U Eurorack convention. The two 1U
formats below are manufacturer conventions. Verify the applicable edition
of the formal standard separately for a compliance claim.

Use mm, front view, Y down from the finished panel top. The [rack allocation](https://intellijel.com/support/1u-technical-specifications/)
is 44.45 per U, or 133.35 for 3U. The panel occupies less than the full allocation.
Span is the distance between top and bottom mounting hole centers.

| Row and manufacturer drawing                                                             | Panel height | Top Y | Bottom Y |   Span | Hole Ø |
| ---------------------------------------------------------------------------------------- | -----------: | ----: | -------: | -----: | -----: |
| [3U Doepfer](https://doepfer.de/pdf/Info_A100_english.pdf#page=29)                       |       128.50 |  3.00 |   125.50 | 122.50 |   3.20 |
| [1U Intellijel](https://intellijel.com/support/1u-technical-specifications/)             |        39.65 |  3.00 |    36.65 |  33.65 |   3.20 |
| [1U Pulp Logic](https://pulplogic.com/wp-content/uploads/2015/12/Standard-Tile-Dims.png) |        43.18 | 2.997 |   40.183 | 37.186 |  3.175 |

Pulp Logic values are converted and rounded. Retain the original inch dimensions
for layout. Height is 1.700, row offsets from the bottom are 0.118 and 1.582,
span is 1.464 and hole diameter is 0.125. The row span differs from Intellijel
by about 3.54 mm. Horizontal slots cannot compensate for that difference.

## Check width and mounting

- Allocate 5.08 mm per HP. Choose finished width and tolerances separately.
  [Doepfer's width table](https://doepfer.de/a100_man/a100m_e.htm) gives 40.30
  for 8 HP and 50.50 for 10 HP. For multiple screw columns, keep the spacing
  a whole number of pitches. The Doepfer and [Intellijel drawings](https://intellijel.com/downloads/manuals/mult-1u_manual_2018.03.26.pdf#page=2)
  illustrate a first hole 7.50 from the left edge.
- For a fixed strip, locate its actual origin. The independent
  [Eurorack Interface Specification (EIS)](https://lzxindustries.net/eis/spec/part-core.html#mounting-holes)
  uses X = 2.54 + 5.08 × k for integer k from the **nominal** left edge.
  If the finished panel is centered and 0.30 narrower than its allocation,
  subtract 0.15 to measure from the finished edge. The 7.62 grid position
  then becomes 7.47. Check the screw and slot tolerance at both ends.
- [Pulp Logic Tiles](https://pulplogic.com/1u_tiles/) use multiples of 6 HP,
  a panel width tolerance of +0/−0.020 inch and M2.5 hardware. Pulp Logic
  recommends rails 0.300 inch wide.
  Use the Tile drawing for its own mounting pattern.

## Check the opening behind the panel

Subtract each rail's projection toward the opening from the screw-row span.
Check the minimum along the entire insertion path, allowing for tolerances.
[EIS §5.2.2](https://lzxindustries.net/eis/spec/part-core.html#edge-clearance)
reserves 9.25 from each panel edge, giving 110.00 for 3U and 21.15 for
Intellijel-style 1U. Treat EIS as a compatibility comparison unless adopted.

[Intellijel's section](https://intellijel.com/support/1u-technical-specifications/)
illustrates a typical 22.50 PCB. It would exceed a 21.15 opening by 1.35.
Use the actual rail profile before committing to the board height. For Tiles,
check the [Pulp Logic Vector rail section](https://pulplogic.com/wp-content/uploads/2015/12/Rail2PCB.png)
instead. Check [usable case depth](case-depths.md) separately once the
panel and board can pass the rails.

## One assembly, two faceplates

For a narrow module, consider **4 HP in 3U** (portrait) and **22 HP in
Intellijel 1U** (landscape). Start with a **19 × 108 mm** target for the
populated assembly behind the panel. Rotate it a quarter turn for 1U.
Pulp Logic Tiles have a different mounting pattern and width increment.

To size the shared rectangle, take the smaller limit on each axis.
Using [Doepfer's finished widths](https://doepfer.de/a100_man/a100m_e.htm)
and the [comparison openings](#check-the-opening-behind-the-panel) above
gives these nominal limits before tolerances and assembly clearance.

- The 4 HP width (20.00 mm) limits the short side. The 1U opening is 21.15 mm.
- The 3U opening (110.00 mm) limits the long side. The 22 HP width is 111.40 mm.

Include overhanging parts in the target. Check each edge from the actual
mounting centers, since an offset part can hit one rail even when the
total length fits. Rotate the control and support centers together,
keeping the same board stack and mounting hardware.
Give each faceplate its own rack holes and upright legends. Check knob
pointer travel, switch directions, display readability and patched access
in both orientations. Verify entry through the actual rails and the
installed cable paths in both rows before claiming a faceplate-only swap.

The [4 HP layout studies](4hp-layouts.md) give starting centers for mixed
pairs, jack banks and knob banks, with both quarter-turn directions.
