// node scripts/verify-rack.ts [path/to/a2lite.namb]
// No filesystem writes, device access or TONE3000 account needed.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildBank, ENTRY_SIZE, HEADER_SIZE } from '../src/lib/bank.ts';
import { sendToRack } from '../src/rack/rack.ts';

const empty = { name: '(empty)', namb: new Uint8Array(0), namb2: null, ir: null };
const blank = buildBank([empty, empty, empty, empty]);
const model = new Uint8Array(
  readFileSync(process.argv[2] ?? new URL('../../embedded/weights/a2lite.namb', import.meta.url)),
);
const replacement = buildBank([{ ...empty, name: 'Example', namb: model }, empty, empty, empty]);
const marker = (start: string) => new TextEncoder().encode('EUT3K-RACK-V1\n' + start);
const make = (start: string) => new Uint8Array([...marker(start), ...blank]);

let saved = make('01');
let approve = true,
  failWrite = false,
  opens = 0,
  aborts = 0,
  notice = '';
const handle = {
  name: 'Trial.eut3k',
  async getFile() {
    return new File([saved], this.name);
  },
  async createWritable() {
    ++opens;
    let pending: Uint8Array;
    return {
      async write(b: Uint8Array) {
        if (failWrite) throw new Error('Write failed');
        pending = b;
      },
      async abort() {
        ++aborts;
      },
      async close() {
        saved = pending;
      },
    };
  },
};
Object.defineProperty(globalThis, 'window', {
  value: {
    showOpenFilePicker: async () => [handle],
    confirm: (message: string) => {
      notice = message;
      return approve;
    },
  },
});
const run = () => sendToRack(async () => replacement);
for (const start of ['01', '58']) {
  saved = make(start);
  await run();
  assert.ok(notice.includes(Number(start) + '–' + (Number(start) + 3)));
  assert.deepEqual(saved, new Uint8Array([...marker(start), ...replacement]));
}
for (const start of ['00', '59', '01', '0/', ':0', '1a']) {
  saved = make(start);
  if (start === '01') saved[0] ^= 1;
  await assert.rejects(run, /Invalid Rack link/);
}
saved = make('01');
saved[20] = 1;
await assert.rejects(run, /four-slot/);
saved = make('01');
approve = false;
await run();
assert.equal(opens, 2);
assert.deepEqual(saved, make('01'));
approve = true;
await assert.rejects(
  () =>
    sendToRack(async () => {
      saved = make('15');
      return replacement;
    }),
  /changed/,
);
assert.deepEqual(saved, make('15'));
failWrite = true;
await assert.rejects(run, /Write failed/);
assert.equal(aborts, 2);
assert.deepEqual(saved, make('15'));
console.log('PASS slot endpoints, V2 payload, invalid marker, cancel, concurrent edit and failed write');

failWrite = false;
const single = (slot: number) => sendToRack(async () => replacement, slot);
for (const slot of [-1, 4, NaN, 0.5]) await assert.rejects(() => single(slot), /1 to 4/);
await assert.rejects(() => single(0), /slots 1–4/);
saved = make('01');
approve = false;
assert.match(await single(2), /Canceled/);
assert.match(notice, /only Rack preset 3/);
assert.deepEqual(saved, make('01'));
approve = true;
await assert.rejects(
  () =>
    sendToRack(async () => {
      saved = new Uint8Array([...marker('01'), ...replacement]);
      return blank;
    }, 2),
  /changed/,
);
assert.deepEqual(saved, new Uint8Array([...marker('01'), ...replacement]));

{
  const one = { ...empty, name: 'One', namb: model, namModelId: 18711 };
  const chain = { ...one, name: 'Pair', namb2: model, namModelId: 18712, block2ModelId: 18713 };
  const cab = { ...one, name: 'Cabinet', ir: new Float32Array([1, -0.375, 0.125]), block2ModelId: 18714 };
  const initial = [chain, empty, cab, one];
  const updated = [empty, cab, one, chain];
  const link = (bank: Uint8Array) => new Uint8Array([...marker('01'), ...bank]);
  for (let slot = 0; slot < 4; slot++) {
    saved = link(buildBank(initial));
    const result = await sendToRack(async () => buildBank(updated), slot);
    const expected = initial.map((p, i) => (i === slot ? updated[i] : p));
    assert.deepEqual(saved, link(buildBank(expected)));
    assert.ok(notice.includes('only Rack preset ' + (slot + 1)));
    assert.ok(result.startsWith('Saved preset ' + (slot + 1) + '.'));
  }
  for (const [field, value] of [
    [48, 0],
    [52, 4097],
    [52, 4],
  ]) {
    const broken = buildBank(initial);
    new DataView(broken.buffer).setUint32(HEADER_SIZE + 2 * ENTRY_SIZE + field, value, true);
    saved = link(broken);
    await assert.rejects(() => single(0), /Invalid block layout|IR too long/);
    assert.deepEqual(saved, link(broken));
  }
  console.log('PASS four individual replacements, sparse rows, dual NAM, IR, IDs and canonical offsets');
}
console.log('PASS single preset marker, bounds, cancel and concurrent edit');

// Reject both a malformed incoming file and corruption in a different slot
// of the destination. In either case no committed bytes should change.
const corrupt = replacement.slice();
corrupt[corrupt.length - 1] ^= 1;
saved = make('01');
for (const slot of [0, undefined]) {
  await assert.rejects(() => sendToRack(async () => corrupt, slot), /checksum/);
  assert.deepEqual(saved, make('01'));
}
const invalidLink = new Uint8Array([...marker('01'), ...corrupt]);
saved = invalidLink.slice();
await assert.rejects(() => single(1), /checksum/);
assert.deepEqual(saved, invalidLink);

// Preserve an untouched name's post-NUL padding and reserved header bytes.
saved = make('01');
saved[16 + 40] = 7;
saved[16 + HEADER_SIZE + ENTRY_SIZE + 29] = 42;
const withPadding = saved.slice();
await single(0);
assert.equal(saved[16 + 40], 7);
assert.deepEqual(
  saved.slice(16 + HEADER_SIZE + ENTRY_SIZE, withPadding.length),
  withPadding.slice(16 + HEADER_SIZE + ENTRY_SIZE),
);
console.log('PASS corrupt input rollback, untouched slot and header padding');
