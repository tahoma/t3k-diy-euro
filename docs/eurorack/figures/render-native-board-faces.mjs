#!/usr/bin/env node
// Render orthographic PCB faces or assembled isometrics from native KiCad layouts.
// For a single board, pass its ID after the optional KiCad 3D model directory.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { kicadModelDirectory, nativeBoards, prepareNativeBoard } from './export-native-board-models.mjs';

const args = process.argv.slice(2);
const isometric = args.includes('--isometric');
const [output, models, boardId, ...extra] = args.filter(arg => arg !== '--isometric');
if (!output || extra.length) {
    throw Error('Usage: node render-native-board-faces.mjs [--isometric] OUTPUT_DIRECTORY [KICAD_3D_MODEL_DIRECTORY] [BOARD]');
}
const boards = boardId ? nativeBoards.filter(({ id }) => id === boardId) : nativeBoards;
assert(boards.length, `Unknown board ${boardId}. Use ${nativeBoards.map(({ id }) => id).join(', ')}.`);
const destination = resolve(output);
const modelDirectory = kicadModelDirectory(models);
const kicadEnv = { ...process.env, KICAD10_3DMODEL_DIR: modelDirectory };
const work = mkdtempSync(join(tmpdir(), 't3k-native-board-faces-'));

function withoutModels(board) {
    const stripped = board.replace(/^\t\t\(model [^\n]*(?:\n(?:\t{3,}[^\n]*\n)*\t\t\))?\n/gm, '');
    assert(!/^\s*\(model\b/m.test(stripped), 'Some KiCad model records could not be removed');
    return stripped;
}

function renderFace(board, file, side, id) {
    const benchBoard = id === 'dev-v1' || id === 'dev-v2';
    const [width, height, zoom] = isometric ?
        (benchBoard ? [2240, 1920, 0.82] : [1600, 2256, 0.68]) :
        (benchBoard ? [2240, 1680, 0.96] : [1152, 2208, 0.70]);
    // KiCad top and bottom correspond to F.Cu and B.Cu. Use its orthographic
    // projection throughout, tilting only the assembled isometrics.
    const camera = isometric ? ['--rotate', '326,0,23'] : [];
    execFileSync('kicad-cli', [
        'pcb', 'render', '--width', String(width), '--height', String(height),
        '--side', side, '--background', 'transparent', '--quality', 'basic',
        '--use-board-stackup-colors', '--zoom', String(zoom), ...camera, '-o', file, board,
    ], { env: kicadEnv });
    assert(statSync(file).size > 0, `Missing render: ${file}`);
    const [left, top, pixelsWide, pixelsTall] = execFileSync('magick', [
        file, '-alpha', 'extract', '-threshold', '0', '-trim', '-format', '%X %Y %w %h', 'info:',
    ], { encoding: 'utf8' }).trim().split(/\s+/).map(Number);
    const right = left + pixelsWide;
    const bottom = top + pixelsTall;
    assert(left > 0 && top > 0 && right < width && bottom < height && pixelsWide > 1 && pixelsTall > 1,
        `Empty or clipped board view: ${file}`);
    return { left, top, right, bottom };
}

function viewName(id, population, face) {
    if (!isometric) return `${id}-${population}-${face}`;
    if (id === 'processor') return face === 'front' ? 'processor-mating' : 'processor-seed';
    return face === 'front' ? id : `${id}-back`;
}

try {
    mkdirSync(destination, { recursive: true });
    for (const { id, project } of boards) {
        const temporary = join(work, id);
        const source = readFileSync(prepareNativeBoard(project, temporary, modelDirectory), 'utf8');
        const assembled = join(temporary, 'assembled.kicad_pcb');
        // Keep the fitted models, including Dev v1's sockets on DNP IC sites.
        writeFileSync(assembled, source.replace(/^\t\(footprint [\s\S]*?^\t\)$/gm, footprint =>
            /^\t\t\(attr [^)\n]*\bdnp\b/m.test(footprint) ? withoutModels(footprint) : footprint));
        const populations = [['assembled', assembled]];
        if (!isometric) {
            const bare = join(temporary, 'bare.kicad_pcb');
            // The bare view retains native copper, silkscreen, solder mask and holes.
            writeFileSync(bare, withoutModels(source));
            populations.unshift(['bare', bare]);
        }
        const views = [];
        for (const [population, board] of populations) {
            for (const [face, side] of [['front', 'top'], ['back', 'bottom']]) {
                const name = viewName(id, population, face);
                const file = join(temporary, `${name}.png`);
                views.push({ name, file, ...renderFace(board, file, side, id) });
            }
        }
        // Keep the same crop across a board's views and preserve the native
        // resolution of part bodies, lands and orientation marks.
        const left = Math.min(...views.map(view => view.left));
        const top = Math.min(...views.map(view => view.top));
        const right = Math.max(...views.map(view => view.right));
        const bottom = Math.max(...views.map(view => view.bottom));
        const crop = `${right - left}x${bottom - top}+${left}+${top}`;
        for (const view of views) {
            const file = join(destination, `${view.name}.${isometric ? 'png' : 'webp'}`);
            const options = isometric ? [] : ['-define', 'webp:lossless=true', '-define', 'webp:method=6'];
            execFileSync('magick', [
                view.file, '-crop', crop, '+repage', '-bordercolor', 'none', '-border', '16',
                ...options, file,
            ]);
            assert(statSync(file).size > 0, `Missing board face: ${file}`);
            console.log(file);
        }
    }
} finally {
    rmSync(work, { recursive: true, force: true });
}
