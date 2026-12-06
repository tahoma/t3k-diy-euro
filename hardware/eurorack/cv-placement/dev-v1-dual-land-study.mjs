// Usage: node dev-v1-dual-land-study.mjs INPUT_BOARD KICAD_MODELS OUTPUT_DIRECTORY [--native]
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const [source, modelDirectory, output] = process.argv.slice(2);
if (!source || !modelDirectory || !output) {
    throw new Error('Supply the Dev v1 board, KiCad models, and output directory.');
}
mkdirSync(output, { recursive: true });
const root = fileURLToPath(new URL('../../../', import.meta.url));
const activeBoard = join(root, 'hardware/eurorack/dev-v1/t3k-euro-dev-v1.kicad_pcb');
const seed = join(root, 'hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step');
const sourceBoard = readFileSync(source, 'utf8');
const nativeReview = process.argv.includes('--native');
// Use the BOM-specified SEL.CV diodes and precision resistors in either bench build.
const selSurfaceMount = new Set(['D1100', 'D1101', 'D1102', 'D1103', 'D1104', 'D1130', 'R1107', 'R1108']);
const native = sourceBoard.includes('"In1.Cu"') ? sourceBoard
    : sourceBoard.replace('\t\t(2 "B.Cu" signal)', '\t\t(4 "In1.Cu" signal)\n\t\t(6 "In2.Cu" signal)\n\t\t(2 "B.Cu" signal)');
const footprintPattern = /^\t\(footprint "([^"]+)"[\s\S]*?^\t\)/gm;
const padPattern = /^\t\t\(pad "([^"]+)" (thru_hole|smd)(?:[^\n]*\)\)$|[\s\S]*?^\t\t\))/gm;
const modelPattern = /^\t\t\(model (?:[^\n]*\)\)$|[\s\S]*?^\t\t\))\n?/gm;
const graphicPattern = /^\t\t\(fp_(?:rect|line|circle|arc|poly)[\s\S]*?^\t\t\)\n?/gm;
const powerCapacitorCenters = { C80: [1.4, -2], C81: [2.2, 2] };
const movedTrialSites = {
    CV01C02: [49.77, 115.27],
    CV02R02: [80.07, 139.30],
    CVSC03: [239.52, 96.77],
    CVXR21: [75.32, 50.30],
    CVXR29: [89.07, 38.30],
};
const sites = [];
const dipSites = new Map();
const ties = [];
let seedFound = false;

const packages = {
    'R_Axial_P7.62mm_or_1206': {
        kind: 'R', through: 'R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal',
        chip: 'R_1206_3216Metric', center: [3.81, 0], spacing: 1.55,
        land: [1.30, 1.75, 0.192308], courtyard: [4.90, 2.25], existing: true,
    },
    'R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal': {
        kind: 'R', chip: 'R_1206_3216Metric', center: [3.81, 0], spacing: 1.55,
        land: [1.30, 1.75, 0.192308], courtyard: [4.90, 2.25],
    },
    'R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal': {
        kind: 'R', chip: 'R_0805_2012Metric', center: [2.54, 0], spacing: 1.0,
        land: [1.20, 1.40, 0.208333], courtyard: [3.70, 1.90],
    },
    'C_Radial_P2.50mm_or_1206': {
        kind: 'C', through: 'C_Disc_D5.0mm_W2.5mm_P2.50mm', chip: 'C_1206_3216Metric',
        center: [1.25, 3.0], spacing: 1.5625, land: [1.325, 1.80, 0.188679],
        courtyard: [4.96, 2.30], existing: true,
    },
    'C_Disc_D5.0mm_W2.5mm_P2.50mm': {
        kind: 'C', chip: 'C_0603_1608Metric', center: [1.25, 0], spacing: 0.8625,
        land: [1.075, 0.95, 0.25], rotation: 90, courtyard: [3.30, 1.46], compact: true,
    },
    'C_Rect_L4.0mm_W2.5mm_P2.50mm': {
        kind: 'C', chip: 'C_0603_1608Metric', center: [1.25, 0], spacing: 0.8625,
        land: [1.075, 0.95, 0.25], rotation: 90, courtyard: [3.30, 1.46], compact: true,
    },
    'C_Rect_L7.0mm_W3.5mm_P5.00mm': {
        kind: 'C', chip: 'C_1206_3216Metric', center: [2.5, 0], spacing: 1.5625,
        land: [1.325, 1.80, 0.188679], rotation: 90, courtyard: [4.96, 2.30],
    },
    'CP_Radial_D5.0mm_P2.00mm': {
        kind: 'C', chip: 'CP_Elec_4x5.8', center: [1, 2], spacing: 1.8,
        land: [2.60, 1.60, 0.15625], courtyard: [6.70, 4.80],
    },
};

function packageOptions(part, ref) {
    const compactCap = part.match(/^(C_(?:Disc_D5\.0mm|Rect_L4\.0mm)_W2\.5mm_P2\.50mm)_or_0603_RightAngle$/);
    if (compactCap) {
        return {
            kind: 'C', through: compactCap[1], chip: 'C_0603_1608Metric',
            center: [1.25, 0], rotation: 90, existing: true,
        };
    }
    const shiftedResistor = part.match(/^R_Axial_P7\.62mm_or_(0603|1206)_(\dp\d+)_0_0$/);
    if (shiftedResistor) {
        const [, size, center] = shiftedResistor;
        return {
            kind: 'R', through: packages['R_Axial_P7.62mm_or_1206'].through,
            chip: size === '0603' ? 'R_0603_1608Metric' : 'R_1206_3216Metric',
            center: [Number(center.replace('p', '.')), 0], existing: true,
        };
    }
    const options = packages[part];
    if (!options) return undefined;
    if (/^CVXC0[1-4]$/.test(ref)) {
        return { ...options, chip: 'C_0805_2012Metric', spacing: 1.0375,
            land: [1.175, 1.45, 0.212766], courtyard: [3.76, 1.96] };
    }
    const center = powerCapacitorCenters[ref];
    return center ? { ...options, center } : options;
}

function formEnd(source, start) {
    const tokens = /"(?:[^"\\]|\\.)*"|[()]/g;
    tokens.lastIndex = start;
    let depth = 0;
    for (let token = tokens.exec(source); token; token = tokens.exec(source)) {
        if (token[0] === '(') depth += 1;
        if (token[0] === ')' && --depth === 0) return tokens.lastIndex;
    }
    throw Error('Unbalanced KiCad form in the render input');
}

function replaceForms(source, pattern, replacement) {
    const chunks = [];
    let from = 0;
    for (const match of source.matchAll(pattern)) {
        const end = formEnd(source, match.index);
        chunks.push(source.slice(from, match.index), replacement(source.slice(match.index, end), match[1]));
        from = end;
    }
    return chunks.join('') + source.slice(from);
}

function onFootprints(source, replacement) {
    return nativeReview
        ? replaceForms(source, /^[ \t]*\(footprint "([^"]+)"/gm, replacement)
        : source.replace(footprintPattern, replacement);
}

function hideModels(source) {
    return nativeReview ? replaceForms(source, /^[ \t]*\(model\b/gm, () => '') : source.replace(modelPattern, '');
}

function nativeOptions(block, part, ref) {
    const axialDiode = /^D_DO-?(35|41)_/.test(part) && part.includes('_or_');
    if (!/^[RC]\d+$/.test(ref) && !axialDiode) return undefined;
    const family = ref[0];
    const alternate = part.match(/_or_(0603|0805|1206|AlCanD5|SOD-123|SMF|FDLL3595_MiniMELF)(?:_|$)/)?.[1];
    if (!alternate) throw Error(`Unrecognized native alternate at ${ref} (${part})`);
    const pads = [...block.matchAll(/^[ \t]*\(pad "([^"]+)" (thru_hole|smd)\b/gm)]
        .map(match => [block.slice(match.index, formEnd(block, match.index)), match[1], match[2]]);
    const leaded = pads.filter(([, , kind]) => kind === 'thru_hole');
    const chips = pads.filter(([, , kind]) => kind === 'smd');
    if (leaded.length !== 2 || chips.length !== 2) throw Error(`Unexpected native pads on ${ref}`);
    const pad = (pair, pin) => {
        const match = pair.find(item => item[1] === pin);
        if (!match) throw Error(`Missing pad ${ref}.${pin}`);
        return match[0];
    };
    const center = block => block.match(/\(at ([-\d.]+) ([-\d.]+)/).slice(1).map(Number);
    const supply = block => block.match(/\(net ("[^"]+")\)/)?.[1];
    for (const pin of ['1', '2']) {
        const chip = pad(chips, pin);
        if (!chip.includes('(layers "F.Cu" "F.Mask")') || !supply(chip)
            || supply(chip) !== supply(pad(leaded, pin))) {
            throw Error(`Native paired lands disagree at ${ref}.${pin}`);
        }
    }
    const [a, b] = ['1', '2'].map(pin => center(pad(chips, pin)));
    const angle = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
    if (family === 'C') {
        const [u, v] = ['1', '2'].map(pin => center(pad(leaded, pin)));
        const dot = (b[0] - a[0]) * (v[0] - u[0]) + (b[1] - a[1]) * (v[1] - u[1]);
        if (Math.abs(dot) > 0.0001) throw Error(`Expected perpendicular capacitor lands at ${ref}`);
    }
    const chipNames = { '0603': '0603_1608Metric', '0805': '0805_2012Metric', '1206': '1206_3216Metric' };
    const diodeModels = {
        'SOD-123': 'D_SOD-123', SMF: 'Nexperia_CFP3_SOD-123W', FDLL3595_MiniMELF: 'D_MiniMELF',
    };
    const through = family === 'R' ? packages['R_Axial_P7.62mm_or_1206'].through
        : part.startsWith('C_Radial_') ? 'C_Disc_D5.0mm_W2.5mm_P2.50mm'
            : part.startsWith('CP_Radial_') ? 'CP_Radial_D5.0mm_P2.00mm' : part.split('_or_')[0];
    const attr = block.match(/\(attr ([^)]*)\)/)?.[1] ?? '';
    return {
        kind: family, through,
        chip: diodeModels[alternate] ?? (alternate === 'AlCanD5' ? 'CP_Elec_5x5.8' : `${family}_${chipNames[alternate]}`),
        center: a.map((value, index) => (value + b[index]) / 2),
        rotation: angle, existing: true, dnp: attr.split(' ').includes('dnp'),
    };
}

// Stock KiCad sockets match these pad rows and lengths. Scale their
// height to the candidate seating planes for the assembly preview.
// PRECI-DIP 110-87-304-41-001101 is 4.20 mm. The TE 2199298 ladder
// family (6/8/14/28 pins) is 5.10 mm. Pin tails remain representative.
// The stock socket's body seats an IC at z = 3.967 mm and the stock
// IC body's underside is at z = 0.380 mm.
const stockSocketSeat = 3.967;
const dipBodyUnderside = 0.38;

function nativeDip(block, library, ref) {
    if (!library.startsWith('Package_DIP:')) return;
    const packageMatch = library.match(/^Package_DIP:(DIP-(4|6|8|14|28)_W7\.62mm)$/);
    if (!packageMatch || !block.includes('(layer "F.Cu")')) {
        throw Error(`Unrecognized front DIP socket footprint at ${ref} (${library})`);
    }
    const [, filename, pinCount] = packageMatch;
    const pins = Number(pinCount);
    const pads = [...block.matchAll(/^[ \t]*\(pad "(\d+)" thru_hole\b/gm)]
        .map(match => {
            const pad = block.slice(match.index, formEnd(block, match.index));
            return [Number(match[1]), pad.match(/\(at ([-\d.]+) ([-\d.]+)/).slice(1).map(Number)];
        });
    const rows = pins / 2;
    if (pads.length !== pins || pads.some(([pin, [x, y]]) => {
        if (pin < 1 || pin > pins) return true;
        const left = pin <= rows;
        const row = left ? pin - 1 : pins - pin;
        return x !== (left ? 0 : 7.62) || Math.abs(y - 2.54 * row) > 0.00001;
    })) throw Error(`Socket pin coordinates disagree at ${ref}`);

    const modelPath = join(modelDirectory, 'Package_DIP.3dshapes');
    const installedIc = block.match(/\(attr [^)]*\bdnp\b/) === null;
    const socket = join(modelPath, `${filename}_Socket.step`);
    const ic = join(modelPath, `${filename}.step`);
    if (!existsSync(socket) || !existsSync(ic)) throw Error(`Missing socket or DIP model at ${ref}`);
    const seat = pins === 4 ? 4.20 : 5.10;
    return { ref, pins, installedIc, socket, ic, seat, location: placement(block) };
}

function addInside(block, contents) {
    return block.replace(/\n[ \t]*\)$/, contents + '\n\t)');
}

function number(value) {
    return Number(value.toFixed(5));
}

function placement(block) {
    const [, x, y, angle = '0'] = block.match(/^\t\t\(at (\S+) (\S+?)(?: (\S+))?\)$/m);
    return [Number(x), Number(y), Number(angle)];
}

function position([x, y, angle], [dx, dy]) {
    const theta = angle * Math.PI / 180;
    const c = Math.cos(theta);
    const s = Math.sin(theta);
    return [number(x + c * dx + s * dy), number(y - s * dx + c * dy)];
}

function addedLand(block, originalPads, options) {
    const [w, h, round] = options.land;
    const rotation = options.rotation ?? 0;
    const [x, y] = options.center;
    const pose = placement(block);
    const pads = [];
    for (const [index, [pad, pin]] of originalPads.entries()) {
        const offset = options.spacing * (index === 0 ? -1 : 1);
        const local = rotation ? [x, y + offset] : [x + offset, y];
        const net = pad.match(/\(net "([^"]+)"\)/)?.[1];
        const from = pad.match(/\(at ([-\d.]+) ([-\d.]+)/).slice(1).map(Number);
        pads.push(`\n\t\t(pad "${pin}" smd roundrect (at ${local.join(' ')} ${pose[2] + rotation})
\t\t\t(size ${w} ${h}) (layers "F.Cu" "F.Mask") (roundrect_rratio ${round})
\t\t\t${net ? `(net ${JSON.stringify(net)})` : ''}
\t\t)`);
        if (net) {
            ties.push(`\n\t(segment (start ${position(pose, from).join(' ')}) (end ${position(pose, local).join(' ')})
\t\t(width 0.20) (layer "F.Cu") (net ${JSON.stringify(net)}))`);
        }
    }
    const smallerPlatedPads = options.compact
        ? block.replace(padPattern, (pad, _pin, kind) => kind === 'thru_hole'
            ? pad.replace(/\(size [\d.]+ [\d.]+\)/, '(size 1.4 1.4)') : pad)
        : block;
    return addInside(smallerPlatedPads, pads.join(''));
}

function combinedCourtyard(block, options) {
    const points = [];
    for (const [item] of block.matchAll(graphicPattern)) {
        if (!item.includes('(layer "F.CrtYd")')) continue;
        const circle = item.match(/\(fp_circle\s+\(center ([-\d.]+) ([-\d.]+)\)\s+\(end ([-\d.]+) ([-\d.]+)\)/);
        if (circle) {
            const [x, y, endX, endY] = circle.slice(1).map(Number);
            const radius = Math.hypot(endX - x, endY - y);
            points.push([x - radius, y - radius], [x + radius, y + radius]);
            continue;
        }
        for (const [, x, y] of item.matchAll(/\((?:start|end|mid|xy) ([-\d.]+) ([-\d.]+)\)/g)) {
            points.push([Number(x), Number(y)]);
        }
    }
    if (!points.length) throw Error('Sample footprint lacks a readable courtyard.');
    const [cx, cy] = options.center;
    const [dx, dy] = options.rotation ? options.courtyard.toReversed() : options.courtyard;
    const minX = Math.min(cx - dx / 2, ...points.map(([x]) => x));
    const maxX = Math.max(cx + dx / 2, ...points.map(([x]) => x));
    const minY = Math.min(cy - dy / 2, ...points.map(([, y]) => y));
    const maxY = Math.max(cy + dy / 2, ...points.map(([, y]) => y));
    const plain = block.replace(graphicPattern,
        item => item.includes('(layer "F.CrtYd")') ? '' : item);
    return addInside(plain, `\n\t\t(fp_rect (start ${number(minX)} ${number(minY)}) (end ${number(maxX)} ${number(maxY)})
\t\t\t(stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd")
\t\t)`);
}

const board = onFootprints(native, (block, library) => {
    const ref = block.match(/\(property "Reference" "([^"]+)"/)[1];
    const part = library.split(':').at(-1);
    if (nativeReview) {
        const dip = nativeDip(block, library, ref);
        if (dip) dipSites.set(ref, dip);
    }
    const options = nativeReview ? nativeOptions(block, part, ref) : packageOptions(part, ref);
    if (nativeReview && !options?.existing) return block;
    if (!options) {
        if (/^(?:Resistor_THT|Capacitor_THT|T3K_Dev_Tuning):/.test(library)) {
            throw Error(`Unrepresented passive site ${ref} (${library})`);
        }
        return block;
    }
    const legs = [...block.matchAll(padPattern)].filter(([, , kind]) => kind === 'thru_hole');
    legs.sort((a, b) => Number(a[1]) - Number(b[1]));
    if (!nativeReview && (legs.length !== 2 || !block.includes('(layer "F.Cu")'))) {
        throw Error(`Unexpected ${ref} land pattern`);
    }
    const netted = nativeReview ? block.includes('(net "') : legs.every(([pad]) => pad.includes('(net "'));
    const newLocation = movedTrialSites[ref];
    if (newLocation) {
        if (legs.some(([pad]) => pad.includes('(net "'))) {
            throw Error(`Trial re-packing must not move the routed footprint ${ref}`);
        }
        block = block.replace(/^(\t\t\(at )[-\d.]+ [-\d.]+/m,
            (_at, prefix) => prefix + newLocation.join(' '));
    }
    sites.push({ ref, kind: options.kind, sourceFootprint: part, value: block.match(/\(property "Value" "([^"]+)"/)?.[1],
        through: options.through ?? part, smt: options.chip, netted, location: placement(block),
        ...(nativeReview ? { smtOffset: options.center, smtRotation: options.rotation, dnp: options.dnp } : {}),
    });
    if (options.existing) return block;
    return combinedCourtyard(addedLand(block, legs, options), options);
});
const copper = nativeReview ? sourceBoard : board.replace(/\n\)\s*$/, ties.join('') + '\n)\n');

function model(path, x, y, z, angle, scaleZ = 1) {
    if (!existsSync(path)) throw Error(`Missing STEP model ${path}`);
    return `\n\t\t(model ${JSON.stringify(path)}
\t\t\t(offset (xyz ${x} ${y} ${z}))
\t\t\t(scale (xyz 1 1 ${scaleZ}))
\t\t\t(rotate (xyz 0 0 ${angle}))
\t\t)`;
}

function assembly(variant) {
    if (variant === 'bare') return hideModels(copper);
    return onFootprints(copper, (block, library) => {
        const ref = block.match(/\(property "Reference" "([^"]+)"/)[1];
        if (ref === 'J3' && library.startsWith('T3K_Processor:Seed3_Socket')) {
            seedFound = true;
            return addInside(block, model(seed, 16.65, 1.45, 10.50, -180));
        }
        const dip = dipSites.get(ref);
        if (dip) {
            // KiCad otherwise hides the render-only empty socket along with its DNP IC.
            // The source footprint retains its DNP attribute.
            const socketed = hideModels(block).replace(/(\(attr [^)]*?) \bdnp\b/, '$1');
            const socket = model(dip.socket, 0, 0, 0, 0, number(dip.seat / stockSocketSeat));
            const ic = dip.installedIc
                ? model(dip.ic, 0, 0, number(dip.seat - dipBodyUnderside), 0) : '';
            return addInside(socketed, socket + ic);
        }
        const part = library.split(':').at(-1);
        const options = nativeReview ? nativeOptions(block, part, ref) : packageOptions(part, ref);
        if (!options || (nativeReview && !options.existing)) return block;
        const smt = variant === 'smt' || (nativeReview && selSurfaceMount.has(ref));
        if (nativeReview && options.dnp) return hideModels(block);
        if (nativeReview && !smt && hideModels(block) !== block) return block;
        const family = { R: 'Resistor', C: 'Capacitor', D: 'Diode' }[options.kind];
        const filename = smt ? options.chip : options.through ?? part;
        const path = resolve(modelDirectory, `${family}_${smt ? 'SMD' : 'THT'}.3dshapes`, `${filename}.step`);
        const [x, y] = smt ? options.center : [0, 0];
        const cleaned = hideModels(block);
        const populated = nativeReview ? cleaned : cleaned.replace(/(\(attr [^)]*)\bdnp\b/, '$1');
        return addInside(populated, model(path, x, -y, 0, smt ? options.rotation ?? 0 : 0));
    }).replaceAll('${KIPRJMOD}/', dirname(activeBoard) + '/');
}

const populated = nativeReview ? sites.filter(site => !site.dnp).length : sites.length;
const diodes = sites.filter(site => site.kind === 'D').length;
const fittedDips = [...dipSites.values()].filter(site => site.installedIc).length;
const modes = [
    ['bare', 'Bare board', 'All alternate lands exposed'],
    ['through-hole', 'Leaded-passive assembly', nativeReview
        ? 'Leaded options with the SEL.CV SMT baseline'
        : `Leaded models at ${populated} populated dual-land sites`],
    ['smt', nativeReview ? 'SMT alternate assembly' : 'SMT assembly', `SMT models at ${populated} populated dual-land sites`],
];
const render = !process.argv.includes('--boards-only');
for (const [variant] of modes) {
    const input = join(output, `dev-v1-dual-land-${variant}.kicad_pcb`);
    writeFileSync(input, assembly(variant));
    if (!render) continue;
    execFileSync('kicad-cli', [
        'pcb', 'render', '--width', '2000', '--height', '1500', '--side', 'top',
        '--zoom', '0.94', '--rotate', '-18,0,0', '--background', 'transparent',
        '--output', join(output, `dev-v1-dual-land-${variant}.png`), input,
    ]);
}
if (!seedFound) throw Error('Seed3 trial socket not found in the overlay.');
writeFileSync(join(output, 'dev-v1-dual-land-sites.json'), JSON.stringify(sites, null, 2) + '\n');
console.log(`Represented ${sites.length} dual-land sites; added ${ties.length} tentative same-pad copper links.`);
if (nativeReview) {
    const dipReport = [...dipSites.values()].map(({socket, ic, ...site}) => ({
        ...site, socket: socket.split('/').at(-1), ic: ic.split('/').at(-1),
    }));
    writeFileSync(join(output, 'dev-v1-dip-sites.json'), JSON.stringify(dipReport, null, 2) + '\n');
    console.log(`Represented ${dipSites.size} soldered DIP sockets and ${fittedDips} installed ICs in each assembly.`);
}

if (render) {
    const resistors = sites.filter(site => site.kind === 'R').length;
    const nativeOutline = sourceBoard.match(/\(gr_rect[\s]+\(start ([-\d.]+) ([-\d.]+)\)[\s]+\(end ([-\d.]+) ([-\d.]+)\)(?:(?!^\t\().)*?\(layer "Edge.Cuts"\)/ms);
    const boardSize = nativeReview && nativeOutline
        ? `${Number(nativeOutline[3]) - Number(nativeOutline[1])} × ${Number(nativeOutline[4]) - Number(nativeOutline[2])} mm`
        : '220 × 155 mm';
    const panels = modes.map(([variant, title, caption], index) => {
        const input = join(output, `dev-v1-dual-land-${variant}.png`);
        // Shared crop for the fixed 2000 × 1500 orthographic camera above.
        const image = execFileSync('magick', nativeReview
            ? [input, '-trim', '+repage', 'png:-']
            : [input, '-crop', '1430x982+281+247', '+repage', 'png:-'])
            .toString('base64');
        return `<g transform="translate(${30 + 855 * index},0)">
<text y="112" font-size="32">${title}</text>
<text y="144" font-size="22" fill="#49606a">${caption}</text>
<image y="164" width="800" height="550" href="data:image/png;base64,${image}"/>
</g>`;
    });
    const title = nativeReview ? 'Dev v1 board assembly' : 'Dev v1 full-CV dual-land placement trial';
    const footer = nativeReview
        ? `Both assemblies show Seed3 and ${dipSites.size} DIP sockets, with ${fittedDips} ICs installed. DNP dual-land sites stay empty.`
        : 'Both assemblies include Seed3, panel controls and test hardware. Trial placements include optional and unnetted CV parts.';
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="2580" height="770" viewBox="0 0 2580 770">
<rect width="2580" height="770" fill="#edf2f2"/>
<g fill="#1e2d34" font-family="Arial, sans-serif">
<text x="30" y="48" font-size="39">${title}</text>
<text x="2545" y="48" text-anchor="end" font-size="25" fill="#49606a">${resistors} resistors · ${sites.length - resistors - diodes} capacitors${diodes ? ` · ${diodes} axial diodes` : ''} · ${boardSize}</text>
<path d="M 858,83 V 714 M 1713,83 V 714" fill="none" stroke="#c4d0d3"/>
${panels.join('\n')}
<text x="30" y="744" font-size="22" fill="#49606a">${footer}</text>
</g>
</svg>
`;
    const preview = join(output, 'dev-v1-assembly-review.svg');
    writeFileSync(preview, svg);
    execFileSync('rsvg-convert', [preview, '--output', join(output, 'dev-v1-assembly-review.png')]);
    if (nativeReview) {
        execFileSync('kicad-cli', [
            'pcb', 'render', '--width', '1850', '--height', '1300', '--side', 'top',
            '--zoom', '2.30', '--pan', '-1.6,0.3,0', '--rotate', '-39,0,-8',
            '--background', 'transparent', '--output', join(output, 'dev-v1-dip-socket-detail.png'),
            join(output, 'dev-v1-dual-land-through-hole.kicad_pcb'),
        ]);
    }
}
