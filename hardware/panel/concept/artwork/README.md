# Native panel typography and wordmark

These assets reuse the original pedal's artwork and typeface. They contain ordinary outlined panel
artwork, with no external font, font binary, image or browser-font dependency at viewing time.

| File | Purpose |
| --- | --- |
| [arial-narrow-labels.json](arial-narrow-labels.json) | Complete-label outlines for the two active panel studies. Each label has its source outline plus a tracked print path and width in font units. |
| [label-texts.json](label-texts.json) | Readable list of the active component/placement labels, annotations, variant labels and display dashes represented in the outline asset. |
| [t3k-pedal-wordmark.svg](t3k-pedal-wordmark.svg) | Exact original face wordmark, normalized to a horizontal viewBox, with white faces and transparent cutouts. |
| [generate_assets.py](generate_assets.py) | Reproducible authoring helper; reads the installed source font and tracked pedal artwork without changing them. |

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

The wordmark has viewBox `0 0 127.550781 41.625000`. It is the original PDF's **single compound
white-ink path**, rotated 90 degrees counterclockwise and translated to the origin. Its nonzero
winding and all contours remain intact. Transparent counters/extrusion gaps reveal the background;
place it over the original dark `#231f20` to reproduce the white-face/dark-cutout appearance. Do not
union or fill every contour independently, which would close those gaps.

The existing [app T3K SVG](../../../../app/public/brand/t3k.svg) is another upstream vector source,
with a 94 by 32 viewBox and ten paths across red, blue and yellow layers. The normalized asset here
comes from the face PDF instead, retaining its monochrome outline/extrusion treatment exactly.
The original app SVG, Illustrator master, PDF and raster print output are preserved.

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
The helper verifies the original logo bounds before extracting it.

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
