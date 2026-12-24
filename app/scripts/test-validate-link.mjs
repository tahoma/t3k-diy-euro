// node --test scripts/test-validate-link.mjs
// All edits below are to in-memory copies. No Rack or browser needed.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { buildBank, MAX_IR_TAPS } from '../src/lib/bank.ts';
import { computeFileCrc32 } from '../src/lib/namb.ts';
import { parseBank, parseLink, validateLink } from '../src/rack/format.ts';
import { parseModel, readWave } from '../src/rack/local.ts';

const ref = readFileSync(new URL('../../embedded/weights/a2lite.namb', import.meta.url));
const header = Buffer.from('EUT3K-RACK-V1\n01');
const empty = { name: '', namb: new Uint8Array(), namb2: null, ir: null };
const single = { ...empty, namb: ref, name: 'Amp' };
const pair = { ...single, namb2: ref, name: 'Pre + Amp', namModelId: 10, block2ModelId: 20 };
const cab = { ...single, ir: Float32Array.of(1, -0.5), name: 'Amp + Cab', block2ModelId: 42 };
const link = (...presets) => Buffer.concat([header, buildBank(presets)]);
const good = link(pair, cab, single, empty);
const row = 16 + 64;
const payload = row + 4 * 64;
const damaged = (fn) => {
  const copy = Buffer.from(good);
  fn(copy);
  return copy;
};

test('valid named, blank, paired, IR and empty slots, preserving the input', () => {
  const copy = Buffer.from(good);
  const padded = new Uint8Array(good.length + 7);
  padded.set(good, 3);
  for (const data of [good, padded.subarray(3, -4)]) {
    assert.deepEqual(validateLink(data), { slots: ['Pre + Amp', 'Amp + Cab', 'Amp', ''] });
  }
  assert.deepEqual(good, copy);
  const bank = link(
    empty,
    { ...empty, name: '(empty)' },
    { ...single, name: 'É' + 'X'.repeat(40) },
    { ...cab, ir: new Float32Array(MAX_IR_TAPS) },
  );
  assert.deepEqual(validateLink(bank), { slots: ['', '', '?' + 'X'.repeat(30), 'Amp + Cab'] });
  assert.deepEqual(validateLink(link(empty, empty, empty, empty)), { slots: ['', '', '', ''] });
});

test('reject corrupted headers, invalid names and malformed payload order', () => {
  assert.throws(() => validateLink(Buffer.alloc(16)), /size/);
  assert.throws(() => validateLink(Buffer.alloc(150017)), /size/);
  assert.throws(() => validateLink(good.subarray(0, -1)), /layout/);
  assert.throws(() => validateLink(Buffer.concat([good, Buffer.of(0)])), /trailing/);
  for (const pos of [
    0,
    13,
    14,
    15,
    16,
    20,
    24,
    row,
    row + 32,
    row + 36,
    row + 40,
    row + 48,
    row + 64 + 48,
    row + 128 + 60,
    row + 192 + 56,
    row + 192 + 60,
  ]) {
    assert.throws(
      () =>
        validateLink(
          damaged((data) => {
            data[pos] ^= 0x80;
          }),
        ),
      Error,
      'byte ' + pos,
    );
  }
  assert.throws(() => validateLink(damaged((data) => data.fill(65, row, row + 32))), /name/);
  assert.throws(() => validateLink(damaged((data) => data.writeUInt32LE(320, row + 40))), /layout/);
  assert.throws(() => validateLink(link({ ...pair, ir: cab.ir }, empty, empty, empty)), /chain/);
  assert.throws(() => validateLink(link({ ...empty, namb2: ref }, empty, empty, empty)), /chain/);
  assert.throws(() => validateLink(link({ ...empty, ir: cab.ir }, empty, empty, empty)), /chain/);
});

test('verify capture CRC and fixed inference shape even with a recomputed CRC', () => {
  assert.throws(
    () =>
      validateLink(
        damaged((data) => {
          data[payload + 496] ^= 1;
        }),
      ),
    /checksum/,
  );
  const changedSecond = (fn) =>
    damaged((data) => {
      const model = data.subarray(payload + ref.length, payload + 2 * ref.length);
      fn(model);
      model.writeUInt32LE(computeFileCrc32(model), 24);
    });
  for (const pos of [0, 4, 8, 12, 16, 20, 36, 80, 110, 113, 116, 148, 240, 286, 288, 424, 492]) {
    assert.throws(
      () =>
        validateLink(
          changedSecond((model) => {
            model[pos] ^= 1;
          }),
        ),
      /A2-Lite/,
      'byte ' + pos,
    );
  }
  assert.throws(() => validateLink(changedSecond((model) => model.writeDoubleLE(1e40, 60))), /metadata/);
  assert.throws(() => validateLink(changedSecond((model) => model.writeFloatLE(NaN, 496))), /weight/);
  validateLink(
    changedSecond((model) => {
      model.writeUInt16LE(42, 111);
      model[116] ^= 2;
      model[493] = 1;
    }),
  );
});

test('IR sizes are in taps and every sample must be finite', () => {
  for (const invalid of [Infinity, -Infinity, NaN]) {
    assert.throws(
      () => validateLink(link(empty, empty, empty, { ...cab, ir: Float32Array.of(1, invalid) })),
      /IR.*4/,
    );
  }
  assert.throws(
    () => validateLink(link({ ...cab, ir: new Float32Array(MAX_IR_TAPS + 1) }, empty, empty, empty)),
    /IR too long/,
  );
});

test('manual V2 imports accept one to four entries while Rack links require four', () => {
  for (let count = 1; count <= 4; count++) {
    const rows = [cab, pair, empty, single].slice(0, count);
    const bytes = buildBank(rows);
    const padded = new Uint8Array(bytes.length + 9);
    padded.set(bytes, 3);
    const slots = parseBank(padded.subarray(3, -6));
    assert.equal(slots.length, 4);
    assert.deepEqual(buildBank(slots.slice(0, count)), bytes);
    assert.ok(slots.slice(count).every((p) => !p.namb.length && !p.ir && !p.namb2));
    if (count < 4) assert.throws(() => validateLink(link(...rows)), /four-slot/);
  }
  assert.throws(() => parseBank(buildBank([])), /one to four/);
  assert.throws(() => parseBank(buildBank(Array(5).fill(empty))), /one to four/);
  assert.throws(() => parseBank(buildBank([single]).subarray(0, 102)), /directory/);
});

test('legacy picker pages retain their start but are excluded from the local service', () => {
  const legacy = damaged((bytes) => bytes.write('58', 14));
  assert.equal(parseLink(legacy).start, 58);
  assert.throws(() => validateLink(legacy), /1–4/);
  for (const prefix of ['00', '59', 'a1']) {
    assert.throws(() => parseLink(damaged((bytes) => bytes.write(prefix, 14))), /Invalid Rack link/);
  }
});

test('local .namb, manual bank import and bridge share binary checks', () => {
  assert.deepEqual(parseModel(ref), ref);
  const invalid = Buffer.from(ref);
  invalid[799] ^= 1;
  assert.throws(() => parseModel(invalid), /checksum/);
  const bank = buildBank([{ ...single, namb: invalid }, empty, empty, empty]);
  assert.throws(() => parseBank(bank), /checksum/);
  assert.throws(() => validateLink(Buffer.concat([header, bank])), /checksum/);
  assert.throws(() => parseModel(Buffer.from('{"sample_rate":44100}')), /48 kHz/);
  assert.throws(() => parseModel(Buffer.from('not a model')), /JSON/);
});

test('local WAV import checks the first channel and rejects bad streams', () => {
  const wave = Buffer.alloc(44 + 8 * 8);
  wave.write('RIFF');
  wave.writeUInt32LE(wave.length - 8, 4);
  wave.write('WAVEfmt ', 8);
  wave.writeUInt32LE(16, 16);
  wave.writeUInt16LE(3, 20);
  wave.writeUInt16LE(2, 22);
  wave.writeUInt32LE(48000, 24);
  wave.writeUInt32LE(48000 * 8, 28);
  wave.writeUInt16LE(8, 32);
  wave.writeUInt16LE(32, 34);
  wave.write('data', 36);
  wave.writeUInt32LE(wave.length - 44, 40);
  wave.writeFloatLE(1, 48);
  assert.throws(() => readWave(wave), /Empty/);
  wave.writeFloatLE(0.5, 44);
  assert.deepEqual(readWave(wave), Float32Array.of(1, 0, 0, 0, 0, 0, 0, 0));
  wave.writeFloatLE(NaN, 44);
  assert.throws(() => readWave(wave), /nonfinite/);
  wave.writeUInt32LE(44100, 24);
  assert.throws(() => readWave(wave), /48 kHz/);
  wave.writeUInt32LE(wave.length, 40);
  assert.throws(() => readWave(wave), /Truncated/);
});
