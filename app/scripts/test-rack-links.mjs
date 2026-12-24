import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { tmpdir } from 'node:os';
import { buildBank } from '../src/lib/bank.ts';
import { rackLinks } from './rack-links.mjs';

const ref = fs.readFileSync(new URL('../../embedded/weights/a2lite.namb', import.meta.url));
const model = { name: 'Test', namb: ref, namb2: null, ir: null };
const empty = { ...model, name: '', namb: new Uint8Array(0) };
const pack = (...slots) => Buffer.concat([Buffer.from('EUT3K-RACK-V1\n01'), buildBank(slots)]);
const before = pack(model, empty, empty, model);
const after = pack(model, model, empty, model);
const port = 3017;
function setup(t) {
  const dir = fs.mkdtempSync(path.join(tmpdir(), 'rack-link-test-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const directory = path.join(dir, 'links');
  fs.mkdirSync(directory);
  const extraFile = path.join(dir, 'first.eut3k'),
    autosave = path.join(dir, 'patch.json');
  const api = rackLinks({ port, directory, extraFile, autosave });
  async function post(route, data = {}, extra = {}, method = 'POST') {
    const payload = Buffer.from(JSON.stringify(data));
    let code, answer;
    const req = {
      url: '/__rack/' + route,
      method,
      headers: {
        host: 'localhost:3017',
        origin: 'http://localhost:3017',
        'x-eut3k': '1',
        'content-type': 'application/json',
        'content-length': String(payload.length),
        ...extra,
      },
      async *[Symbol.asyncIterator]() {
        yield payload;
      },
    };
    await api(
      req,
      {
        writeHead(n, headers) {
          code = n;
          assert.equal(headers['Cache-Control'], 'no-store');
        },
        end(data) {
          answer = JSON.parse(data);
        },
      },
      () => assert.fail('Unexpected fallthrough'),
    );
    return { code, ...answer };
  }
  return { directory, extraFile, autosave, post };
}
test('restrict requests to the local app, reject client paths and missing files', async (t) => {
  const { extraFile, post } = setup(t);
  for (const extra of [
    { origin: 'null' },
    { origin: 'https://example.org' },
    { host: 'example.org' },
    { 'sec-fetch-site': 'cross-site' },
    { 'x-eut3k': undefined },
    { 'content-type': 'text/plain' },
  ]) {
    assert.equal((await post('list', {}, extra)).code, 403);
  }
  assert.equal((await post('list', {}, {}, 'GET')).code, 403);
  assert.deepEqual((await post('list')).links, []);
  assert.equal((await post('write', { id: extraFile, bank: before.toString('base64') })).code, 409);
  assert.ok(!fs.existsSync(extraFile));
  assert.equal((await post('read', { id: '../first.eut3k' })).code, 409);
  assert.equal((await post('list', {}, { 'content-length': '300000' })).code, 413);
});
test('reject symlinks, hard links, non-banks, and wrong extensions', async (t) => {
  const { extraFile, directory, post } = setup(t);
  fs.writeFileSync(extraFile, before);
  fs.symlinkSync(extraFile, path.join(directory, 'other.eut3k'));
  fs.writeFileSync(path.join(directory, 'bad.eut3k'), 'broken');
  fs.writeFileSync(path.join(directory, 'test.bin'), after);
  assert.deepEqual(
    (await post('list')).links.map((l) => l.name),
    ['first.eut3k'],
  );
  fs.linkSync(extraFile, path.join(directory, 'another.eut3k'));
  assert.deepEqual((await post('list')).links, []);
});
test('validate before replacing, reject stale updates, verify a fresh Rack autosave', async (t) => {
  const { extraFile, directory, autosave, post } = setup(t);
  fs.writeFileSync(extraFile, before);
  const file = (await post('list')).links[0];
  assert.equal(file.match, false);
  assert.deepEqual(file.slots, ['Test', '', '', 'Test']);
  const { id, revision } = file;
  const bank = after.toString('base64');
  const invalid = Buffer.from(after);
  invalid[invalid.length - 1] ^= 1;
  assert.equal((await post('write', { id, revision, bank: invalid.toString('base64') })).code, 409);
  assert.ok(fs.readFileSync(extraFile).equals(before));
  assert.deepEqual(await post('write', { id, revision, bank }), { code: 200, verified: true });
  assert.equal((await post('read', { id })).bank, bank);
  assert.equal((await post('write', { id, revision, bank: before.toString('base64') })).code, 409);
  assert.ok(fs.readFileSync(extraFile).equals(after));
  const amp = { plugin: 'TahomaEuT3K', model: 'euT3K', data: { pages: [after.subarray(16).toString('base64')] } };
  const patch = (modules) => fs.writeFileSync(autosave, JSON.stringify({ modules }));
  patch([amp]);
  assert.equal((await post('list')).links[0].match, true);
  const stereo = { ...amp, model: 'euT3Ks' };
  patch([stereo]);
  assert.equal((await post('list')).links[0].match, true);
  patch([amp, stereo]);
  assert.equal((await post('list')).links[0].match, false);
  patch([amp]);
  fs.utimesSync(autosave, 1, 1);
  assert.equal((await post('list')).links[0].match, false);
  fs.writeFileSync(path.join(directory, 'second.eut3k'), before);
  assert.equal((await post('list')).links.length, 2);
});
