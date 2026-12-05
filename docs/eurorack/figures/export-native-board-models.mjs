#!/usr/bin/env node
// Export native board GLBs and the three J1/J2 trial assemblies.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const figures = dirname(fileURLToPath(import.meta.url));
const root = resolve(figures, '../../..');
const boardDirectory = join(root, 'hardware/eurorack');
export const nativeBoards = [
    { id: 'dev-v1', project: 'dev-v1' },
    { id: 'dev-v2', project: 'dev-v2' },
    { id: 'processor', project: 'processor' },
    { id: 'mono-io', project: 'mono-v1-io' },
    { id: 'stereo-io', project: 'stereo-v1-io' },
];
const assemblies = ['dev-v2-mated.glb', 'mono-mated.glb', 'stereo-mated.glb'];

export function kicadModelDirectory(requested) {
    const directory = resolve(requested || process.env.KICAD10_3DMODEL_DIR ||
        '/Applications/KiCad/KiCad.app/Contents/SharedSupport/3dmodels');
    assert(statSync(directory).isDirectory(), `Expected a KiCad model directory: ${directory}`);
    return directory;
}

function withSeed(board) {
    const seed = join(root, 'hardware/pcb/3d-models/ES_Daisy_Seed3_Rev5.step');
    assert(statSync(seed).isFile(), `Missing Seed3 model: ${seed}`);
    let sockets = 0;
    const fitted = board.replace(/^\t\(footprint [\s\S]*?^\t\)$/gm, footprint => {
        if (!footprint.startsWith('\t(footprint "T3K_Processor:Seed3_Socket_') ||
            !footprint.includes('(property "Reference" "J3"')) return footprint;
        sockets++;
        // Match the established nominal seat used by the Dev v1 assembly helper.
        return footprint.replace(/\n\t\)$/, [
            '',
            `\t\t(model ${JSON.stringify(seed)}`,
            '\t\t\t(offset (xyz 16.65 1.45 10.50))',
            '\t\t\t(scale (xyz 1 1 1))',
            '\t\t\t(rotate (xyz 0 0 -180))',
            '\t\t)',
            '\t)',
        ].join('\n'));
    });
    assert.equal(sockets, 1, 'Expected one native Processing Seed3 socket');
    return fitted;
}

export function prepareNativeBoard(project, temporary, modelDirectory) {
    const source = join(boardDirectory, project, `t3k-euro-${project}.kicad_pcb`);
    mkdirSync(temporary, { recursive: true });
    if (project === 'dev-v1') {
        const helper = join(boardDirectory, 'cv-placement/dev-v1-dual-land-study.mjs');
        execFileSync(process.execPath, [helper, source, modelDirectory, temporary, '--native', '--boards-only'],
            { stdio: 'inherit' });
        return join(temporary, 'dev-v1-dual-land-through-hole.kicad_pcb');
    }
    const localModels = readFileSync(source, 'utf8')
        .replace(/\(model "\$\{KIPRJMOD\}\/([^"]+)"/g, (_, file) =>
            `(model ${JSON.stringify(resolve(dirname(source), file))}`);
    const board = join(temporary, basename(source));
    writeFileSync(board, project === 'processor' ? withSeed(localModels) : localModels);
    return board;
}

function exportBoard(board, destination, env) {
    execFileSync('kicad-cli', [
        'pcb', 'export', 'glb', '--no-dnp', '--subst-models',
        '--include-silkscreen', '--user-origin', '114x22mm', '-o', destination, board,
    ], { env, stdio: 'inherit' });
    const glb = readFileSync(destination);
    assert(glb.length >= 28 && glb.toString('ascii', 0, 4) === 'glTF' &&
        glb.readUInt32LE(4) === 2 && glb.readUInt32LE(8) === glb.length,
        `Invalid GLB export: ${destination}`);
}

function main() {
    const args = process.argv.slice(2);
    const shortProgStudy = args.includes('--short-prog-study');
    const [output, models, ...extra] = args.filter(arg => arg !== '--short-prog-study');
    if (!output || extra.length) {
        throw Error('Usage: node export-native-board-models.mjs OUTPUT_DIRECTORY [KICAD_3D_MODEL_DIRECTORY] [--short-prog-study]');
    }
    const modelDirectory = kicadModelDirectory(models);
    const env = { ...process.env, KICAD10_3DMODEL_DIR: modelDirectory };
    const work = mkdtempSync(join(tmpdir(), 't3k-native-board-models-'));
    try {
        for (const { id, project } of nativeBoards) {
            const board = prepareNativeBoard(project, join(work, id), modelDirectory);
            if (shortProgStudy && project === 'processor') {
                execFileSync('python3', [join(figures, 'prog_cable_route.py'), '--processor-outline', board],
                    { stdio: 'inherit' });
            }
            exportBoard(board, join(work, `${id}.glb`), env);
        }
        execFileSync(process.execPath, [join(figures, 'assemble-native-kicad-glb.mjs'), work],
            { stdio: 'inherit' });

        const destination = resolve(output);
        mkdirSync(destination, { recursive: true });
        for (const file of [...nativeBoards.map(({ id }) => `${id}.glb`), ...assemblies]) {
            copyFileSync(join(work, file), join(destination, file));
        }
    } finally {
        rmSync(work, { recursive: true, force: true });
    }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
