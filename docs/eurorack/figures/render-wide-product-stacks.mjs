#!/usr/bin/env node
// Render the widened #35 placement witness as assembled and exploded projections.
// Run node docs/eurorack/figures/render-wide-product-stacks.mjs [output-directory] [placement-json].
// SVG is the editable output. librsvg generates a matching PNG.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const repo = path.resolve(here, '../../..');
const output = path.resolve(process.argv[2] ?? here);
const panel = path.join(repo, 'hardware/panel/concept/wide-placement');
const placement = process.argv[3] ?? path.join(repo, 'hardware/eurorack/cv-placement/two-board/wide-placement.json');
const data = JSON.parse(readFileSync(placement, 'utf8'));
const centers = JSON.parse(readFileSync(path.join(panel, 'layout-centers.json'), 'utf8'));
const artwork = readFileSync(path.join(panel, 'wider-fronts.svg'), 'utf8');
const [datumX, datumY] = data.panelDatum;
const z = data.stack;
const toPanel = ([x, y]) => [x - datumX, y - datumY];
const toPanelBox = (box) => [...toPanel(box.slice(0, 2)), ...toPanel(box.slice(2, 4))];
const centerOf = ([x0, y0, x1, y1]) => [(x0 + x1) / 2, (y0 + y1) / 2];
const boundsSize = ([x0, y0, x1, y1]) => [x1 - x0, y1 - y0];
const kindFor = (id) => id === 'pot_preset' ? 'encoder' : id === 'display' ? 'display' : id === 'usb' ? 'usb'
    : id.startsWith('led_') ? 'led' : id.split('_')[0];
const variants = [{ id: 'mono', label: 'Mono' }, { id: 'stereo', label: 'Stereo' }]
    .map((variant) => {
        const layout = centers[variant.id];
        const controls = Object.entries(layout.centers).map(([id, [x_mm, y_mm]]) => ({ id, x_mm, y_mm,
            kind: kindFor(id), front_width_mm: centers.common.PROG_aperture_mm[1] }));
        const rack = centers.common.rack_mount;
        const rackSlots = rack.row_y_mm.flatMap((y, row) => layout.rack_slot_x_mm.map(x =>
            rackSlot(x - layout.width_mm / 2, y, layout.rack_slot_width_mm[row], rack.slot_height_mm)));
        return { ...variant, name: layout.panel_mark.name, controls, width: layout.width_mm, hp: layout.hp, rackSlots, progMount: {
            screw_pitch_mm: centers.common.PROG_screw_pitch_mm,
            illustrative_head_diameter_mm: centers.common.PROG_head_diameter_mm,
        }, board: data.boards[variant.id] };
    });
const processor = data.boards.processor;
const seedBox = toPanelBox(data.seed.box);
const [seedX, seedY] = centerOf(seedBox);
const [seedW, seedH] = boundsSize(seedBox);
const seedMouthY = seedBox[1] + 2.08;
const [coreW, coreH] = boundsSize(processor.outline);
assert.equal(variants[0].controls.find(({ id }) => id === 'pot_preset').x_mm, variants[0].width / 2);
assert(processor.packed.length > 0 && processor.packed.every(({ face }) => face === 'F'));
assert(variants.every(({ board }) => board.packed.length > 0));

const colors = { panel: '#25272b', io: '#246857', core: '#1d594b', seed: '#377c55',
    boardEdge: '#b99d60', shell: '#232830', metal: '#b7bfc4', gold: '#b49054',
    pad: '#b39655', neutral: '#455158', prog: '#338eb7', amber: '#a25931' };
const groupColors = { sel: '#d98960', sel_adc_guard: '#d98960', local_sel_power: '#b990cf', shared: '#aaa6d4', pot_refs: '#83bfa9' };
const n = (value) => Number(value.toFixed(3));
const esc = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;');
const label = (x, y, text, cls = 'body', attrs = '') =>
    `<text x="${x}" y="${y}" class="${cls}" ${attrs}>${esc(text)}</text>`;

// Extract complete groups, including nested paths from the original wordmarks.
function findGroups(source, attribute, value) {
    const starts = [...source.matchAll(new RegExp(`<g\\b[^>]*\\b${attribute}="${value}"[^>]*>`, 'g'))];
    return starts.map((match) => {
        const start = match.index;
        let opens = 0;
        for (const token of source.slice(start).matchAll(/<g\b[^>]*>|<\/g>/g)) {
            opens += token[0].startsWith('</') ? -1 : 1;
            if (opens === 0) return source.slice(start, start + token.index + token[0].length);
        }
        throw new Error(`Unclosed artwork group ${value}`);
    });
}

function faceInk(id) {
    const [group] = findGroups(artwork, 'id', id);
    assert(group, 'Missing artwork group ' + id);
    return ['panel-mark', 'audio-jack-art', 'gate-jack-art', 'encoder-upper-outline', 'panel-label']
        .flatMap((type) => findGroups(group, 'class', type)).join('');
}

function shade(hex, factor) {
    return '#' + hex.slice(1).match(/../g).map((v) => Math.min(255, Math.round(parseInt(v, 16) * factor))
        .toString(16).padStart(2, '0')).join('');
}

function rect(x, y, w, h) {
    return [[x - w / 2, y - h / 2], [x + w / 2, y - h / 2],
        [x + w / 2, y + h / 2], [x - w / 2, y + h / 2]];
}

function circle(x, y, diameter, segments = 24) {
    return Array.from({ length: segments }, (_, i) => {
        const angle = 2 * Math.PI * i / segments;
        return [x + diameter / 2 * Math.cos(angle), y + diameter / 2 * Math.sin(angle)];
    });
}

function rackSlot(x, y, width, height) {
    const radius = height / 2;
    const halfTravel = width / 2 - radius;
    return [1, -1].flatMap(side => Array.from({ length: 13 }, (_, i) => {
        const angle = -Math.PI / 2 + Math.PI * i / 12;
        return [x + side * (halfTravel + radius * Math.cos(angle)),
            y + side * radius * Math.sin(angle)];
    }));
}

function camera(origin, yaw, scale) {
    const c = Math.cos(yaw);
    const s = Math.sin(yaw);
    const pitch = .145;
    const lift = Math.cos(pitch);
    const tip = Math.sin(pitch);
    return {
        front: c > 0,
        project: ([x, y, depth]) => [origin[0] + scale * (c * x + s * depth),
            origin[1] + scale * (s * tip * x + lift * y - c * tip * depth)],
        distance: ([x, y, depth]) => -s * lift * x + tip * y + c * lift * depth,
        normal: [-s * lift, tip, c * lift],
    };
}

function scene(view) {
    const layers = [];
    const points = (coords) => coords.map(view.project).map((pair) => pair.map(n).join(',')).join(' ');
    const pathOn = (coords, color, attrs = '') =>
        `<polyline points="${points(coords)}" fill="none" stroke="${color}" ${attrs}/>`;
    function artworkAt(ink, depth, shiftX) {
        const [x, y] = view.project([shiftX, 0, depth]);
        const [xx, xy] = view.project([shiftX + 1, 0, depth]);
        const [yx, yy] = view.project([shiftX, 1, depth]);
        const a = [xx - x, xy - y, yx - x, yy - y, x, y].map(n).join(' ');
        return `<g transform="matrix(${a})">${ink}</g>`;
    }
    function solid(plan, z0, z1, color, options = {}) {
        const xy = (depth) => plan.map(([x, y]) => [x, y, depth]);
        const front = xy(z0);
        const rear = xy(z1);
        const boundary = options.edge ?? shade(color, .66);
        const thickness = options.stroke ?? .55;
        const facets = [];
        const alpha = options.opacity !== undefined ? ` opacity="${options.opacity}"` : '';
        const render = (vertices, fill) => `<polygon points="${points(vertices)}" fill="${fill}" stroke="${boundary}" stroke-width="${thickness}" stroke-linejoin="round"${alpha}/>`;
        for (let i = 0; i < plan.length; i++) {
            const next = (i + 1) % plan.length;
            const dx = plan[next][0] - plan[i][0];
            const dy = plan[next][1] - plan[i][1];
            if (dy * view.normal[0] - dx * view.normal[1] < -.001) {
                facets.push(render([front[i], front[next], rear[next], rear[i]], shade(options.side ?? color, .72 + .13 * dx / Math.hypot(dx, dy))));
            }
        }
        const vertices = view.front ? front : rear;
        if (options.holes?.length) {
            const depth = view.front ? z0 : z1;
            const holes = options.holes.map(hole => hole.map(([x, y]) => [x, y, depth]));
            const path = [vertices, ...holes].map(ring => `M${points(ring)}Z`).join('');
            facets.push(`<path d="${path}" fill="${color}" fill-rule="evenodd" stroke="${boundary}" stroke-width="${thickness}"/>`);
        } else {
            facets.push(render(vertices, color));
        }
        if (options.ink && view.front) facets.push(artworkAt(options.ink, z0 - .001, options.inkLeft));
        layers.push({ facets, order: options.order ?? 0,
            depth: vertices.reduce((sum, point) => sum + view.distance(point), 0) / vertices.length });
    }
    return { box: (x, y, w, h, ...rest) => solid(rect(x, y, w, h), ...rest),
        disk: (x, y, d, z0, z1, color, opt = {}) => solid(circle(x, y, d, opt.segments), z0, z1, color, opt),
        pathOn, view, solid,
        render: () => layers.sort((a, b) => b.order - a.order || b.depth - a.depth).flatMap(({ facets }) => facets).join('') };
}

function drawSite(view, site, surface, sign, order) {
    const [x1, y1, x2, y2] = site.box;
    const w = x2 - x1;
    const h = y2 - y1;
    const wide = w >= h;
    const library = site.package;
    const active = /SOIC|SOT-23|Panasonic|SOD-123|MiniMELF/.test(library);
    const tall = /Capacitor_THT/.test(library) ? 5.2 : /Panasonic/.test(library) ? 2.1
        : /SOIC/.test(library) ? 1.75 : active ? 1.1 : .58;
    const color = site.isNative || site.group === 'native' ? '#697b80' : groupColors[site.group] ?? (/^wiper_/.test(site.group) ? '#83bfa9' : '#75afc2');
    const x = (x2 + x1) / 2 - datumX;
    const y = (y2 + y1) / 2 - datumY;
    const copperZ = [surface, surface + sign * .06].sort((a, b) => a - b);
    const bodyZ = [surface + sign * .055, surface + sign * tall].sort((a, b) => a - b);
    view.box(x, y, w * .86, h * .78, ...copperZ, colors.pad, { order: order + .12, stroke: .12 });
    view.box(x, y, w * (wide ? .57 : .68), h * (wide ? .68 : .57), ...bodyZ,
        active ? shade(color, .76) : color, { order, stroke: .22 });
}

function frontControls(drawing, variant, offset, order) {
    for (const p of variant.controls) {
        const x = p.x_mm - variant.width / 2;
        const y = p.y_mm;
        const face = offset[0];
        const io = z.ioFront + offset[1];
        const front = order(0, -.6);
        const body = order(1, -.6);
        if (p.kind === 'pot' || p.kind === 'encoder') {
            const encoder = p.kind === 'encoder';
            drawing.box(x, y, encoder ? 11.7 : 11.35, encoder ? 13.75 : 9.5,
                io - (encoder ? 6 : 10), io, colors.shell, { order: body });
            drawing.disk(x, y, 12, face - .7, face, '#515157', { order: front });
            drawing.disk(x, y, 8.5, face - 7.2, face - .65, '#343840', { order: front - .2 });
            if (drawing.view.front) {
                const mark = encoder ?
                    '<path d="M-1.6 1.4A2.1 2.1 0 1 1 1.6 1.4l-.1-1.05m.1 1.05-1.1-.2" fill="none" stroke="#e5e8e9" stroke-width=".48"/>' :
                    '<path d="M0 -3.2v1.7" stroke="#e5e8e9" stroke-width=".6" stroke-linecap="round"/>';
                drawing.box(x, y, .1, .1, face - 7.26, face - 7.24, '#343840',
                    { order: front - .25, ink: `<g transform="translate(0 ${y})">${mark}</g>`, inkLeft: x, stroke: 0 });
            }
        } else if (['audio', 'cv', 'gate'].includes(p.kind)) {
            drawing.box(x, y + .75, 9, 10.5, io - 9, io, colors.shell, { order: body });
            drawing.disk(x, y, 7.8, face - 1.2, face, '#b4bbc2', { order: front, segments: 6 });
            drawing.disk(x, y, 4.2, face - 1.3, face - 1.15, '#383e46', { order: front - .15 });
            drawing.disk(x, y, 2.9, face - 1.34, face - 1.32, '#14191e', { order: front - .2, stroke: .16 });
        } else if (p.kind === 'toggle') {
            drawing.box(x, y, 8.5, 6.86, io - 8.9, io, colors.shell, { order: body });
            drawing.disk(x, y, 6.7, face - 1.2, face, colors.metal, { order: front, segments: 6 });
            drawing.disk(x, y - .7, 2.5, face - 6.5, face - 1.1, '#bcc5cc', { order: front - .2 });
        } else if (p.kind === 'led') {
            drawing.disk(x, y, 2.7, face - .55, face + .4, '#5da891', { order: front });
        } else if (p.kind === 'display') {
            drawing.box(x, y, 16, 8.5, io - 9.85, io, '#252b2e', { order: body });
            drawing.box(x, y, 16, 8.5, face - .04, face + .04, '#101c18',
                { order: front, ink: findGroups(artwork.split(`id="${variant.id}"`)[1], 'class', 'preset-readout')[0], inkLeft: -variant.width / 2 });
        } else if (p.kind === 'usb') {
            const length = p.front_width_mm;
            const { screw_pitch_mm: pitch, illustrative_head_diameter_mm: head } = variant.progMount;
            drawing.box(x, y, 4, length, face - .18, face + 1.75, '#b6bdc4', { order: front });
            drawing.box(x, y, 8, 14, face + z.panelRear, face + z.panelRear + 17, '#34444c', { order: order(0, .25) });
            drawing.box(x, y, 2.65, length - 1.7, face - .23, face - .16, '#141d25', { order: front - .2 });
            for (const screwY of [y - pitch / 2, y + pitch / 2]) {
                drawing.disk(x, screwY, head, face - .65, face, colors.metal, { order: front });
                drawing.disk(x, screwY, head * .35, face - .67, face - .65, colors.shell, { order: front - .1, segments: 6 });
            }
        }
    }
}

function perimeter(board) {
    return board.perimeter.map(toPanel);
}

const connectors = Object.entries(data.mating).map(([ref, center]) => ({
    ref, center: toPanel(center), width: ref === 'J1' ? 19.28 : 12.93, columns: ref === 'J1' ? 15 : 10,
}));
const service = processor.reserves.filter(({ ref, face }) => face === 'F' &&
    (ref.startsWith('Candidate PROG') || ref.startsWith('Wide panel PROG')));
const boardSide = { side: colors.boardEdge };
const male = 5.43, female = 4.57;
const mateColor = '#aa8245';

function drawMates(drawing, connectorsAt, depth, order, side) {
    const forward = side === 'core';
    const low = forward ? depth - male : depth;
    const high = forward ? depth : depth + female;
    for (const { center: [x, y], width, columns } of connectorsAt) {
        drawing.box(x, y, width, 5.08, low, high, '#424953', { order });
        for (let i = 0; i < columns; i++) {
            const px = x + (i - (columns - 1) / 2) * 1.27;
            for (const row of [-1.27, 1.27]) {
                const wireDepth = forward ? [low - 1.55, low] : [high, high + .15];
                drawing.box(px, y + row, .46, .46, ...wireDepth, colors.gold,
                    { order: order + (drawing.view.front ? -.1 : .1), stroke: .1 });
            }
        }
    }
}

function platedTails(drawing, fixed, surfaces, order) {
    for (const { face, tails, ref } of fixed) {
        if (!tails?.length || /^J[12]$/.test(ref)) continue;
        const sign = face === 'F' ? 1 : -1;
        const depth = surfaces[sign > 0 ? 1 : 0];
        const mount = [depth, depth + sign * .12].sort((a, b) => a - b);
        for (const box of tails) {
            const xy = centerOf(toPanelBox(box));
            const [w, h] = boundsSize(box);
            drawing.disk(...xy, Math.min(w, h) * .48, ...mount, colors.gold,
                { order: order(sign * .20), stroke: .12, segments: 8 });
        }
    }
}

function mounted(drawing, footprint, surfaces, order) {
    const { ref, face, package: library, box } = footprint;
    if (!box || /^J[123]$/.test(ref)) return;
    const [x, y] = centerOf(toPanelBox(box));
    const [w, h] = boundsSize(box);
    const sign = face === 'F' ? -1 : 1;
    const depth = surfaces[sign > 0 ? 1 : 0];
    const mount = (rise) => [depth, depth + sign * rise].sort((a, b) => a - b);
    const site = { order: order(sign * .45), stroke: .27 };
    if (/^TP|^NT|^J4$/.test(ref)) {
        if (/^TP/.test(ref)) drawing.disk(x, y, 1.5, ...mount(.12), colors.gold, site);
        else drawing.box(x, y, w * .65, h * .27, ...mount(.09), colors.gold, site);
    } else if (ref === 'U80') {
        drawing.box(x, y, 11.4, 8.6, ...mount(10.59), '#4b5558', site);
    } else if (ref === 'J5') {
        drawing.box(x, y, w - .5, h - .5, ...mount(9.18), '#3b454e', site);
        drawing.box(x, y, w - 3.5, h - 4.2, depth + 9.12, depth + 9.22, '#18242a',
            { order: order(.50), stroke: .2 });
    } else if (library.includes('CP_Radial')) {
        drawing.disk(x, y, Math.min(w, h) - .55, ...mount(5.35), '#2b4c59', site);
        const end = [depth + sign * 5.33, depth + sign * 5.40].sort((a, b) => a - b);
        drawing.disk(x, y, Math.min(w, h) - 1.05, ...end, '#bcc7c8',
            { order: order(sign * .52), stroke: .18 });
    } else if (library.includes('DO-41')) {
        drawing.box(x, y, Math.min(w, 3.0), Math.min(h, 5.3), ...mount(2.6), '#353a40', site);
    } else {
        drawing.box(x, y, w * .82, h * .82, ...mount(4.65), '#ac6245', site);
    }
}

function processorBoard(drawing, depth, order) {
    drawing.solid(perimeter(processor), ...depth, colors.core, { order: order(0), ...boardSide });
    drawMates(drawing, connectors, depth[0], order(-.72), 'core');
    platedTails(drawing, processor.fixed, depth, order);
    for (const fp of processor.fixed) mounted(drawing, fp, depth, order);
    for (const fp of processor.packed) drawSite(drawing, fp, depth[0], -1, order(-.34));
    const centers = data.seed.socketPads.map((box) => centerOf(toPanelBox(box)));
    const [first] = centers;
    const columns = Object.groupBy(centers, ([x]) => x.toFixed(4));
    assert.equal(Object.keys(columns).length, 2, String(first));
    for (const column of Object.values(columns)) {
        const x = column[0][0], ys = column.map(([, y]) => y);
        const top = Math.min(...ys), bottom = Math.max(...ys);
        drawing.box(x, (top + bottom) / 2, 2.45, bottom - top + 2.1,
            depth[1], depth[1] + 4.57, colors.shell, { order: order(.64) });
        for (const [, y] of column) {
            drawing.disk(x, y, .67, depth[1] + 4.56, depth[1] + 4.65, colors.gold,
                { order: order(.68), stroke: .11, segments: 9 });
        }
    }
}

function seedBoard(drawing, offset, order) {
    const depth = z.seedUnderside + offset;
    const surface = z.seedBoard + offset;
    for (const [[x1, y1], [x2, y2]] of [data.seed.socketPads.slice(0, 20), data.seed.socketPads.slice(20)]
        .map((row) => [row[0], row.at(-1)].map((box) => centerOf(toPanelBox(box))))) {
        drawing.box((x1 + x2) / 2, (y1 + y2) / 2, 2.15, Math.abs(y1 - y2) + 2.1,
            depth - 2.54, depth, '#41494b', { order: order(-.7) });
    }
    drawing.box(seedX, seedY, seedW, seedH, depth, surface, colors.seed,
        { order: order(0), ...boardSide });
    for (const pad of data.seed.socketPads) drawing.disk(...centerOf(toPanelBox(pad)), .9,
        surface, surface + .1, colors.gold, { order: order(.57), stroke: .10, segments: 10 });
    const device = (x, y, w, h, rise, color) => drawing.box(x, y, w, h, surface, surface + rise,
        color, { order: order(.35) });
    device(seedX, seedMouthY, 8.9, 5.6, z.seedMax - z.seedBoard, '#b1bdc1');
    device(seedX + .9, seedY - 9.3, 9, 9, 1.15, '#222a31');
    device(seedX - 1.95, seedY + 6.2, 8, 8, 1.1, '#242e34');
    device(seedX + 1.5, seedY + 17, 7, 6, .9, '#2b343a');
    device(seedX - 4.5, seedY - 15.8, 2.35, 3.4, 1.25, '#839594');
    device(seedX + 4.3, seedY - 15.8, 2.35, 3.4, 1.25, '#839594');
}

function serviceVolume(drawing, depth, order) {
    for (const { box } of service) {
        const [x, y] = centerOf(toPanelBox(box));
        drawing.box(x, y, ...boundsSize(box), ...depth, colors.prog, {
            order, stroke: .72, opacity: .31, edge: '#286179',
        });
    }
}

function stack(variant, origin, exploded) {
    const view = camera(origin, (exploded ? 134 : 53) * Math.PI / 180, exploded ? 3.28 : 3.49);
    const draw = scene(view);
    const offset = exploded ? [0, 38, 75, 112] : [0, 0, 0, 0];
    const order = (stage, local = 0) => (stage * 10 + local) * (view.front ? 1 : -1);
    const coreDepth = [z.processorFront + offset[2], z.processorRear + offset[2]];
    const ioDepth = [z.ioFront + offset[1], z.ioRear + offset[1]];

    draw.box(0, 64.25, variant.width, 128.5, 0, z.panelRear, colors.panel,
        { order: order(0), ink: faceInk(variant.id), inkLeft: -variant.width / 2, holes: variant.rackSlots });
    draw.solid(perimeter(variant.board), ...ioDepth, colors.io, { order: order(1), ...boardSide });
    frontControls(draw, variant, offset, order);
    platedTails(draw, [...variant.board.fixed, ...variant.board.packed], ioDepth, (value) => order(1, value));
    for (const part of variant.board.packed) {
        const sign = part.face === 'F' ? -1 : 1;
        drawSite(draw, part, ioDepth[sign > 0 ? 1 : 0], sign, order(1, .31 * sign));
    }
    drawMates(draw, connectors, ioDepth[1], order(1, .72), 'io');
    processorBoard(draw, coreDepth, (value) => order(2, value));
    seedBoard(draw, offset[3], (value) => order(3, value));

    let guides = '';
    if (exploded) {
        // The boxes show the through-board reservation and its margins, not a cable.
        serviceVolume(draw, [coreDepth[0] - 4, coreDepth[1] + 4], order(2, .85));
        for (const { ref, center: [x, y] } of connectors) {
            const a = [x, y, ioDepth[1] + female], b = [x, y, coreDepth[0] - male];
            const [tx, ty] = view.project([x, y, (a[2] + b[2]) / 2]);
            guides += draw.pathOn([a, b], mateColor, 'stroke-width="1.4" stroke-dasharray="5 3"');
            guides += label(n(tx - 8), n(ty - 8), ref, 'mate');
        }
        for (const [x, y] of [[seedX - 7.62, seedY - 19], [seedX + 7.62, seedY + 19]]) {
            guides += draw.pathOn([[x, y, coreDepth[1] + 4.57], [x, y, z.seedUnderside + offset[3] - 2.54]],
                '#839994', 'stroke-width=".85" stroke-dasharray="3 3"');
        }
    }
    return draw.render() + guides;
}

function processingDetail() {
    const view = camera([0, 0], 26 * Math.PI / 180, 3.57);
    const drawing = scene(view);
    processorBoard(drawing, [0, 1.6], (value) => value);
    serviceVolume(drawing, [-1.3, 2.9], -.86);
    return '<g transform="translate(57 866) rotate(-90)">' + drawing.render() + '</g>';
}

function swatch(x, y, fill, text) {
    return `<rect x="${x}" y="${y - 10}" width="13" height="10" rx="1.3" fill="${fill}"/>${label(x + 19, y, text, 'small')}`;
}

function ruler() {
    const barX = 634, baseY = 861, scale = 19.5;
    const x = (depth) => n(barX + scale * depth);
    const line = (a, b, y, color, extra = '') =>
        `<path d="M${x(a)},${y}H${x(b)}" stroke="${color}" ${extra}/>`;
    const block = (a, b, fill) =>
        `<rect x="${x(a)}" y="${baseY - 12}" width="${n(scale * (b - a))}" height="24" rx="1.7" fill="${fill}"/>`;
    const span = (a, b, y, text) => [
        line(a, b, y, '#718383', 'stroke-width="1.15"'),
        ...[a, b].map((v) => `<path d="M${x(v)},${y - 4}v8" stroke="#718383" stroke-width="1.15"/>`),
        label(x((a + b) / 2), y - 8, text, 'small', 'text-anchor="middle"'),
    ].join('');
    const tick = (depth, text) => label(x(depth), baseY + 29, text, 'depth', 'text-anchor="middle"');
    return [
        label(barX, 744, 'Nominal stack depth from visible face', 'subhead'),
        label(barX, 766, '1.6 mm boards · short-post Seed3 seat', 'small'),
        line(0, data.prog.frontBendZ[1], baseY, '#c5cdd0', 'stroke-width="2"'),
        block(0, z.panelRear, colors.panel),
        block(z.ioFront, z.ioRear, colors.io),
        block(z.processorFront, z.processorRear, colors.core),
        block(z.seedUnderside, z.seedBoard, colors.seed),
        span(z.panelRear, z.ioFront, 812, `${(z.ioFront - z.panelRear).toFixed(1)} mm`),
        span(z.ioRear, z.processorFront, 812, `${(z.processorFront - z.ioRear).toFixed(1)} mm`),
        span(z.processorRear, z.seedUnderside, 812, `${(z.seedUnderside - z.processorRear).toFixed(2)} mm`),
        tick(0, '0'),
        tick(z.ioFront, z.ioFront),
        tick(z.processorFront, z.processorFront),
        tick(z.seedUnderside, z.seedUnderside),
        tick(z.limit, z.limit),
        `<path d="M${x(z.limit)},798v79" stroke="${colors.amber}" stroke-width="1.6" stroke-dasharray="4 4"/>`,
        label(x(z.limit), 787, 'Depth target', 'depth', 'text-anchor="middle"'),
        line(...data.prog.heelZ, 830, colors.prog, 'stroke-width="4.5"'),
        line(...data.prog.frontBendZ, 844, colors.amber, 'stroke-width="2.6" stroke-dasharray="4 2"'),
        label(barX, 923, `Seed3 body ${z.seedMax} mm · PROG plug heel ${data.prog.heelZ.join('–')} mm estimated`, 'small'),
        label(barX, 945, `Front bend estimate ${data.prog.frontBendZ.join('–')} mm crosses the ${z.limit} mm target. Cable route and withdrawal remain open.`, 'small'),
    ].join('');
}

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="1590" height="1002" viewBox="0 0 1590 1002" role="img" aria-labelledby="title description">
<title id="title">${variants.map(({name}) => name).join(' and ')} stack-up mockups</title>
<desc id="description">The 8 HP Mono and 10 HP Stereo assemblies each show the front, I/O PCB, shared 39 by 113 millimeter Processing PCB and Seed3. Both I/O outlines include the same PROG socket notch. The exploded projections show the separate Processing USB withdrawal reserve. A detail shows the populated Processing face.</desc>
<style>
text{font-family:Arial,Helvetica,sans-serif;fill:#23333d}
.heading{font-size:34px;font-weight:700;letter-spacing:-.8px}
.lead{font-size:16px;fill:#4b626d}
.variant{font-size:25px;font-weight:700;letter-spacing:-.4px}
.caption,.small{font-size:13.5px;fill:#4b626d}
.view{font-size:15px;font-weight:700}
.subhead{font-size:17px;font-weight:700}
.mate{font-size:11px;font-weight:700;fill:#815c2f}
.depth{font-size:12.5px;font-variant-numeric:tabular-nums;fill:#4b626d}
</style>
<rect width="1590" height="1002" fill="#eef1f1"/>
${label(43, 48, variants.map(({name, label}) => name + ' ' + label).join(' and ') + ' · Wider stack-up', 'heading')}
${label(44, 74, `8 HP and 10 HP front ends share one ${coreW} × ${coreH} mm Processing PCB`, 'lead')}
${variants.map((variant, index) => {
    const x = 28 + index * 777;
    const rear = variant.board.packed.filter(({ face }) => face === 'B').length;
    const leaded = variant.board.packed.length - rear;
    const description = leaded ? `${rear} rear sites · ${leaded} through-hole capacitors on front` : `${rear} movable I/O sites · rear face`;
    return `<rect x="${x}" y="97" width="755" height="590" rx="9" fill="#f9fbfb" stroke="#d5dfe0"/>
${label(x + 22, 130, variant.name, 'variant')}
${label(x + 125, 130, `${variant.hp} HP · ${variant.label} · ${variant.width.toFixed(2)} mm faceplate`, 'caption')}
<path d="M${x + 23},146H${x + 732}" stroke="#d9e2e3"/>
${label(x + 111, 171, 'Assembled · front', 'view', 'text-anchor="middle"')}
${label(x + 508, 171, 'Exploded · rack', 'view', 'text-anchor="middle"')}
${stack(variant, [x + 100, 189], false)}
${stack(variant, [x + 319, 190], true)}
${[['Faceplate', 319], ['I/O PCB', 440], ['Processing', 552], ['Seed3', 646]]
        .map(([name, column]) => label(x + column, 643, name, 'small', 'text-anchor="middle"')).join('')}
${label(x + 24, 671, description, 'small')}`;
}).join('')}
<rect x="28" y="706" width="1532" height="264" rx="9" fill="#f9fbfb" stroke="#d5dfe0"/>
${label(53, 744, 'Shared Processing · populated I/O face', 'subhead')}
${label(53, 766, `${processor.packed.length} movable sites · SMT assembled on this face`, 'small')}
${processingDetail()}
${ruler()}
${swatch(54, 950, colors.io, 'I/O PCB')}${swatch(136, 950, colors.core, 'Processing PCB')}${swatch(278, 950, colors.seed, 'Seed3')}${swatch(356, 950, colors.prog, 'PROG service reserve')}
${label(1557, 988, 'Placement and mechanical envelopes · #35 / #20 / #21', 'small', 'text-anchor="end"')}
</svg>\n`;

mkdirSync(output, { recursive: true });
const basename = path.join(output, 'wide-product-stacks');
writeFileSync(`${basename}.svg`, svg);
execFileSync('rsvg-convert', ['-w', '2700', '-o', `${basename}.png`, `${basename}.svg`]);
