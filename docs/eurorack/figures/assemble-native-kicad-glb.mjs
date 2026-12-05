#!/usr/bin/env node
// Compose the current mated trial from native KiCad GLB exports in one directory.
// Export each board with --user-origin 114x22mm into separate temporary directories.
// KiCad GLB maps board-right and board-down to X and Z in metres. Y is assembly depth
// with front copper upward. The product Processor sits behind the I/O board.
// On Dev v2 the Processor sits above the I/O board and turns 180° about PCB Y
// (glTF Z). This reflects board X around the common 114 mm export origin.
// Connector and Seed seating remain trial geometry. Add the fitted Seed to the
// Processor export before composition. See docs/eurorack/interboard-cv-review.md.
import assert from 'node:assert/strict';
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const directory = process.argv[2];
if (!directory || process.argv.length !== 3) {
    throw Error('Usage: node assemble-native-kicad-glb.mjs MODEL_DIRECTORY');
}

const GLB_MAGIC = 0x46546c67;
const JSON_CHUNK = 0x4e4f534a;
const BIN_CHUNK = 0x004e4942;
const boardThicknessM = 0.0016;
const nominalGapM = 0.010;
const productProcessorPose = { translation: [0, -0.0116, 0] };
const devV2ProcessorPose = {
    translation: [0, nominalGapM + 2 * boardThicknessM, 0],
    rotation: [0, 0, 1, 0],
};
const arrays = ['accessors', 'bufferViews', 'materials', 'meshes', 'nodes'];

function readNative(name) {
    const file = join(directory, name);
    const glb = readFileSync(file);
    assert(glb.length >= 28 && glb.readUInt32LE(0) === GLB_MAGIC, `${name}: invalid GLB`);
    assert.equal(glb.readUInt32LE(4), 2, `${name}: expected GLB version 2`);
    assert.equal(glb.readUInt32LE(8), glb.length, `${name}: invalid container length`);
    assert.equal(glb.readUInt32LE(16), JSON_CHUNK, `${name}: expected JSON chunk`);
    const binHeader = 20 + glb.readUInt32LE(12);
    assert(binHeader + 8 <= glb.length, `${name}: truncated JSON chunk`);
    assert.equal(glb.readUInt32LE(binHeader + 4), BIN_CHUNK, `${name}: expected BIN chunk`);
    const doc = JSON.parse(glb.toString('utf8', 20, binHeader));
    const data = glb.subarray(binHeader + 8);
    assert.equal(glb.readUInt32LE(binHeader), data.length, `${name}: invalid BIN length`);
    assert.match(doc.asset?.extras?.generator ?? '', /^KiCad /, `${name}: expected native KiCad export`);
    const supported = new Set([...arrays, 'asset', 'buffers', 'scene', 'scenes']);
    assert(Object.keys(doc).every(key => supported.has(key)), `${name}: unsupported glTF features`);
    assert(arrays.every(key => Array.isArray(doc[key])), `${name}: missing native glTF arrays`);
    const [buffer] = doc.buffers;
    assert.equal(doc.buffers.length, 1, `${name}: expected a single embedded buffer`);
    assert(!buffer.uri && buffer.byteLength % 4 === 0 && buffer.byteLength === data.length,
        `${name}: expected an unpadded embedded buffer aligned to 4 bytes`);
    const roots = doc.scenes[doc.scene ?? 0]?.nodes;
    assert(roots?.length, `${name}: missing scene roots`);
    return { name, doc, data, roots };
}

function assertRegistered(io, processor, processorPose) {
    for (const connector of ['J1', 'J2']) {
        const modelFor = source => {
            const matches = source.doc.nodes.filter(node => node.name === connector);
            assert.equal(matches.length, 1, `${source.name}: expected one ${connector} model`);
            const [model] = matches;
            assert(model.translation?.length === 3 && model.translation.every(Number.isFinite),
                `${source.name}: malformed ${connector} position`);
            return model;
        };
        const ioModel = modelFor(io);
        const processorModel = modelFor(processor);
        const [ioX, ioY, ioZ] = ioModel.translation;
        const [processorX, processorY, processorZ] = processorModel.translation;
        if (processorPose === devV2ProcessorPose) {
            const location = `${io.name}: ${connector}`;
            assert(Math.abs(ioX + processorX) < 1e-9 && Math.abs(ioZ - processorZ) < 1e-9,
                `${location} does not align after turning Processing about PCB Y at X=114 mm`);
            assert(ioY > 0 && processorY > 0, `${location} requires two front-mounted mating models`);
            const rowAxis = model => {
                const [rotationX, rotationY, rotationZ, rotationW] = model.rotation ?? [0, 0, 0, 1];
                // A flat front-mounted connector points along local GLB +Y.
                assert(rotationX ** 2 + rotationZ ** 2 < 1e-12,
                    `${location} has a mating model that points away from its front face`);
                return [1 - 2 * rotationY ** 2, -2 * rotationY * rotationW];
            };
            const [ioRowX, ioRowZ] = rowAxis(ioModel);
            const [processorRowX, processorRowZ] = rowAxis(processorModel);
            const rowDot = -ioRowX * processorRowX + ioRowZ * processorRowZ;
            assert(Math.abs(Math.abs(rowDot) - 1) < 1e-9,
                `${location} has mating connector rows at different angles`);
            // The native KiCad connector origins sit slightly beyond the bare laminate.
            const seatGap = processorPose.translation[1] - processorY - ioY;
            assert(Math.abs(seatGap - nominalGapM) < 0.000025,
                `${location} has a ${(seatGap * 1000).toFixed(3)} mm gap between model seats`);
        } else {
            assert.deepEqual([ioX, ioZ], [processorX, processorZ], `${io.name}: ${connector} does not align`);
            assert(ioY < 0 && processorY > 0, `${io.name}: ${connector} models must face the gap`);
        }
    }
}

function appendBoard(target, source, offset, name, pose) {
    const { doc } = source;
    const shifts = Object.fromEntries(arrays.map(key => [key, target[key].length]));
    const ref = (key, index) => {
        assert(Number.isInteger(index) && index >= 0 && index < doc[key].length,
            `${source.name}: invalid ${key} reference ${index}`);
        return index + shifts[key];
    };
    for (const view of doc.bufferViews) {
        const start = view.byteOffset ?? 0;
        assert(view.buffer === 0 && start >= 0 && start + view.byteLength <= source.data.length,
            `${source.name}: invalid buffer view`);
        target.bufferViews.push({ ...view, byteOffset: start + offset });
    }
    for (const accessor of doc.accessors) {
        assert(!accessor.sparse, `${source.name}: sparse accessors are unsupported`);
        target.accessors.push({ ...accessor, bufferView: ref('bufferViews', accessor.bufferView) });
    }
    target.materials.push(...doc.materials);
    for (const mesh of doc.meshes) {
        const primitives = mesh.primitives.map(primitive => {
            assert(!primitive.targets, `${source.name}: morph targets are unsupported`);
            const attributes = Object.fromEntries(Object.entries(primitive.attributes)
                .map(([attribute, index]) => [attribute, ref('accessors', index)]));
            const mapped = { ...primitive, attributes };
            if (primitive.indices !== undefined) mapped.indices = ref('accessors', primitive.indices);
            if (primitive.material !== undefined) mapped.material = ref('materials', primitive.material);
            return mapped;
        });
        target.meshes.push({ ...mesh, primitives });
    }
    for (const node of doc.nodes) {
        const mapped = { ...node };
        if (node.children) mapped.children = node.children.map(index => ref('nodes', index));
        if (node.mesh !== undefined) mapped.mesh = ref('meshes', node.mesh);
        target.nodes.push(mapped);
    }
    const wrapper = target.nodes.length;
    target.nodes.push({ name, ...pose, children: source.roots.map(index => ref('nodes', index)) });
    return wrapper;
}

function writeGlb(name, doc, binaries) {
    const json = Buffer.from(JSON.stringify(doc), 'utf8');
    const padded = Buffer.alloc(Math.ceil(json.length / 4) * 4, 0x20);
    json.copy(padded);
    const header = Buffer.alloc(20);
    const binHeader = Buffer.alloc(8);
    header.writeUInt32LE(GLB_MAGIC, 0);
    header.writeUInt32LE(2, 4);
    header.writeUInt32LE(28 + padded.length + doc.buffers[0].byteLength, 8);
    header.writeUInt32LE(padded.length, 12);
    header.writeUInt32LE(JSON_CHUNK, 16);
    binHeader.writeUInt32LE(doc.buffers[0].byteLength, 0);
    binHeader.writeUInt32LE(BIN_CHUNK, 4);
    writeFileSync(join(directory, name), Buffer.concat([header, padded, binHeader, ...binaries]));
}

const processor = readNative('processor.glb');
for (const [input, output, label, processorPose] of [
    ['dev-v2.glb', 'dev-v2-mated.glb', 'Dev v2 I/O', devV2ProcessorPose],
    ['mono-io.glb', 'mono-mated.glb', 'euT3K Mono I/O', productProcessorPose],
    ['stereo-io.glb', 'stereo-mated.glb', 'euT3Ks Stereo I/O', productProcessorPose],
]) {
    const io = readNative(input);
    assertRegistered(io, processor, processorPose);
    const assembly = Object.fromEntries(arrays.map(key => [key, []]));
    const ioRoot = appendBoard(assembly, io, 0, label, { translation: [0, 0, 0] });
    const processorRoot = appendBoard(assembly, processor, io.data.length, 'Shared Processing + Seed3', processorPose);
    assembly.asset = {
        version: '2.0',
        generator: 'assemble-native-kicad-glb.mjs',
        extras: { sources: [input, processor.name], nominalBoardGapMm: nominalGapM * 1000 },
    };
    assembly.buffers = [{ byteLength: io.data.length + processor.data.length }];
    assembly.scenes = [{ name: `${label} + shared Processing`, nodes: [ioRoot, processorRoot] }];
    assembly.scene = 0;
    writeGlb(output, assembly, [io.data, processor.data]);
    console.log(`${output}: J1 and J2 align across the nominal ${nominalGapM * 1000} mm board gap`);
}
