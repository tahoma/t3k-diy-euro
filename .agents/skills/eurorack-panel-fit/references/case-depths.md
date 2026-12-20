# Usable depth in commercial Eurorack cases

Check the exact model, revision, row and occupied HP. A case can have several
depth limits within one row. [Doepfer's construction dimensions](https://doepfer.de/a100_man/a100m_e.htm)
define the front interface. Use the enclosure maker's internal drawing for
depth. A single target such as 40 mm is a design choice.

## Compare the same surfaces

1. Measure rearward from the face that rests against the rails. For a plate
   resting directly on the rails, subtract its finished thickness from CAD
   depths measured from the front. If the panel has a lip, spacer or recess,
   use the actual seating plane. Check the case drawing's datum too.
2. Record the deepest rigid point and the installed extent with all plugs,
   strain reliefs and cables relaxed at their permitted bend radii. Include
   the case's own power plug and leads. Keep the sweep needed to insert,
   remove or service the assembly separate from installed depth.
3. At each overlapping footprint subtract installed depth and the design
   allowance from the available local depth. Report the smallest signed
   remainder and its location. Unknown obstructions or bend limits need a
   section drawing or trial fit. Use the [rail dimensions](rack-dimensions.md)
   separately to check passage through the opening.

## Manufacturer limits by location

Manufacturer documentation checked 2026-12-20. These 12 examples span
several case types. They cannot establish a percentage of market coverage.
Values come from published specifications and unit conversions. A slash
separates models or locations as indicated. Check the drawing for the
hardware revision in use before claiming compatibility.

| Case and source                                                                                                                     | Depth (mm)   | Where it applies                                                           |
| ----------------------------------------------------------------------------------------------------------------------------------- | ------------ | -------------------------------------------------------------------------- |
| [4ms Pod 20, 26, 32, 60](https://4mscompany.com/eurocase/manual/Pods-manual-v3a.pdf#page=3)                                         | 34           | Standard models in the v3 guide.                                           |
| [Intellijel Palette 62 / 104](https://intellijel.com/downloads/manuals/4u-palette-eurorack-case_manual_2020.11.30.pdf#page=17)      | 37.42 / 45.5 | 3U row. Allow 37.42 at each outer HP, 45.5 over the middle 60 / 102 HP.    |
| [Behringer Eurorack Go](https://www.behringer.com/en/products/0720-AAA)                                                             | 40 / 62      | Rear row 40. Only 60% of the front row reaches 62. Check the rest locally. |
| [4ms Pod X](https://4mscompany.com/eurocase/manual/Pods-manual-v3a.pdf#page=3)                                                      | 50 / 55      | 40X and 48X accept 50. The 34X and 64X accept 55.                          |
| [Make Noise 2-Zone Skiff](https://www.makenoisemusic.com/cases/2-zone-skiff/)                                                       | 50.8 / 63.5  | 2 inches above the bus board, 2.5 inches elsewhere.                        |
| [Tiptop Audio Mantis](https://www.tiptopaudio.com/manuals/Tiptop_Audio_mantissrt.pdf)                                               | 50 / 61      | Use the section drawing to locate the 50 and 61 mm regions.                |
| [Arturia RackBrute 3U](https://support.arturia.com/hc/en-us/articles/4405748169874-RackBrute-General-Questions)                     | 53           | Listed maximum for the 3U case.                                            |
| [Cre8audio NiftyCASE](https://www.cre8audio.com/niftycase)                                                                          | 55           | Listed internal depth. Verify local obstructions and cable space.          |
| [Arturia RackBrute 6U](https://support.arturia.com/hc/en-us/articles/4405748169874-RackBrute-General-Questions)                     | 53 / 75      | Upper area with power bus 53, lower area without bus 75.                   |
| [Intellijel 7U Performance Gen 2](https://intellijel.com/downloads/manuals/7u-performance-case-gen-2_manual_2026.04.13.pdf#page=15) | 43–73        | 43–62 over audio/MIDI, 50–62 over power supply, up to 73 in open space.    |
| [Doepfer A-100P6](https://doepfer.de/a100p_e.htm)                                                                                   | ≈70 / 100    | Bottom right above the supply ≈70. Other positions ≈100.                   |
| [Doepfer A-100LC6](https://doepfer.de/a100p_e.htm)                                                                                  | ≈80 / 110    | Bottom right above the supply ≈80. Other positions ≈110.                   |

## Interpreting the comparison

A module with a rigid envelope 42 mm behind the mounting surface and a
relaxed cable reaching 56 mm clears a 55 mm cavity by 13 mm at the rigid
parts but misses by 1 mm at the cable. Reducing a socket height helps only
if the cable path moves too. In the 2-Zone Skiff the same cable has 7.5 mm
to spare in the deep area and a 5.2 mm shortfall over the bus board, before
allowances. Specify where the module can be used and what remains unverified.

For a shallow-case study, first measure the installed envelope. Then compare
the same design against each relevant region. A 45 mm stack leaves 0.5 mm
in the middle of the Palette 3U row and misses by 7.58 mm if its deepest
feature overlaps an outer HP. An exact match to the advertised depth leaves
no room for uncertainty.
