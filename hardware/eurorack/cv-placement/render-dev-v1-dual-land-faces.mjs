// Pass `capacitors` for the footprint review sheet. The `selector` and `breakouts`
// views also take a JSON silkscreen clearance report.
import { readFileSync, writeFileSync } from 'node:fs';

const [input, output, section, silkReport] = process.argv.slice(2);
if (!input || !output) throw Error('Supply a native Dev v1 PCB and an output SVG.');

function readBoard(path) {
    const source = readFileSync(path, 'utf8');
    const stack = [[]];
    for (const [token] of source.matchAll(/"(?:[^"\\]|\\.)*"|[^\s()]+|[()]/g)) {
        if (token === '(') {
            const node = [];
            stack.at(-1).push(node);
            stack.push(node);
        } else if (token === ')') {
            if (stack.length === 1) throw Error('Unexpected closing parenthesis in PCB.');
            stack.pop();
        } else {
            stack.at(-1).push(token.startsWith('"') ? JSON.parse(token) : token);
        }
    }
    if (stack.length !== 1 || stack[0][0]?.[0] !== 'kicad_pcb') {
        throw Error('Expected a parsed KiCad PCB.');
    }
    return stack[0][0];
}

const board = readBoard(input);
const forms = (node, key) => node.filter(item => Array.isArray(item) && item[0] === key);
const form = (node, key) => forms(node, key)[0];
const value = (node, key) => form(node, key)?.[1];
const numbers = (node, key) => form(node, key)?.slice(1).map(Number);
const precision = number => Number(number.toFixed(4));
const pathPoints = points => points.map(point => point.map(precision).join(',')).join(' ');
const xml = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

function localPosition([x, y, angle = 0], [dx, dy]) {
    const a = angle * Math.PI / 180;
    return [x + Math.cos(a) * dx + Math.sin(a) * dy, y - Math.sin(a) * dx + Math.cos(a) * dy];
}

const outlines = forms(board, 'gr_rect').filter(item => value(item, 'layer') === 'Edge.Cuts');
if (outlines.length !== 1) throw Error('Expected the rectangular Dev v1 board outline.');
const [left, top] = numbers(outlines[0], 'start');
const [right, bottom] = numbers(outlines[0], 'end');
const boardView = [left, top, right - left, bottom - top];

function readFootprint(footprint) {
    const ref = forms(footprint, 'property').find(property => property[1] === 'Reference')?.[2];
    if (!ref) throw Error('A footprint lacks a reference.');
    const pose = numbers(footprint, 'at');
    const pads = forms(footprint, 'pad').map(item => {
        const [dx, dy, angle = 0] = numbers(item, 'at');
        const layers = form(item, 'layers')?.slice(1) ?? [];
        return {
            ref, number: item[1], type: item[2], shape: item[3], angle,
            center: localPosition(pose, [dx, dy]),
            size: numbers(item, 'size'),
            layers: new Set(layers),
            drill: form(item, 'drill')?.slice(1).filter(field => Number.isFinite(Number(field))).map(Number),
            round: Number(value(item, 'roundrect_rratio') ?? 0.25),
            net: value(item, 'net'),
        };
    });
    const holes = pads.filter(pad => pad.type === 'thru_hole');
    const alternate = pads.filter(pad => pad.type === 'smd'
        && holes.some(hole => hole.number === pad.number && hole.net === pad.net));
    const axialDiode = /:D_DO-?(35|41)_/.test(footprint[1]);
    const type = /^R\d+$/.test(ref) ? 'resistor' : /^C\d+$/.test(ref) ? 'capacitor'
        : axialDiode ? 'diode' : null;
    const dual = type && holes.length === 2
        && holes.every(hole => alternate.some(pad => pad.number === hole.number));
    if (dual) {
        for (const pad of alternate) pad.option = type;
        for (const pad of holes) pad.option = 'paired-hole';
    }
    return { ref, pads, dual, type };
}

const footprints = forms(board, 'footprint').map(readFootprint);
const allPads = footprints.flatMap(({ pads }) => pads);
const tracks = forms(board, 'segment').map(track => ({
    a: numbers(track, 'start'), b: numbers(track, 'end'),
    layer: value(track, 'layer'), width: numbers(track, 'width')[0],
}));
const vias = forms(board, 'via').map(via => ({
    center: numbers(via, 'at'), size: numbers(via, 'size')[0],
}));

const colors = {
    substrate: '#163538',
    outline: '#5d7b7f',
    track: '#557772',
    plated: '#b69861',
    paired: '#e1bc6f',
    resistor: '#f29fa3',
    capacitor: '#7cdddf',
    diode: '#c8a8ff',
    other: '#66878a',
    drill: '#101a21',
    edge: '#739a99',
    ink: '#eef2f4',
    quiet: '#a7bec2',
};

function padOn(pad, face) {
    const mask = `${face}.Mask`;
    return pad.layers.has('*.Mask') || pad.layers.has(mask);
}

function rect(width, height, rx, fill, className) {
    return `<rect x="${precision(-width / 2)}" y="${precision(-height / 2)}" width="${width}" height="${height}" rx="${precision(rx)}" fill="${fill}" class="${className}"/>`;
}

function padShape(pad, face) {
    if (!padOn(pad, face)) return '';
    const [width, height] = pad.size;
    const center = pad.center.map(precision).join(' ');
    const options = `transform="translate(${center}) rotate(${-pad.angle})"`;
    const fill = colors[pad.option] ?? colors.other;
    const rx = pad.shape === 'rect' ? 0
        : pad.shape === 'roundrect' ? pad.round * Math.min(width, height)
            : Math.min(width, height) / 2;
    if (pad.type === 'smd') return `<g ${options}>${rect(width, height, rx, fill, 'land')}</g>`;
    if (!pad.drill?.length) return '';
    const [holeWidth, holeHeight = holeWidth] = pad.drill;
    const drill = rect(holeWidth, holeHeight, Math.min(holeWidth, holeHeight) / 2, colors.drill, 'hole');
    if (pad.type === 'np_thru_hole') return `<g ${options}>${drill}</g>`;
    const annulus = pad.option === 'paired-hole' ? colors.paired : colors.plated;
    return `<g ${options}>${rect(width, height, rx, annulus, 'annulus')}${drill}</g>`;
}

function inside([x, y], [left, top, width, height], margin = 0) {
    return x > left - margin && x < left + width + margin
        && y > top - margin && y < top + height + margin;
}

function panel(x, y, width, view, face, highlight = null, assembly = null) {
    const [xmin, ymin, w, h] = view;
    const height = width * h / w;
    const mirror = face === 'B' ? `translate(${2 * xmin + w} 0) scale(-1 1)` : '';
    const selectedTracks = tracks.filter(track => track.layer === `${face}.Cu`
        && (inside(track.a, view, 32) || inside(track.b, view, 32)));
    const paths = selectedTracks.map(track => `<path d="M${pathPoints([track.a, track.b])}" stroke-width="${track.width}"/>`).join('');
    const points = vias.filter(via => inside(via.center, view, 1)).map(via => {
        const [cx, cy] = via.center.map(precision);
        return `<circle cx="${cx}" cy="${cy}" r="${via.size / 2}"/>`;
    }).join('');
    const selectedPads = allPads.filter(pad => inside(pad.center, view, 4));
    const pads = selectedPads.map(pad => padShape(pad, face)).join('');
    let annotations = '';
    if (assembly) {
        const outlines = assembly.obstacles.map(({ points, kind }) =>
            `<polygon points="${pathPoints(points)}" fill="${kind === 'fitted module' ? '#d1ebbf' : 'none'}" fill-opacity=".16" stroke="${colors.quiet}" stroke-width=".075" stroke-dasharray=".27 .19"/>`).join('');
        const glyphs = assembly.labels.flatMap(({ strokes }) => strokes.map(([a, b, radius]) =>
            `<path d="M${pathPoints([a, b])}" stroke-width="${precision(2 * radius)}"/>`)).join('');
        const marks = forms(board, 'gr_line').filter(line => value(line, 'layer') === `${face}.SilkS`)
            .map(line => ({
                a: numbers(line, 'start'), b: numbers(line, 'end'),
                width: numbers(form(line, 'stroke'), 'width')[0],
            }))
            .filter(line => inside(line.a, view, 2) || inside(line.b, view, 2))
            .map(({ a, b, width }) => `<path d="M${pathPoints([a, b])}" stroke-width="${width}"/>`).join('');
        annotations = outlines
            + `<g stroke="${colors.ink}" fill="none" stroke-linecap="round">${glyphs}${marks}</g>`;
    }
    const box = highlight ? `<rect x="${highlight[0]}" y="${highlight[1]}" width="${highlight[2]}" height="${highlight[3]}" fill="none" stroke="${colors.edge}" stroke-dasharray="1.15 0.85" stroke-width="0.35"/>` : '';
    return `
<svg x="${x}" y="${y}" width="${width}" height="${height}" viewBox="${view.join(' ')}">
<rect x="${xmin}" y="${ymin}" width="${w}" height="${h}" fill="${colors.substrate}"/>
<g transform="${mirror}">
<g stroke="${colors.track}" fill="none" opacity="0.44" stroke-linecap="round">${paths}</g>
<g fill="${colors.track}" opacity="0.6">${points}</g>
${pads}
${box}
${annotations}
</g>
<rect x="${xmin + .17}" y="${ymin + .17}" width="${w - .34}" height="${h - .34}" fill="none" stroke="${colors.outline}" stroke-width=".32"/>
</svg>`;
}

function faceCounts(face) {
    const selected = footprints.filter(footprint => footprint.dual
        && footprint.pads.some(pad => pad.option === footprint.type && padOn(pad, face)));
    return ['resistor', 'capacitor', 'diode'].map(type => selected.filter(item => item.type === type).length);
}

function key(x, y, type, label) {
    if (type === 'paired') {
        return `<circle cx="${x + 7}" cy="${y - 6}" r="8" fill="${colors.paired}"/>
<circle cx="${x + 7}" cy="${y - 6}" r="3.5" fill="${colors.drill}"/><text x="${x + 25}" y="${y}">${xml(label)}</text>`;
    }
    return `<rect x="${x}" y="${y - 13}" width="16" height="13" rx="3" fill="${colors[type]}"/>
<text x="${x + 25}" y="${y}">${xml(label)}</text>`;
}

const viewWidth = 856;
const xFront = 32;
const xBack = 926;
const viewY = 156;
const viewHeight = viewWidth * boardView[3] / boardView[2];
const fitY = viewY + viewHeight + 96;
const details = [249, 88.5, 29, 27];
const detailHeight = 329;
const detailWidth = detailHeight * details[2] / details[3];
const totalHeight = Math.ceil(fitY + detailHeight + 34);
const [frontR, frontC, frontD] = faceCounts('F');
const [backR, backC, backD] = faceCounts('B');
const allR = footprints.filter(item => item.dual && item.type === 'resistor').length;
const allC = footprints.filter(item => item.dual && item.type === 'capacitor').length;
if (allR < 1 || allC < 1) throw Error('No native resistor or capacitor options could be verified.');

if (section === 'capacitors') {
    const columns = 7;
    const cellWidth = 220;
    const cellHeight = 160;
    const width = columns * cellWidth + 48;
    const capacitors = footprints.filter(footprint => footprint.dual && footprint.type === 'capacitor')
        .sort((a, b) => Number(a.ref.slice(1)) - Number(b.ref.slice(1)));
    const height = Math.ceil(capacitors.length / columns) * cellHeight + 135;
    const cells = capacitors.map(({ ref, pads }, index) => {
        const leads = pads.filter(pad => pad.type === 'thru_hole')
            .sort((a, b) => Number(a.number) - Number(b.number));
        const lands = pads.filter(pad => pad.option === 'capacitor')
            .sort((a, b) => Number(a.number) - Number(b.number));
        const [[ax, ay], [bx, by]] = leads.map(pad => pad.center);
        const origin = [(ax + bx) / 2, (ay + by) / 2];
        const distance = Math.hypot(bx - ax, by - ay);
        const u = [(bx - ax) / distance, (by - ay) / distance];
        const angle = Math.atan2(u[1], u[0]) * 180 / Math.PI;
        const align = pad => {
            const [x, y] = pad.center.map((coordinate, axis) => coordinate - origin[axis]);
            return { ...pad, center: [x * u[0] + y * u[1], y * u[0] - x * u[1]], angle: pad.angle + angle };
        };
        const pair = lands.map(align);
        const [[x1, y1], [x2, y2]] = pair.map(pad => pad.center);
        if (Math.abs(x1 - x2) >= 0.01 || pair.some(pad => !padOn(pad, 'F'))) {
            throw Error(`${ref} needs a perpendicular front-facing SMT pair.`);
        }
        const offset = Math.hypot(x1 + x2, y1 + y2) > 0.004;
        const x = 26 + (index % columns) * cellWidth;
        const y = 112 + Math.floor(index / columns) * cellHeight;
        const geometry = [...leads.map(align), ...pair].map(pad => padShape(pad, 'F')).join('');
        return `
<rect x="${x}" y="${y}" width="${cellWidth - 9}" height="${cellHeight - 9}" rx="5" fill="${colors.substrate}"/>
<text x="${x + 13}" y="${y + 26}" fill="${colors.ink}" font-size="19" font-weight="700">${ref}</text>
${offset ? `<text x="${x + cellWidth - 20}" y="${y + 26}" text-anchor="end" fill="${colors.quiet}" font-size="15">Offset can lands</text>` : ''}
<svg x="${x + 16}" y="${y + 34}" width="177" height="112" viewBox="-5 -6.3 14 15.7">
<path d="M-3 0 H7" fill="none" stroke="${colors.paired}" stroke-width=".09" stroke-dasharray=".28 .20"/>
<path d="M${precision(x1)} ${precision(Math.min(y1, y2) - 1.1)} V${precision(Math.max(y1, y2) + 1.1)}" fill="none" stroke="${colors.capacitor}" stroke-width=".09" stroke-dasharray=".28 .20"/>
${geometry}
</svg>`;
    });
    writeFileSync(output, `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title">
<title id="title">Dev v1 capacitor footprint review</title>
<rect width="${width}" height="${height}" fill="#102025"/>
<g font-family="Arial, Helvetica, sans-serif">
<text x="26" y="49" fill="${colors.ink}" font-size="36" font-weight="700">Dev v1 capacitor footprint review</text>
<text x="26" y="82" fill="${colors.quiet}" font-size="19">${capacitors.length} native footprints at one scale · lead-hole axes turned horizontal for comparison</text>
<g fill="${colors.ink}" font-size="19">${key(width - 520, 82, 'paired', 'Leaded holes')}${key(width - 340, 82, 'capacitor', 'Front SMT pads')}</g>
${cells.join('\n')}
</g></svg>\n`);
    process.exit(0);
}

if (section === 'breakouts') {
    if (!silkReport) throw Error('Supply the silkscreen clearance report for this board.');
    const report = JSON.parse(readFileSync(silkReport, 'utf8'));
    const refs = new Set(['J8', 'J9', 'JP2']);
    const assembly = {
        labels: report.labels.filter(({ side, ref }) => side === 'F' && refs.has(ref)),
        obstacles: report.obstacles.filter(({ side, ref, kind }) =>
            side === 'F' && (refs.has(ref) || kind === 'fitted module')),
    };
    if (assembly.labels.length !== refs.size) throw Error('Expected three printed breakout references.');
    const points = assembly.obstacles.flatMap(item => item.points);
    const xs = points.map(([x]) => x);
    const ys = points.map(([, y]) => y);
    const xmin = Math.max(left, Math.floor(Math.min(...xs) - 4));
    const ymin = Math.max(top, Math.floor(Math.min(...ys) - 3));
    const view = [xmin, ymin, Math.ceil(Math.max(...xs) + 4 - xmin), Math.ceil(Math.max(...ys) + 3 - ymin)];
    const contentWidth = Math.min(724, Math.round(920 * view[2] / view[3]));
    const height = Math.ceil(132 + contentWidth * view[3] / view[2]);
    const diagram = [
        `<svg xmlns="http://www.w3.org/2000/svg" width="780" height="${height}" viewBox="0 0 780 ${height}" role="img" aria-labelledby="title">`,
        '<title id="title">Dev v1 Seed3 bench breakouts</title>',
        `<rect width="780" height="${height}" fill="#102025"/>`,
        '<g fill="' + colors.ink + '" font-family="Arial, Helvetica, sans-serif">',
        '<text x="28" y="47" font-size="33" font-weight="700">Dev v1 Seed3 bench breakouts</text>',
        '<text x="28" y="77" font-size="19" fill="' + colors.quiet + '">Fitted Seed3 projection shaded · header courtyards dashed</text>',
        panel((780 - contentWidth) / 2, 104, contentWidth, view, 'F', null, assembly),
        '</g></svg>',
    ].join('\n');
    writeFileSync(output, diagram);
    process.exit(0);
}

if (section === 'selector') {
    if (!silkReport) throw Error('Supply the silkscreen clearance report for this board.');
    const report = JSON.parse(readFileSync(silkReport, 'utf8'));
    const selector = ref => /^(R4[012]|R30[3-9]|R31[0-5])$/.test(ref);
    const assembly = {
        labels: report.labels.filter(({ side, ref }) => side === 'F' && selector(ref)),
        obstacles: report.obstacles.filter(({ side, ref }) => side === 'F' && selector(ref)),
    };
    const view = [93, 32, 34, 37];
    if (assembly.labels.length !== 16) throw Error('Expected all 16 printed Panel ID references.');
    const diagram = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="780" height="920" viewBox="0 0 780 920" role="img" aria-labelledby="title">',
        '<title id="title">Dev v1 Panel ID resistor lands</title>',
        '<rect width="780" height="920" fill="#102025"/>',
        '<g fill="' + colors.ink + '" font-family="Arial, Helvetica, sans-serif">',
        '<text x="28" y="47" font-size="33" font-weight="700">Dev v1 Panel ID resistor bank</text>',
        '<text x="28" y="77" font-size="19" fill="' + colors.quiet + '">Printed references and bank outline in white · courtyards dashed</text>',
        panel(28, 104, 724, view, 'F', null, assembly),
        '</g></svg>',
    ].join('\n');
    writeFileSync(output, diagram);
    process.exit(0);
}
if (section) throw Error('Unknown view: ' + section);

const out = `<svg xmlns="http://www.w3.org/2000/svg" width="1814" height="${totalHeight}" viewBox="0 0 1814 ${totalHeight}" role="img" aria-labelledby="title description">
<title id="title">Dev v1 dual-land PCB review</title>
<desc id="description">Component face and mirrored rear copper of the same native KiCad board, with two enlarged SEL.CV views.</desc>
<rect width="1814" height="${totalHeight}" fill="#102025"/>
<g fill="${colors.ink}" font-family="Arial, Helvetica, sans-serif">
<text x="32" y="60" font-size="42" font-weight="700">Dev v1 dual-land PCB review</text>
<text x="1782" y="57" text-anchor="end" fill="${colors.quiet}" font-size="23">${boardView[2]} × ${boardView[3]} mm · actual KiCad lands</text>
<text x="32" y="102" fill="${colors.quiet}" font-size="22">${allR} resistor sites · ${allC} capacitor sites · ${frontD + backD} axial diode sites · fit one part per designator</text>
<g font-size="24" font-weight="700">
<text x="${xFront}" y="143">Front component face</text>
<text x="${xBack}" y="143">Rear copper</text>
</g>
<g fill="${colors.quiet}" font-size="19" text-anchor="end">
<text x="${xFront + viewWidth}" y="143">SMT options · ${frontR} R / ${frontC} C / ${frontD} D</text>
<text x="${xBack + viewWidth}" y="143">SMT options · ${backR} R / ${backC} C / ${backD} D</text>
</g>
${panel(xFront, viewY, viewWidth, boardView, 'F', details)}
${panel(xBack, viewY, viewWidth, boardView, 'B', details)}
<g font-size="19">
${key(32, viewY + viewHeight + 38, 'resistor', 'Resistor SMT lands')}
${key(284, viewY + viewHeight + 38, 'capacitor', 'Capacitor SMT lands')}
${key(546, viewY + viewHeight + 38, 'diode', 'Diode SMT lands')}
${key(780, viewY + viewHeight + 38, 'paired', 'Plated through-hole at a dual-land site')}
${key(1210, viewY + viewHeight + 38, 'other', 'Other copper shown for context')}
</g>
<g font-size="19" fill="${colors.quiet}">
<text x="32" y="${fitY - 16}">SEL.CV · Front detail</text>
<text x="${xBack}" y="${fitY - 16}">SEL.CV · Rear copper detail</text>
</g>
${panel(xFront, fitY, detailWidth, details, 'F')}
${panel(xBack, fitY, detailWidth, details, 'B')}
<g font-size="20" fill="${colors.quiet}">
<text x="420" y="${fitY + 45}">Colored pads mark the native solder-mask</text>
<text x="420" y="${fitY + 72}">openings for the alternate SMT parts.</text>
<text x="1326" y="${fitY + 45}">Rear copper is shown as viewed</text>
<text x="1326" y="${fitY + 72}">from the solder side.</text>
</g>
</g>
</svg>
`;
writeFileSync(output, out);
console.log(`${allR} resistor, ${allC} capacitor and ${frontD + backD} axial diode sites. Front ${frontR}/${frontC}/${frontD}; back ${backR}/${backC}/${backD}.`);
