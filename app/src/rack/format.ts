// Shared by the native file picker, manual imports and the loopback service.
// Decode little-endian values explicitly, including unaligned Buffer views.
import { BANK_MAGIC, BANK_VERSION, HEADER_SIZE, ENTRY_SIZE, MAX_IR_TAPS, type BankPreset } from '../lib/bank.ts';
import { computeFileCrc32, PEDAL_WEIGHT_COUNT } from '../lib/namb.ts';

export const LINK_HEADER_SIZE = 16;
export const MAX_BANK_SIZE = 150000;
const weights = 496;
const shape = [
  3, 0, 153, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 3, 0, 3, 0, 16, 0, 1, 23, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0,
];
const dilations = [1, 3, 7, 17, 41, 101, 239, 1, 3, 7, 17, 41, 101, 239, 1, 13, 1, 3, 7, 17, 41, 101, 239];

function check(ok: unknown, message: string): asserts ok {
  if (!ok) throw new Error(message);
}

export function inspectModel(model: Uint8Array, slot?: number): Uint8Array {
  const where = slot ? ' in Rack slot ' + slot : '';
  const unsupported = 'Expected a 48 kHz A2-Lite capture with 1,871 weights' + where + '.';
  const view = new DataView(model.buffer, model.byteOffset, model.byteLength);
  const u32 = (i: number) => view.getUint32(i, true);
  const u16 = (i: number) => view.getUint16(i, true);
  check(
    model.length === weights + 4 * PEDAL_WEIGHT_COUNT &&
      u32(0) === 0x4e414d42 &&
      u16(4) === 1 &&
      u32(8) === model.length &&
      u32(12) === weights &&
      u32(16) === PEDAL_WEIGHT_COUNT &&
      u32(20) === 413 &&
      view.getFloat64(36, true) === 48000,
    unsupported,
  );
  check(u32(24) === computeFileCrc32(model), 'Invalid capture checksum' + where + '.');

  // The fixed inference path ignores the disabled head width, inactive
  // FiLM shift bits and alignment padding at bytes 493–495.
  check(
    shape.every((x, i) => i === 31 || i === 32 || model[80 + i] === x),
    unsupported,
  );
  for (let i = 116; i < 148; i += 4) check([65536, 65538].includes(u32(i)), unsupported);
  for (const [i, dilation] of dilations.entries()) {
    check(
      u32(148 + 4 * i) === dilation &&
        u16(240 + 2 * i) === (i === 14 || i === 15 ? 15 : 6) &&
        u16(286 + 6 * i) === 260 &&
        view.getFloat32(288 + 6 * i, true) === Math.fround(0.01),
      unsupported,
    );
  }
  check(
    model.subarray(424, 493).every((x) => x === 0),
    unsupported,
  );
  for (let i = 44; i <= 60; i += 8) {
    check(Number.isFinite(Math.fround(view.getFloat64(i, true))), 'Invalid model metadata' + where + '.');
  }
  for (let i = weights; i < model.length; i += 4) {
    check(Number.isFinite(view.getFloat32(i, true)), 'Invalid model weight' + where + '.');
  }
  return model;
}

function decodeBank(bank: Uint8Array, four: boolean): BankPreset[] {
  const invalid = four ? 'Expected a four-slot v2 bank.' : 'Expected a V2 bank with one to four slots.';
  check(bank.length >= HEADER_SIZE && bank.length <= MAX_BANK_SIZE, invalid);
  const view = new DataView(bank.buffer, bank.byteOffset, bank.byteLength);
  const u32 = (i: number) => view.getUint32(i, true);
  const count = u32(8);
  check(u32(0) === BANK_MAGIC && u32(4) === BANK_VERSION && count >= (four ? 4 : 1) && count <= 4, invalid);
  let cursor = HEADER_SIZE + count * ENTRY_SIZE;
  check(cursor <= bank.length, 'Incomplete Rack slot directory.');
  const slots: BankPreset[] = [];
  for (let i = 0; i < count; ++i) {
    const base = HEADER_SIZE + i * ENTRY_SIZE;
    const where = ' in Rack slot ' + (i + 1) + '.';
    const name = bank.subarray(base, base + 32);
    const end = name.indexOf(0);
    check(
      end >= 0 && name.subarray(0, end).every((byte) => byte >= 32 && byte <= 126),
      'Invalid preset name' + where,
    );
    const first = u32(base + 36),
      second = u32(base + 44),
      taps = u32(base + 52);
    const namModelId = u32(base + 56),
      block2ModelId = u32(base + 60);
    check(
      (first || (!second && !taps && !namModelId)) && !(second && taps) && (second || taps || !block2ModelId),
      'Invalid block chain' + where,
    );
    check(taps <= MAX_IR_TAPS, 'Cabinet IR too long' + where);

    // Each populated blob must follow the previous one exactly. This also
    // rejects overlaps, offsets into the directory and nonzero empty offsets.
    const blob = (field: number, length: number) => {
      check(
        u32(base + field) === (length ? cursor : 0) && cursor + length <= bank.length,
        'Invalid block layout' + where,
      );
      const bytes = bank.subarray(cursor, cursor + length);
      cursor += length;
      return bytes;
    };
    const a = blob(32, first),
      b = blob(40, second);
    const irStart = cursor;
    blob(48, 4 * taps);
    const ir = taps ? Float32Array.from({ length: taps }, (_, k) => view.getFloat32(irStart + 4 * k, true)) : null;
    check(!ir || ir.every(Number.isFinite), 'Nonfinite IR' + where);
    slots.push({
      name: String.fromCharCode(...name.subarray(0, end)),
      namb: first ? inspectModel(a, i + 1) : a,
      namb2: second ? inspectModel(b, i + 1) : null,
      ir,
      namModelId,
      block2ModelId,
    });
  }
  check(cursor === bank.length, 'Unexpected trailing data in Rack bank.');
  return slots;
}

// Manual imports may contain fewer than four rows. Only the editor pads them.
export function parseBank(bytes: Uint8Array): BankPreset[] {
  const slots = decodeBank(bytes, false);
  while (slots.length < 4) {
    slots.push({ name: '', namb: new Uint8Array(), namb2: null, ir: null, namModelId: 0, block2ModelId: 0 });
  }
  return slots;
}

export function checkBank(bytes: Uint8Array) {
  return decodeBank(bytes, true);
}

export function parseLink(bytes: Uint8Array) {
  check(
    bytes instanceof Uint8Array &&
      bytes.length >= LINK_HEADER_SIZE + HEADER_SIZE + 4 * ENTRY_SIZE &&
      bytes.length <= LINK_HEADER_SIZE + MAX_BANK_SIZE,
    'Invalid Rack link size.',
  );
  const header = bytes.subarray(0, LINK_HEADER_SIZE);
  const match = /^EUT3K-RACK-V1\n([0-9]{2})$/.exec(String.fromCharCode(...header));
  check(match && +match[1] >= 1 && +match[1] <= 58, 'Invalid Rack link. Create a new file in the PROG menu.');
  return { header, start: +match[1], slots: checkBank(bytes.subarray(LINK_HEADER_SIZE)) };
}

// The local service only owns slots 1–4. A manually selected legacy link can
// address a different four-slot page, which must be replaced as a whole.
export function validateLink(buffer: Uint8Array): { slots: string[] } {
  const { start, slots } = parseLink(buffer);
  check(start === 1, 'Expected a Rack link for slots 1–4.');
  return { slots: slots.map((p) => (p.namb.length ? p.name : '')) };
}
