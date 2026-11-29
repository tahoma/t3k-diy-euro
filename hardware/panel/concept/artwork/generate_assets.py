# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.69.1"]
# ///
"""Regenerate typeset label outlines and the original pedal's compound T3K mark.

Run with ``uv run hardware/panel/concept/artwork/generate_assets.py --check``.
The installed font is an input, never copied or embedded as a font file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import fontTools
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FONT_DEFAULT = Path('/System/Library/Fonts/Supplemental/Arial Narrow.ttf')
SVG_NS = 'http://www.w3.org/2000/svg'
EXPECTED_LOGO_BOUNDS = (249.492188, 230.140625, 291.117188, 357.691406)
PRINT_CAP_HEIGHT_MM = 2.02
PRINT_GLYPH_GAP_MM = 0.30
PRINT_STROKE_MM = 0.05
CONDENSED_GLYPH_WIDTH = 0.92
COMPACT_GLYPH_WIDTH = 0.74
COMPACT_STROKE_MM = 0.085


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def font_name(font: TTFont, name_id: int) -> str:
    entries = [entry for entry in font['name'].names if entry.nameID == name_id]
    entries.sort(key=lambda entry: (entry.platformID != 3, entry.langID != 0x409))
    return entries[0].toUnicode() if entries else ''


def load_panel_model(path: Path) -> dict:
    source = json.loads(path.read_text())
    if 'base_model' not in source:
        return source
    model = load_panel_model(path.parent / source['base_model'])
    excluded = set(source.get('inventory_exclude', []))
    overrides = source.get('inventory_overrides', {})
    model['inventory'] = [{**item, **overrides.get(item['id'], {})}
                          for item in model['inventory'] if item['id'] not in excluded]
    model.update({key: value for key, value in source.items()
                  if key not in ('base_model', 'inventory_exclude', 'inventory_overrides')})
    return model


def active_panel_labels() -> tuple[list[str], set[str], set[str]]:
    labels = {'MONO', 'STEREO', '- - -'}
    condensed = set()
    compact = set()
    for filename, layout_id in [('mono-layout.json', '6hp-mono'), ('layout.json', '8hp-compact')]:
        model = load_panel_model(HERE.parent / filename)
        inventory = {item['id']: item for item in model['inventory']}
        layout = next(item for item in model['layouts'] if item['id'] == layout_id)
        for placement in layout['placements']:
            item = {**inventory[placement['id']], **placement}
            label = item.get('label')
            if label:
                labels.add(label)
                if item.get('label_style') == 'compact_print':
                    compact.add(label)
                if item.get('label_condensed', False):
                    condensed.add(label)
        labels.update(item['text'] for item in layout.get('annotations', []))
    return sorted(labels), condensed, compact


def print_label(text, glyph_set, cmap, glyph_bounds, space_advance, scale,
                x_scale=1.0, stroke_mm=PRINT_STROKE_MM, x_scale_overrides=None):
    """Space the actual painted glyph bounds on the panel, in font units."""
    path = SVGPathPen(glyph_set, ntos=lambda value: f'{value:.6f}'.rstrip('0').rstrip('.'))
    stroke = stroke_mm / scale
    boundary_gap = PRINT_GLYPH_GAP_MM / scale + stroke
    right = None
    blank_width = 0
    x_scale_overrides = x_scale_overrides or {}
    for character in text:
        if character == ' ':
            blank_width += space_advance
            continue
        left_edge, _, right_edge, _ = glyph_bounds[character]
        left = 0 if right is None else right + boundary_gap + blank_width
        glyph_scale = x_scale_overrides.get(character, x_scale)
        transform = (glyph_scale, 0, 0, 1, left - left_edge * glyph_scale, 0)
        glyph_set[cmap[ord(character)]].draw(TransformPen(path, transform))
        right = left + (right_edge - left_edge) * glyph_scale
        blank_width = 0
    return {'path': path.getCommands(), 'ink_width': right + stroke if right is not None else 0}


def typeset_labels(font_path: Path, labels: list[str], condensed: set[str], compact: set[str]) -> bytes:
    font = TTFont(font_path)
    if font_name(font, 6) != 'ArialNarrow':
        raise ValueError('Expected regular ArialNarrow; no substitute font is accepted.')
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    metrics = font['hmtx'].metrics
    if labels != sorted(set(labels)) or any(not isinstance(text, str) for text in labels):
        raise ValueError('label-texts.json must be a sorted, unique list of literal strings.')
    cap_height = getattr(font['OS/2'], 'sCapHeight', None)
    if cap_height is None:
        cap_bounds = BoundsPen(glyph_set)
        glyph_set[cmap[ord('H')]].draw(cap_bounds)
        cap_height = cap_bounds.bounds[3]
    print_scale = (PRINT_CAP_HEIGHT_MM - PRINT_STROKE_MM) / cap_height
    compact_scale = (PRINT_CAP_HEIGHT_MM - COMPACT_STROKE_MM) / cap_height
    glyph_bounds = {}
    for character in sorted(set(''.join(labels)) - {' '}):
        if ord(character) not in cmap:
            raise ValueError(f'Font has no character {character!r}.')
        bounds = BoundsPen(glyph_set)
        glyph_set[cmap[ord(character)]].draw(bounds)
        glyph_bounds[character] = bounds.bounds
    space_advance = metrics[cmap[ord(' ')]][0]
    output = {}
    for text in labels:
        outline = SVGPathPen(glyph_set)
        bounds = BoundsPen(glyph_set)
        advance = 0
        for character in text:
            if ord(character) not in cmap:
                raise ValueError(f'Font has no character {character!r} in label {text!r}.')
            glyph_name = cmap[ord(character)]
            transform = (1, 0, 0, 1, advance, 0)
            glyph_set[glyph_name].draw(TransformPen(outline, transform))
            glyph_set[glyph_name].draw(TransformPen(bounds, transform))
            advance += metrics[glyph_name][0]
        output[text] = {'advance': advance, 'path': outline.getCommands(),
                        'bounds': list(bounds.bounds) if bounds.bounds else None,
                        'print': print_label(text, glyph_set, cmap, glyph_bounds,
                                             space_advance, print_scale)}
        if text in condensed:
            output[text]['condensed_print'] = print_label(
                text, glyph_set, cmap, glyph_bounds, space_advance, print_scale,
                x_scale=CONDENSED_GLYPH_WIDTH,
            )
        if text in compact:
            output[text]['compact_print'] = print_label(
                text, glyph_set, cmap, glyph_bounds, space_advance, compact_scale,
                x_scale=COMPACT_GLYPH_WIDTH, stroke_mm=COMPACT_STROKE_MM,
                x_scale_overrides={'A': 1.0},  # Preserve the print clearance in the counter.
            )
            output[text]['compact_print']['stroke_mm'] = COMPACT_STROKE_MM
    result = {
        'schema_version': 1,
        'units_per_em': font['head'].unitsPerEm,
        'cap_height': cap_height,
        'coordinate_system': 'Font units; baseline y=0; positive y is up.',
        'kerning_applied': False,
        'print': {'cap_height_mm': PRINT_CAP_HEIGHT_MM, 'glyph_gap_mm': PRINT_GLYPH_GAP_MM,
                  'stroke_mm': PRINT_STROKE_MM},
        'source_word_list': 'label-texts.json',
        'font': {
            'family': font_name(font, 1),
            'style': font_name(font, 2),
            'postscript_name': font_name(font, 6),
            'version': font_name(font, 5),
            'weight': font['OS/2'].usWeightClass,
            'source_file': str(font_path),
            'sha256': sha256(font_path),
            'copyright': font_name(font, 0),
            'trademark': font_name(font, 7),
            'license_description': font_name(font, 13),
            'license_url': font_name(font, 14),
            'embedding_fs_type': font['OS/2'].fsType,
            'binary_included': False,
        },
        'generator': {'script': 'generate_assets.py', 'fonttools_version': fontTools.__version__},
        'labels': output,
    }
    font.close()
    return (json.dumps(result, indent=2, ensure_ascii=False) + '\n').encode()


def original_wordmark(svg_path: Path | None) -> bytes:
    face_pdf = ROOT / 'hardware/enclosure/face-artwork.pdf'
    converted = svg_path.read_bytes() if svg_path else subprocess.run(
        ['pdftocairo', '-svg', str(face_pdf), '/dev/stdout'],
        check=True, capture_output=True).stdout
    converted_root = ET.fromstring(converted)
    candidates = [element for element in list(converted_root)
                  if element.tag == f'{{{SVG_NS}}}path'
                  and element.get('fill') == 'rgb(100%, 100%, 100%)']
    source = max(candidates, key=lambda element: len(element.get('d', '')))
    bounds = BoundsPen(None)
    parse_path(source.attrib['d'], bounds)
    if any(abs(actual - expected) > 0.001
           for actual, expected in zip(bounds.bounds, EXPECTED_LOGO_BOUNDS)):
        raise ValueError('Original logo bounds changed; inspect the source artwork before adopting it.')
    x_min, y_min, x_max, y_max = bounds.bounds
    # PDF export is portrait. Rotate -90 degrees, then crop to the logo bounds.
    # Keep all compound contours and their winding, including transparent counters.
    outline = SVGPathPen(None, ntos=lambda number: format(number, '.6f').rstrip('0').rstrip('.') or '0')
    parse_path(source.attrib['d'], TransformPen(outline, (0, -1, 1, 0, -y_min, x_max)))
    width, height = y_max - y_min, x_max - x_min
    ET.register_namespace('', SVG_NS)
    root = ET.Element(f'{{{SVG_NS}}}svg', {
        'viewBox': f'0 0 {width:.6f} {height:.6f}',
        'width': f'{width:.6f}', 'height': f'{height:.6f}',
        'role': 'img', 'aria-labelledby': 't3k-title t3k-description'})
    ET.SubElement(root, f'{{{SVG_NS}}}title', {'id': 't3k-title'}).text = 'Original pedal T3K wordmark'
    ET.SubElement(root, f'{{{SVG_NS}}}desc', {'id': 't3k-description'}).text = (
        'Exact compound white-ink logo from the original face artwork, rotated to read left-to-right. '
        'Transparent cutouts preserve the original outlined extrusion; use a dark background for '
        'the original white-face/dark-cutout appearance.')
    ET.SubElement(root, f'{{{SVG_NS}}}metadata').text = json.dumps({
        'source': 'hardware/enclosure/face-artwork.pdf',
        'source_sha256': sha256(face_pdf),
        'master': 'hardware/enclosure/t3k-pedal-face.ai',
        'master_sha256': sha256(ROOT / 'hardware/enclosure/t3k-pedal-face.ai'),
        'source_bounds_pdf_points': list(bounds.bounds),
        'normalization': 'Rotate -90 degrees and translate to origin; no path union or color flattening.',
        'fill_rule': 'nonzero', 'copyright': 'Copyright (c) 2026 TONE3000',
        'repository_license': 'MIT; see root LICENSE',
    }, sort_keys=True)
    ET.SubElement(root, f'{{{SVG_NS}}}path', {
        'id': 't3k-original-white-ink', 'fill': '#ffffff',
        'fill-rule': 'nonzero', 'd': outline.getCommands()})
    ET.indent(root)
    return ET.tostring(root, encoding='utf-8', xml_declaration=True) + b'\n'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', type=Path, default=FONT_DEFAULT,
                        help='Installed Arial Narrow regular font; never copied to the repository.')
    parser.add_argument('--face-svg', type=Path,
                        help='Optional pdftocairo SVG export of the tracked original face PDF.')
    parser.add_argument('--check', action='store_true', help='Compare expected assets without writing.')
    args = parser.parse_args()
    labels, condensed, compact = active_panel_labels()
    assets = {
        HERE / 'label-texts.json': (json.dumps(labels, indent=2) + '\n').encode(),
        HERE / 'arial-narrow-labels.json': typeset_labels(args.font, labels, condensed, compact),
        HERE / 't3k-pedal-wordmark.svg': original_wordmark(args.face_svg),
    }
    for path, data in assets.items():
        if args.check:
            if not path.exists() or path.read_bytes() != data:
                raise SystemExit(f'Out of date: {path.relative_to(ROOT)}')
            print(f'Checked {path.relative_to(ROOT)}')
        else:
            path.write_bytes(data)
            print(f'Wrote {path.relative_to(ROOT)} ({len(data):,} bytes)')


if __name__ == '__main__':
    main()
