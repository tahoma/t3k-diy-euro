// Usage: node product-v1-dual-land-study.mjs REPOSITORY OUTPUT_DIRECTORY [OFFSETS_JSON]
// OFFSETS_JSON maps board and resistor to an optional whole-site shift, or a chip-only shift.
// Examples are {"mono":{"R22":[0,1]}} and {"mono":{"R22":{"chipOffset":[0.19,0.65]}}}.
// Each trial adds a hand-solder mask opening and two 0.20 mm same-net ties.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { basename, dirname, join, resolve } from 'node:path';
const [repoArg, outputArg, offsetsArg] = process.argv.slice(2);
if (!repoArg || !outputArg) throw Error('Supply the repository and trial output directory.');
const repo = resolve(repoArg);
const output = resolve(outputArg);
const offsets = offsetsArg ? JSON.parse(readFileSync(offsetsArg, 'utf8')) : {};
const trialBases = join(repo, 'build/eurorack-cv-fit/bases');
const hardware = join(repo, 'hardware/eurorack');
const sources = {
    processor: join(hardware, 'processor/t3k-euro-processor.kicad_pcb'),
    mono: join(hardware, 'mono-v1-io/t3k-euro-mono-v1-io.kicad_pcb'),
    stereo: join(trialBases, 'stereo-base.kicad_pcb'),
};
const ledgers = {
    stereo: JSON.parse(readFileSync(join(trialBases, 'stereo-base.json'), 'utf8')),
};
const axial = 'Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal';
const footprintPattern = /^\t\(footprint "([^"]+)"[\s\S]*?^\t\)/gm;
const graphicPattern = /^\t\t\(fp_(rect|line)[\s\S]*?^\t\t\)\n/gm;
const thruPadPattern = /^\t\t\(pad "([12])" thru_hole[\s\S]*?^\t\t\)/gm;
const posePattern = /^\t\t\(at (\S+) (\S+?)(?: (\S+))?\)$/m;
const number = value => Number(value.toFixed(6));
const uuidPattern = /^(.{8})(.{4})(.{4})(.{4})(.{12})$/;
const uuid = input => createHash('md5').update(input).digest('hex').replace(uuidPattern, '$1-$2-$3-$4-$5');
const partRef = block => block.match(/\(property "Reference" "([^"]+)"/)?.[1];
const append = (block, contents) => block.slice(0, -2) + contents + '\t)';
const land = [1.30, 1.75];
const axialDistance = [2.26, 5.36];
const roundrectRatio = 0.192308;

function boardPosition([x, y, angle], [dx, dy]) {
    const theta = angle * Math.PI / 180;
    const c = Math.cos(theta);
    const s = Math.sin(theta);
    return [number(x + c * dx + s * dy), number(y - s * dx + c * dy)];
}

function buildTrial(name, original) {
    const ties = [];
    const sites = [];
    const parked = new Set(ledgers[name]?.unplaced_schematic_references ?? []);
    const trial = original.replace(footprintPattern, (block, lib) => {
        if (lib !== axial) return block;
        const ref = partRef(block);
        if (!ref) throw Error(`Missing ref for ${name} axial footprint`);
        if (parked.has(ref)) return block;
        const [, sx, sy, angle = '0'] = block.match(posePattern);
        const adjustment = offsets[name]?.[ref];
        const [dx, dy] = Array.isArray(adjustment) ? adjustment : adjustment?.siteOffset ?? [0, 0];
        const chipOffset = adjustment?.chipOffset ?? [0, 0];
        const pose = [number(Number(sx) + dx), number(Number(sy) + dy), Number(angle)];
        const copper = block.match(/^\t\t\(layer "([FB]\.Cu)"\)$/m)?.[1];
        if (!copper) throw Error(`Missing copper side for ${name} ${ref}`);
        const side = copper[0];
        const pads = [...block.matchAll(thruPadPattern)].sort((a, b) => a[1].localeCompare(b[1]));
        if (pads.length !== 2) throw Error(`Unexpected axial lands for ${name} ${ref}`);
        const coords = pads.map(([pad]) => {
            const [, x, y] = pad.match(/\(at ([-\d.]+) ([-\d.]+)/);
            return [Number(x), Number(y)];
        });
        const [a, b] = coords;
        const span = Math.hypot(b[0] - a[0], b[1] - a[1]);
        if (Math.abs(span - 7.62) > 1e-6) throw Error(`Wrong axial pitch for ${name} ${ref}`);
        const direction = [(b[0] - a[0]) / span, (b[1] - a[1]) / span];
        const padAngle = number(pose[2] - Math.atan2(direction[1], direction[0]) * 180 / Math.PI);
        let tied = 0;
        const additions = pads.map(([pad, index], i) => {
            const local = a.map((value, k) => number(value + direction[k] * axialDistance[i] + chipOffset[k]));
            const net = pad.match(/\(net "(?:\\.|[^"\\])*"\)/)?.[0];
            const suffix = `${name}-${ref}-${index}`;
            if (net) {
                const start = boardPosition(pose, coords[i]).join(' ');
                const end = boardPosition(pose, local).join(' ');
                ties.push(`\n\t(segment (start ${start}) (end ${end}) (width 0.2) (layer "${copper}") ${net} (uuid "${uuid(suffix + '-tie')}"))`);
                tied++;
            }
            return `\t\t(pad "${index}" smd roundrect (at ${local.join(' ')} ${padAngle})\n\t\t\t(size ${land.join(' ')}) (layers "${copper}" "${side}.Mask") (roundrect_rratio ${roundrectRatio})\n\t\t\t${net ?? ''} (uuid "${uuid(suffix + '-land')}")\n\t\t)\n`;
        });
        if (tied !== 2) throw Error(`Expected two netted ties for ${name} ${ref}`);
        sites.push({ ref, side, originalCenter: [Number(sx), Number(sy)], fittedCenter: pose.slice(0, 2), chipOffset, tied });
        const shifted = dx || dy ? block.replace(posePattern, `\t\t(at ${pose.join(' ')})`) : block;
        const edited = adjustment?.r22Courtyard ? shifted.replace(graphicPattern, (graphic, shape) => {
            if (shape === 'line' && graphic.includes('(start 0.54 1.37)')
                && graphic.includes('(end 7.08 1.37)') && graphic.includes('(layer "B.SilkS")')) return '';
            if (shape === 'rect' && graphic.includes('(layer "B.CrtYd")')) {
                return graphic.replace('(start -1.05 1.5)', '(start -1.05 1.78)');
            }
            return graphic;
        }) : shifted;
        return append(edited, additions.join(''));
    });
    return {
        pcb: trial.replace(/\n\)\s*$/, ties.join('') + '\n)\n'),
        sites,
        traceCount: ties.length,
    };
}

function materialize(name, source, pcb, variant) {
    const directory = join(output, name, variant);
    mkdirSync(directory, { recursive: true });
    const ext = '.kicad_pcb';
    const stem = basename(source, ext);
    const projectSource = source.replace(ext, '.kicad_pro');
    const boardPath = join(directory, stem + ext);
    writeFileSync(boardPath, pcb);
    writeFileSync(join(directory, stem + '.kicad_pro'), readFileSync(projectSource));
    const libraryTable = name === 'stereo' ? join(hardware, 'mono-v1-io/fp-lib-table')
        : join(dirname(source), 'fp-lib-table');
    if (existsSync(libraryTable)) {
        writeFileSync(join(directory, 'fp-lib-table'), readFileSync(libraryTable, 'utf8')
            .replaceAll('${KIPRJMOD}', dirname(libraryTable)));
    }
    const reportPath = join(directory, 'drc.json');
    execFileSync('kicad-cli', ['pcb', 'drc', '--format', 'json', '--output', reportPath, boardPath],
        { stdio: 'inherit' });
    return JSON.parse(readFileSync(reportPath, 'utf8'));
}

function count(items) {
    const result = {};
    for (const { severity, type } of items) {
        const key = `${severity}/${type}`;
        result[key] = (result[key] ?? 0) + 1;
    }
    return result;
}

function difference(before, after) {
    const counts = new Map();
    const signature = v => JSON.stringify([v.type, v.severity, v.description,
        (v.items ?? []).map(i => [i.description, i.uuid, i.pos]).sort()]);
    for (const item of before) {
        const key = signature(item);
        counts.set(key, (counts.get(key) ?? 0) + 1);
    }
    return after.filter(item => {
        const key = signature(item);
        if (!counts.get(key)) return true;
        counts.set(key, counts.get(key) - 1);
        return false;
    });
}

const result = {};
for (const [name, source] of Object.entries(sources)) {
    if (process.env.T3K_DUAL_STUDY_BOARD && process.env.T3K_DUAL_STUDY_BOARD !== name) continue;
    const original = readFileSync(source, 'utf8');
    const trial = buildTrial(name, original);
    const baseline = materialize(name, source, original, 'baseline');
    const dual = materialize(name, source, trial.pcb, 'dual');
    const additions = difference(baseline.violations, dual.violations);
    const removed = difference(dual.violations, baseline.violations);
    result[name] = {
        source, sites: trial.sites, traces: trial.traceCount,
        drc: { baseline: count(baseline.violations), dual: count(dual.violations),
            added: count(additions), removed: count(removed),
            unconnected: [baseline.unconnected_items.length, dual.unconnected_items.length] },
        addedGeometry: additions.filter(v => !v.type.startsWith('lib_')),
    };
}
writeFileSync(join(output, 'report.json'), JSON.stringify(result, null, 2) + '\n');
for (const [name, {sites, traces, drc}] of Object.entries(result)) {
    console.log(name, {sites: sites.length, traces, added: drc.added, removed: drc.removed,
        unconnected: drc.unconnected});
}
