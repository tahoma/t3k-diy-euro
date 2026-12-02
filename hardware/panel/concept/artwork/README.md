# Native panel typography and wordmark

These assets reuse the original pedal's artwork and typeface. They contain ordinary outlined panel
artwork, with no external font, font binary, image or browser-font dependency at viewing time.

| File                                                         | Purpose                                                                                                                                        |
| ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| [arial-narrow-labels.json](arial-narrow-labels.json)         | Complete-label outlines for the two active panel studies. Each label has its source outline plus a tracked print path and width in font units. |
| [label-texts.json](label-texts.json)                         | Readable list of the active component/placement labels, annotations, variant labels and display dashes represented in the outline asset.       |
| [t3k-pedal-wordmark.svg](t3k-pedal-wordmark.svg)             | Exact original face wordmark, normalized to a horizontal viewBox, with white faces and transparent cutouts.                                    |
| [eu-prefix.svg](eu-prefix.svg)                               | The shared cursive prefix at its actual printed size.                                                                                          |
| [eut3k-panel-wordmark.svg](eut3k-panel-wordmark.svg)         | 17.55 mm Mono product mark with the cursive u tucked under the crossbar and joined to the T stem.                                              |
| [eust3k-panel-wordmark.svg](eust3k-panel-wordmark.svg)       | 24.65 mm Stereo product mark with the shared prefix entering the lower S curve.                                                                |
| [t3k-panel-wordmark.svg](t3k-panel-wordmark.svg)             | Solid T3K donor at 16.5 mm, with printable K tips and a compact 3/K gap.                                                                       |
| [st3k-panel-wordmark.svg](st3k-panel-wordmark.svg)           | Solid ST3K donor at 20.45 mm, with the S joined to the T at its upper terminal.                                                                |
| [t3k-panel-outlined-study.svg](t3k-panel-outlined-study.svg) | Earlier 16.5 mm outlined study with the restored under-T relief.                                                                               |
| [t3k-wordmark-comparison.svg](t3k-wordmark-comparison.svg)   | Same-scale comparison of the original, outlined study, and both solid wordmarks.                                                               |
| [generate_assets.py](generate_assets.py)                     | Reproducible authoring helper; reads the installed source font and tracked pedal artwork without changing them.                                |

## Original font evidence

The original master is [t3k-pedal-face.ai](../../../enclosure/t3k-pedal-face.ai); its print output is
[face-artwork.pdf](../../../enclosure/face-artwork.pdf). The upstream
[hardware guide](../../../README.md#enclosure) identifies the master and its separate print/hole layers.

`pdffonts` identifies the PDF's embedded subset fonts as `XLUUKY+ArialNarrow` and
`XLUUKY+EuroStyleNormal`. `pdftohtml -xml -i -stdout` maps **INPUT, GATE, OUTPUT, LOW, MID and HIGH**
to ArialNarrow; EuroStyleNormal is used for PWR and CLIPPING. The Arial descriptor specifies regular
weight 400 and SemiCondensed stretch. The knob labels use an 8-point text transform in the rotated
print PDF. The app's Roboto Mono is separate companion-UI typography.

The installed source is `/System/Library/Fonts/Supplemental/Arial Narrow.ttf`, family **Arial Narrow**,
style **Regular**, PostScript name **ArialNarrow**, version **2.38.1x**. Its SHA-256 is
`9e1d881c4e43b51868f5e235ea5a12c838e23cc8df6277df1a3c94e158999826`.
An in-memory contour comparison found identical outlines for all 14 distinct letters in the original
six knob legends (`ADEGHILMNOPTUW`) between the PDF's embedded subset and this installed face.

The JSON records its source metadata, hash, 2,048 units per em and 1,466-unit cap height. This is
regular weight artwork: an SVG `font-weight` attribute does not alter fixed paths. The source labels retain
the font's ordinary advances with no kerning. The print paths use measured glyph edges for the
[panel printing dimensions](../../../../docs/eurorack/panel-print-requirements.md). The original
GATE label in the pedal PDF includes its own explicit pair adjustment.

## Using the outlines

Look up the complete literal string in `labels`; do not silently substitute another font for a
missing label. Paths use a baseline at zero with positive Y up. For an em size `em_mm`, scale by
`em_mm / units_per_em` and negate the Y scale in the panel's SVG coordinate system. To specify a
capital-letter height instead, scale by `height_mm / cap_height`. `advance` supplies alignment width;
`bounds` is `[xmin, ymin, xmax, ymax]` for the original ink. The print data uses the
original vertical bounds, shifts the glyphs apart horizontally, and includes stroke width in
`ink_width`. The preview adds that centered stroke explicitly. Expand it to ink regions when
converting to the fabrication layer and check the resulting spaces at 1:1. Placements with
`label_condensed` use `condensed_print` outlines. They narrow each glyph to 92% of its original
width, then apply the same cap height, outline stroke and inter-glyph gap as the regular artwork.
The three Mono gain, threshold, and volume CV legends use `label_style: "compact_print"` to
fit their shared row. This style uses 74% glyph widths and a 0.085 mm outline stroke while
keeping the 2.02 mm cap height and 0.30 mm spacing between glyphs. The A keeps its original
width so its counter admits a 0.30 mm probe.

The original wordmark has viewBox `0 0 127.550781 41.625000`. It is the PDF's **single compound
white-ink path**, rotated 90 degrees counterclockwise and translated to the origin. Its nonzero
winding and all contours remain intact. Transparent counters/extrusion gaps reveal the background;
place it over the original dark `#231f20` to reproduce the white-face/dark-cutout appearance. Do not
union or fill every contour independently, which would close those gaps.

The existing [app T3K SVG](../../../../app/public/brand/t3k.svg) is another upstream vector source,
with a 94 by 32 viewBox and ten paths across red, blue and yellow layers. The normalized asset here
comes from the face PDF instead, retaining its monochrome outline/extrusion treatment exactly.
The original app SVG, Illustrator master, PDF and raster print output are preserved.

## Solid panel wordmarks

Both wide wordmarks start with the [same lowercase cursive outline](eu-prefix.svg)
at its native size, aligned to the artwork origin. Union it with the solid capital
outline to create each filled compound path. For Mono use the T3K donor scaled
to 89% in X and translated +2.865 mm in X. For Stereo use the ST3K donor at native
size and translate it +4.20 mm in X. The prefix terminal ends inside the T stem
on Mono and the lower S curve on Stereo. The Mono mark measures 17.55 × 3.98 mm.
The Stereo mark measures 24.65 × 3.98 mm.
[Wide layout source](../wide-placement/layout-centers.json)
[Panel print checks](../../../../docs/eurorack/panel-print-requirements.md)

The T3K donor uses the pedal's solid letter faces at 16.5 × 3.984 mm. ST3K adds a
matching S with a small, sharp join at the upper terminal. The Stereo vector is 20.45 ×
3.984 mm, with the T3K letters at their original panel scale. The S and T share one ink
outline at the join, which retains a connected path under a 0.25 mm diameter probe.

Both marks have a compact angular 3/K cutout, an enclosed lower opening of the 3, and
small flats on the K tips. The solid T3K faces use 1.50 mm less vertical space than the
outlined study at the same width.

From the SVG, the narrowest ink web around the three enclosed cutouts is 0.342 mm.
Each cutout passes a 0.30 mm clearance probe, the 3/K gap is 0.329 mm at its flat tip,
and the K tip flats measure 0.249 and 0.264 mm. Both panels place the mark 1.10 mm
from the top edge and 1.50 mm from the right edge. Review a 1:1 printed sample
under [#20](https://github.com/tahoma/t3k-diy-euro/issues/20).

Uniformly scaling the source to meet the 0.20 mm outline target takes about 19.4 mm
of width. The gap beneath the T reaches 0.30 mm at about 21.6 mm wide, and the
hairline into the lower opening of the 3 takes about 630 mm. The outlined
study remains available as a comparison.

![Original pedal mark, outlined study, and solid T3K and ST3K panel wordmarks](t3k-wordmark-comparison.png)

## Regeneration

From the repository root:

```sh
uv run hardware/panel/concept/artwork/generate_assets.py
uv run hardware/panel/concept/artwork/generate_assets.py --check
```

The helper pins fontTools 4.69.1 through its script dependency metadata and requires `pdftocairo`
(Poppler; inspected with 26.11.0). Use `--font /path/to/Arial\ Narrow.ttf` for the installed licensed
regular face on another machine. It rejects a different PostScript family rather than substituting.
The font is an authoring input only and is never copied into this directory. Viewing/rendering the
checked-in outputs needs neither fontTools nor an installed font.

The label list is derived from the active `6hp-mono` and `8hp-compact` model inventories merged with
placement overrides, plus annotations, MONO/STEREO and display dashes. Model label changes require
regeneration. `--check` compares all three derived outputs without writing. `--face-svg` can accept
an existing `pdftocairo -svg` conversion of the original face PDF; the default converts it in memory.
The helper verifies the original logo bounds before extracting it. The panel wordmarks
are editable SVG inputs. To regenerate the panel previews and the comparison PNG, run
`sh hardware/panel/concept/render.sh` after the panel generator commands described in the
[study README](../README.md#edit-and-regenerate).

## Provenance and notices

The master, face PDF, app T3K SVG and root license were verified byte-identical to local upstream
revision `f11d98a394d652addf27da0475e19d5ae410d32e`. The root [MIT license](../../../../LICENSE)
records **Copyright (c) 2026 TONE3000**. The SVG metadata retains that attribution and the source hashes.
The existing render pipeline uses the face print as a raster texture; see
[make_textures.py](../../../renders/src/make_textures.py). This native artwork is independent of the
Blender scenes and does not alter the inherited enclosure or app assets.

Arial is a trademark of The Monotype Corporation. The installed source font records
**© 2007 The Monotype Corporation. All Rights Reserved.**, with its display/print and embedding
terms in the name table and `fsType = 8`. Those source notices are retained in the outline JSON;
no Arial font binary or reusable font subset is distributed here.
