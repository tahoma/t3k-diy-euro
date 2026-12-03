// Usage: node render-dev-v1-routes.mjs BOARD KICAD_DRC_JSON OUTPUT_SVG
import { readFileSync, writeFileSync } from 'node:fs';

const [boardFile, reportFile, output] = process.argv.slice(2);
if (!boardFile || !reportFile || !output) {
    throw Error('Supply the source PCB, matching KiCad DRC JSON, and output SVG.');
}
const board = readFileSync(boardFile, 'utf8');
const report = JSON.parse(readFileSync(reportFile, 'utf8'));
const layers = new Map([
    ['F.Cu', '#f6847f'],
    ['In1.Cu', '#93d481'],
    ['In2.Cu', '#dcb795'],
    ['B.Cu', '#64b3ec'],
]);
const layerRoles = new Map([
    ['F.Cu', 'Components and signals'],
    ['In1.Cu', 'Ground'],
    ['In2.Cu', 'Power and ground fill'],
    ['B.Cu', 'Signals'],
]);
const groundColors = new Map([['/AGND', '#86cc90'], ['/DGND', '#74c8c4']]);
const airwire = '#ffce6d';

function forms(source, tag) {
    const pattern = new RegExp(`^[ \\t]*\\(${tag}\\b`, 'gm');
    const tokens = /"(?:[^"\\]|\\.)*"|[()]/g;
    return [...source.matchAll(pattern)].map(match => {
        tokens.lastIndex = match.index;
        let depth = 0;
        for (let token = tokens.exec(source); token; token = tokens.exec(source)) {
            if (token[0] === '(') depth += 1;
            if (token[0] === ')' && --depth === 0) return source.slice(match.index, tokens.lastIndex);
        }
        throw Error(`Unbalanced ${tag} form`);
    });
}

function coords(form, property) {
    const match = form.match(new RegExp(`\\(${property} ([^)]*)\\)`));
    if (!match) throw Error(`Missing ${property} in ${form.slice(0, 80)}`);
    return match[1].split(/\s+/).map(Number);
}

function layerName(form) {
    return form.match(/\(layer "([^"]+)"\)/)?.[1];
}

function path(a, b, width) {
    return `<path d="M${a[0]},${a[1]} L${b[0]},${b[1]}" stroke-width="${width}"/>`;
}

function circle([x, y], radius) {
    return `<circle cx="${x}" cy="${y}" r="${radius}"/>`;
}

const outline = forms(board, 'gr_rect').filter(form => layerName(form) === 'Edge.Cuts');
if (outline.length !== 1) throw Error('Expected the single rectangular Dev v1 board edge.');
const [left, top] = coords(outline[0], 'start');
const [right, bottom] = coords(outline[0], 'end');

const traces = forms(board, 'segment').map(form => {
    const layer = layerName(form);
    if (!layers.has(layer)) throw Error(`Unknown copper layer ${layer}`);
    return [layer, path(coords(form, 'start'), coords(form, 'end'), coords(form, 'width')[0])];
});
const vias = forms(board, 'via').map(form => circle(coords(form, 'at'), coords(form, 'size')[0] / 2));
if (traces.length < 100) throw Error('Missing Dev v1 routes.');

const copperFills = new Map([...layers.keys()].map(layer => [layer, []]));
for (const zone of forms(board, 'zone')) {
    const net = zone.match(/\(net "([^"]+)"\)/)?.[1];
    for (const region of forms(zone, 'filled_polygon')) {
        const layer = layerName(region);
        const vertices = [...region.matchAll(/\(xy (\S+) ([^\s)]+)\)/g)];
        if (!copperFills.has(layer) || vertices.length < 3) {
            throw Error(`Unexpected filled polygon on ${layer}.`);
        }
        const outline = vertices.map(([, x, y]) => `${x},${y}`).join(' ');
        const fill = groundColors.get(net) ?? layers.get(layer);
        copperFills.get(layer).push(`<path d="M${outline}Z" fill="${fill}" fill-rule="evenodd"/>`);
    }
}

const holes = [];
const centers = [];
for (const footprint of forms(board, 'footprint')) {
    const [x, y, angle = 0] = coords(footprint, 'at');
    const a = angle * Math.PI / 180;
    for (const pad of forms(footprint, 'pad')) {
        const kind = pad.match(/\(pad "[^"]*" (thru_hole|np_thru_hole|smd)\b/)?.[1];
        if (!kind) continue;
        const [dx, dy] = coords(pad, 'at');
        const center = [
            Number((x + Math.cos(a) * dx + Math.sin(a) * dy).toFixed(5)),
            Number((y - Math.sin(a) * dx + Math.cos(a) * dy).toFixed(5)),
        ];
        const radius = Math.min(...coords(pad, 'size')) / 2;
        if (kind !== 'smd') holes.push(circle(center, coords(pad, 'drill').at(-1) / 2));
        centers.push(circle(center, radius));
    }
}
const unrouted = report.unconnected_items.flatMap(({ items }) => {
    if (items.length !== 2) throw Error('Expected KiCad to report unrouted endpoint pairs.');
    const [a, b] = items.map(({ pos }) => [pos.x, pos.y]);
    return [path(a, b, 0.4), circle(a, 0.55), circle(b, 0.55)];
});

function panel(x, y, width, selected, open = false) {
    const fills = selected.map(layer => (
        `<g opacity="${open ? '0.12' : selected.length === 1 ? '0.62' : '0.30'}">`
        + copperFills.get(layer).join('')
        + '</g>'
    )).join('');
    const layerGroups = selected.map(layer => (
        `<g stroke="${layers.get(layer)}" fill="none" stroke-linecap="round" opacity="${open ? '0.18' : '0.94'}">`
        + traces.filter(([name]) => name === layer).map(([, geometry]) => geometry).join('')
        + '</g>'
    )).join('');
    return `<svg x="${x}" y="${y}" width="${width}" height="${width * (bottom - top) / (right - left)}"
viewBox="${left} ${top} ${right - left} ${bottom - top}">
<rect x="${left}" y="${top}" width="${right - left}" height="${bottom - top}" fill="#1b2a37"/>
${fills}
<g fill="#68798a" opacity="${open ? '0.54' : '0.32'}">${centers.join('')}</g>
${layerGroups}
<g fill="#90a7bc" opacity="${open ? '0.22' : '0.50'}">${vias.join('')}</g>
<g fill="#182430" opacity="0.86">${holes.join('')}</g>
${open ? `<g stroke="${airwire}" fill="${airwire}" stroke-width="0">${unrouted.join('')}</g>` : ''}
</svg>`;
}
const allLayers = [...layers.keys()];
const aspect = (bottom - top) / (right - left);
const mainViewTop = 124;
const legendY = Math.ceil(mainViewTop + 942 * aspect + 35);
const layerTitleY = legendY + 42;
const layerViewTop = layerTitleY + 16;
const height = Math.ceil(layerViewTop + 458 * aspect + 28);
const layerViews = allLayers.map((layer, index) => {
    const x = 34 + index * 486;
    return `<text x="${x}" y="${layerTitleY}" fill="${layers.get(layer)}" font-size="25">${layer} · ${layerRoles.get(layer)}</text>`
        + panel(x, layerViewTop, 458, [layer]);
}).join('\n');
const layerKey = allLayers.map((layer, index) => (
    `<text x="${34 + 109 * index}" y="${legendY}" fill="${layers.get(layer)}">${layer}</text>`
)).join('');
const groundKey = [...groundColors].map(([net, color], index) => (
    `<text x="${520 + 148 * index}" y="${legendY}" fill="${color}">${net.slice(1)} fill</text>`
)).join('');
const connectivityCaption = unrouted.length
    ? 'Amber lines show the remaining KiCad airwires.'
    : 'KiCad reports every connection routed.';
const reviewCaption = unrouted.length ? `${unrouted.length} unrouted connections` : 'In1.Cu ground plane';
const reviewLayers = unrouted.length ? allLayers : ['In1.Cu'];
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1984" height="${height}" viewBox="0 0 1984 ${height}">
<rect width="1984" height="${height}" fill="#101a22"/>
<g fill="#edf4fa" font-family="Arial, sans-serif">
<text x="34" y="57" font-size="42" font-weight="bold">Dev v1 routing</text>
<text x="1950" y="55" text-anchor="end" font-size="23" fill="#b0c5d6">${right - left} × ${bottom - top} mm · four copper layers</text>
<text x="34" y="107" font-size="28">Routed copper</text>
<text x="1008" y="107" font-size="28" fill="${unrouted.length ? airwire : '#edf4fa'}">${reviewCaption}</text>
${panel(34, mainViewTop, 942, allLayers)}
${panel(1008, mainViewTop, 942, reviewLayers, Boolean(unrouted.length))}
<g font-size="22">
${layerKey}
${groundKey}
<text x="1008" y="${legendY}" fill="#b0c5d6">${connectivityCaption}</text>
</g>
${layerViews}
</g>
</svg>
`;
writeFileSync(output, svg);
console.log(`${traces.length} routed segments, ${vias.length} vias, ${unrouted.length / 3} airwires`);
