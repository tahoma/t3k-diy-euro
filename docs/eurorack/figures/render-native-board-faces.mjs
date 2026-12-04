#!/usr/bin/env node
// Render bare and assembled PCB faces from the current native KiCad layouts.
// For a single board, pass its ID after the optional KiCad 3D model directory.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { kicadModelDirectory, nativeBoards, prepareNativeBoard } from './export-native-board-models.mjs';

const [output, models, boardId] = process.argv.slice(2);
if (!output || process.argv.length > 5) {
    throw Error('Usage: node render-native-board-faces.mjs OUTPUT_DIRECTORY [KICAD_3D_MODEL_DIRECTORY] [BOARD]');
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
    const [width, height, zoom] = benchBoard ? [2240, 1680, 0.96] : [1152, 2208, 0.70];
    // KiCad top and bottom are its F.Cu and B.Cu face views. Omitting
    // --perspective and --rotate keeps every view orthographic and face-on.
    // Basic lighting leaves the board outline and reference marks clear.
    execFileSync('kicad-cli', [
        'pcb', 'render', '--width', String(width), '--height', String(height),
        '--side', side, '--background', 'transparent', '--quality', 'basic',
        '--use-board-stackup-colors', '--zoom', String(zoom), '-o', file, board,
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

try {
    mkdirSync(destination, { recursive: true });
    for (const { id, project } of boards) {
        const temporary = join(work, id);
        const source = readFileSync(prepareNativeBoard(project, temporary, modelDirectory), 'utf8');
        const bare = join(temporary, 'bare.kicad_pcb');
        const assembled = join(temporary, 'assembled.kicad_pcb');
        // Remove model records only. The bare view keeps copper, silkscreen,
        // solder mask and holes from the native board. Render-only Dev v1
        // socket models remain visible at their separately fitted positions.
        writeFileSync(bare, withoutModels(source));
        writeFileSync(assembled, source.replace(/^\t\(footprint [\s\S]*?^\t\)$/gm, footprint =>
            /^\t\t\(attr [^)\n]*\bdnp\b/m.test(footprint) ? withoutModels(footprint) : footprint));
        const views = [];
        for (const [population, board] of [['bare', bare], ['assembled', assembled]]) {
            for (const [face, side] of [['front', 'top'], ['back', 'bottom']]) {
                const name = `${id}-${population}-${face}`;
                const file = join(temporary, `${name}.png`);
                views.push({ name, file, ...renderFace(board, file, side, id) });
            }
        }
        // Use the same crop on all four views of a board. Keep the parts, lands,
        // and fine orientation marks at their native render resolution.
        const left = Math.min(...views.map(view => view.left));
        const top = Math.min(...views.map(view => view.top));
        const right = Math.max(...views.map(view => view.right));
        const bottom = Math.max(...views.map(view => view.bottom));
        const crop = `${right - left}x${bottom - top}+${left}+${top}`;
        for (const view of views) {
            const file = join(destination, `${view.name}.webp`);
            execFileSync('magick', [
                view.file, '-crop', crop, '+repage', '-bordercolor', 'none', '-border', '16',
                '-define', 'webp:lossless=true', '-define', 'webp:method=6', file,
            ]);
            assert(statSync(file).size > 0, `Missing board face: ${file}`);
            console.log(file);
        }
    }
} finally {
    rmSync(work, { recursive: true, force: true });
}
