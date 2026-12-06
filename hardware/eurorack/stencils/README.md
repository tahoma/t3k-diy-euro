# Product solder paste stencils

These Gerbers are for placement review. Regenerate them after routing and check
the frozen layout and BOM before ordering any stencil. Use one stencil per
board and reflow the SMT face first. Follow the assembly notes for through-hole
parts. The product layout aims for insertion from the opposite face and
hand soldering on the SMT face.
[Product routing #36](https://github.com/tahoma/t3k-diy-euro/issues/36) ·
[Fabrication package #37](https://github.com/tahoma/t3k-diy-euro/issues/37)

| Board         | SMT face / KiCad layer | Apertures | Paste Gerber                                                     | Separate registration profile                                        |
| ------------- | ---------------------- | --------: | ---------------------------------------------------------------- | -------------------------------------------------------------------- |
| Processing v1 | Front / F.Paste        |       460 | [Front paste](processing-v1/t3k-euro-processor-F_Paste.gtp)      | [Processing outline](processing-v1/t3k-euro-processor-Edge_Cuts.gm1) |
| Mono v1       | Rear / B.Paste         |       303 | [Rear paste](mono-v1/t3k-euro-mono-v1-io-B_Paste.gbp)            | [Mono outline](mono-v1/t3k-euro-mono-v1-io-Edge_Cuts.gm1)            |
| Stereo v1     | Rear / B.Paste         |       394 | [Rear paste](stereo-v1/t3k-euro-stereo-v1-io-B_Paste.gbp)        | [Stereo outline](stereo-v1/t3k-euro-stereo-v1-io-Edge_Cuts.gm1)      |

Only the paste Gerber defines stencil openings. The outline gives the shop a
registration reference. Keep the Gerbers in native board coordinates. The rear
views in the illustration are reflected to show how the stencils will look
facing the builder. Ask CAM to preserve the intended apertures and confirm the
orientation and clearance before releasing the stencil.
[JLCPCB stencil order instructions](https://jlcpcb.com/help/article/instructions-for-stencil-order)

![Product stencil apertures and through-hole clearance viewed from the paste faces](../../../docs/eurorack/figures/product-stencil-review.png)

The [geometry audit](clearance-audit.json) compares the actual Gerber flashes
with the native solder-mask plots and plated and unplated drills. No through-hole
lands, slots or probe holes get paste apertures. That includes all ten pins of
the Processor J5 rack power inlet. The closest stencil aperture to a through-hole
mask opening is Mono R1222, which clears J702 by 0.257 mm. The narrowest
aperture is 0.60 mm. Processing
also omits ten apertures for five explicitly DNP parts. The closest plated
drill-to-paste gaps are 0.138 mm on Processing, 0.200 mm on Mono and 0.209 mm
on Stereo. The nearest plated drill to the Mono display segment E resistor
R1235 clears the paste aperture by 0.387 mm. Foil thickness and any aperture adjustments belong to the
final CAM review.

Regenerate with KiCad 10 on the path. The [exporter](../../../tools/export_product_stencils.py)
checks the actual flashes against the intended population, rejects any via
drill that overlaps a paste aperture, and records the source hashes in the
[manifest](manifest.json). Repeat the drill and mask
clearance check on the regenerated plots after routing.

```sh
python3 tools/export_product_stencils.py --output hardware/eurorack/stencils
```
