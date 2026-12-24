import { buildBank } from '../src/lib/bank.ts';
import { parseModel, readWave } from '../src/rack/local.ts';
import { parseBank, parseLink } from '../src/rack/format.ts';

function assert(ok, message) {
  if (!ok) throw new Error(message);
}
const emptySlot = () => ({
  name: '',
  namb: new Uint8Array(),
  namb2: null,
  ir: null,
  namModelId: 0,
  block2ModelId: 0,
});
const pad = (n) => String(n).padStart(2, '0');
const same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
const ascii = (s) => s.replace(/[^ -~]/g, '?').slice(0, 31);
function makeLink(header, slots) {
  const data = buildBank(slots);
  const out = new Uint8Array(16 + data.length);
  out.set(header);
  out.set(data, 16);
  parseLink(out);
  return out;
}
// UI. All filenames and slot names go through textContent or input.value.
const $ = (id) => document.getElementById(id);
const direct = window.isSecureContext && typeof window.showOpenFilePicker === 'function';
let slots = Array.from({ length: 4 }, emptySlot),
  start = 1,
  handle = null,
  header = null,
  original = null;
let saved = buildBank(slots),
  busy = false;
const fileCap = 16 * 1024 * 1024;
const span = () => pad(start) + '–' + pad(start + 3);
const dirty = () => !same(saved, buildBank(slots));
const message = (text, error = false) => {
  $('message').textContent = text;
  $('message').classList.toggle('error', error);
};
function update() {
  const b = buildBank(slots),
    changed = !same(b, saved);
  $('size').textContent = (b.length / 1024).toFixed(1) + ' KiB';
  $('state').textContent = changed ? 'Unsent changes' : handle ? 'Link file open' : 'Offline editor';
  $('state').style.color = changed ? 'var(--amber)' : handle ? 'var(--mint)' : '';
  $('send').disabled = busy || !handle || !changed;
  $('revert').disabled = busy || !changed;
  $('export').disabled = busy;
  $('open').disabled = busy;
  $('import').disabled = busy;
  $('slots').inert = busy;
}
async function guarded(fn) {
  if (busy) return;
  busy = true;
  update();
  try {
    await fn();
  } catch (e) {
    if (e?.name !== 'AbortError') message(e?.message || 'Could not read the file.', true);
  } finally {
    busy = false;
    update();
  }
}
async function bytes(file, limit) {
  assert(file.size > 0 && file.size <= limit, 'This file is empty or exceeds the size limit.');
  return new Uint8Array(await file.arrayBuffer());
}
function pick(ext) {
  return new Promise((resolve) => {
    const el = document.createElement('input');
    el.type = 'file';
    el.accept = ext;
    el.hidden = true;
    document.body.append(el);
    const end = (file) => {
      el.remove();
      resolve(file);
    };
    el.onchange = () => end(el.files[0]);
    el.oncancel = () => end(null);
    el.click();
  });
}
async function openLink() {
  if (dirty() && !confirm('Discard these edits and open a Rack link?')) return;
  let h = null,
    f;
  if (direct) {
    [h] = await showOpenFilePicker({
      multiple: false,
      types: [{ description: 'euT3K Rack link', accept: { 'application/octet-stream': ['.eut3k'] } }],
    });
    f = await h.getFile();
  } else f = await pick('.eut3k');
  if (!f) return;
  const data = await bytes(f, 150016),
    parsed = parseLink(data);
  original = data;
  handle = h;
  header = parsed.header;
  start = parsed.start;
  slots = parsed.slots;
  saved = buildBank(slots);
  $('link').textContent = f.name + (h ? '' : ' · read only');
  $('guide').hidden = !!h;
  message(
    h
      ? 'Opened slots ' + span() + '. Edit here while linked. Sending replaces all four Rack slots.'
      : 'Read-only preview. Export a .bin to transfer the edited bank.',
  );
  render();
}
async function send() {
  assert(handle && dirty(), 'Open a link and make a change first.');
  const output = makeLink(header, slots),
    file = handle;
  const cleared = slots.flatMap((p, i) =>
    !p.namb.length && parseBank(saved)[i].namb.length ? [pad(start + i)] : [],
  );
  const notice = cleared.length ? '\nClears ' + cleared.join(', ') + '.' : '';
  if (
    !confirm(
      'Replace slots ' +
        span() +
        ' in ' +
        file.name +
        '?' +
        notice +
        '\nThis replaces all four slots, including edits made directly in Rack. A linked module can switch sounds immediately.',
    )
  )
    return;
  const mode = { mode: 'readwrite' };
  if ((await file.queryPermission(mode)) !== 'granted') {
    assert(
      (await file.requestPermission(mode)) === 'granted',
      'Write access was declined. You can still export a .bin.',
    );
  }
  const current = await bytes(await file.getFile(), 150016);
  assert(
    same(original, current),
    'Another editor changed this file. Export your edits and reopen the link before sending.',
  );
  const stream = await file.createWritable({ mode: 'exclusive' });
  try {
    const latest = await bytes(await file.getFile(), 150016);
    assert(same(original, latest), 'Link changed. Reopen before sending.');
    await stream.write(output);
    await stream.close();
  } catch (e) {
    try {
      await stream.abort();
    } catch {}
    throw e;
  }
  const verified = await bytes(await file.getFile(), 150016);
  assert(same(output, verified), 'Write verification failed. Reopen this link to inspect its contents.');
  original = verified;
  saved = output.slice(16);
  message('Link file verified. Check slots ' + span() + ' in Rack and save your patch.');
}
async function importBank() {
  const f = await pick('.bin');
  if (!f) return;
  const replacement = parseBank(await bytes(f, 150000));
  if (
    (dirty() || slots.some((p) => p.namb.length)) &&
    !confirm('Replace all four editor slots with ' + f.name + '?')
  )
    return;
  slots = replacement;
  render();
  message('Imported ' + f.name + '. Review the slots before sending.');
}
function download() {
  const data = buildBank(slots);
  parseBank(data);
  const a = document.createElement('a');
  const url = URL.createObjectURL(new Blob([data], { type: 'application/octet-stream' }));
  a.href = url;
  a.download = 'euT3K-' + pad(start) + '-' + pad(start + 3) + '.bin';
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 30000);
  message('Export requested. The selected Rack link is unchanged.');
}
async function loadBlock(i, second) {
  const file = await pick(second ? '.namb,.nam,.wav' : '.namb,.nam');
  if (!file) return;
  const a = await bytes(file, fileCap);
  const p = slots[i];
  const wave = second && /\.wav$/i.test(file.name);
  const parsed = wave ? readWave(a) : parseModel(a);
  if (second) {
    assert(p.namb.length, 'Load block 1 first.');
    p.ir = wave ? parsed : null;
    p.namb2 = wave ? null : parsed;
    p.block2ModelId = 0;
    p.secondLabel = file.name;
  } else {
    p.namb = parsed;
    p.namModelId = 0;
    p.firstLabel = file.name;
    if (!p.name) p.name = ascii(file.name.replace(/\.namb?$/i, ''));
  }
  render();
  message('Loaded ' + file.name + ' into slot ' + pad(start + i) + ', block ' + (second ? 2 : 1) + '.');
}
function element(tag, cls, text) {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text !== undefined) el.textContent = text;
  return el;
}
function action(label, description, fn, disabled = false, cls = '') {
  const b = element('button', cls, label);
  b.title = description;
  b.setAttribute('aria-label', description);
  b.disabled = disabled;
  b.onclick = () => guarded(fn);
  return b;
}
function render() {
  $('title').textContent = 'Preset bank ' + span();
  const list = $('slots');
  list.replaceChildren();
  slots.forEach((p, i) => {
    const id = pad(start + i),
      has = !!p.namb.length,
      extra = !!(p.ir || p.namb2);
    const row = element('section', 'strip' + (has ? '' : ' empty'));
    row.setAttribute('aria-label', 'Slot ' + id);
    const n = element('div', 'slot');
    n.append(element('div', 'num', id), element('small', '', ((start + i - 1) / 12).toFixed(3) + ' V'));
    const label = element('label', '');
    label.append(element('span', 'micro', 'Preset name'));
    const input = element('input');
    input.value = p.name;
    input.maxLength = 31;
    input.placeholder = 'Empty slot';
    input.setAttribute('aria-label', 'Slot ' + id + ' name');
    input.oninput = () => {
      p.name = ascii(input.value);
      input.value = p.name;
      update();
    };
    label.append(input);
    row.append(n, label);
    for (const second of [false, true]) {
      const part = element('div', 'block'),
        loaded = second ? extra : has;
      const aName = p.firstLabel || (p.namModelId ? 'Model #' + p.namModelId : 'A2-Lite');
      const bName =
        p.secondLabel ||
        (p.ir ? p.ir.length + ' taps' : p.block2ModelId ? 'Model #' + p.block2ModelId : 'A2-Lite');
      const caption = second ? (extra ? (p.ir ? '02 / Cabinet' : '02 / Model') : '02 / Optional') : '01 / Model';
      part.append(element('span', 'micro', caption));
      const choice = element('div', 'section'),
        text = second ? (extra ? bName : '+ Model or WAV') : has ? aName : '+ Load model';
      choice.append(
        action(
          text,
          'Slot ' + id + ' · ' + caption + ' · ' + text + ' · Choose file',
          () => loadBlock(i, second),
          second && !has,
          loaded ? 'loaded' : '',
        ),
      );
      if (second && extra)
        choice.append(
          action(
            '×',
            'Remove block 2 from slot ' + id,
            () => {
              p.namb2 = p.ir = null;
              p.block2ModelId = 0;
              p.secondLabel = '';
              render();
              message('Removed block 2 from slot ' + id + '.');
            },
            false,
            'remove',
          ),
        );
      part.append(choice);
      row.append(part);
    }
    const move = (j) => {
      [slots[i], slots[j]] = [slots[j], slots[i]];
      render();
      message('Swapped slots ' + id + ' and ' + pad(start + j) + '.');
    };
    const controls = element('div', 'switches');
    controls.append(
      action('↑', 'Move slot ' + id + ' up', () => move(i - 1), !i),
      action('↓', 'Move slot ' + id + ' down', () => move(i + 1), i === 3),
      action(
        'Clear',
        'Clear slot ' + id,
        () => {
          if (!confirm('Clear slot ' + id + '?')) return;
          slots[i] = emptySlot();
          render();
          message('Cleared slot ' + id + '.');
        },
        false,
        'clear',
      ),
    );
    row.append(controls);
    list.append(row);
  });
  update();
}
$('open').onclick = () => guarded(openLink);
$('send').onclick = () => guarded(send);
$('import').onclick = () => guarded(importBank);
$('export').onclick = () => guarded(download);
$('revert').onclick = () =>
  guarded(() => {
    if (!confirm('Discard unsent changes?')) return;
    slots = parseBank(saved);
    render();
    message('Restored the last saved bank.');
  });
window.addEventListener('beforeunload', (e) => {
  if (dirty()) {
    e.preventDefault();
    e.returnValue = '';
  }
});
$('warn').hidden = direct;
if (!direct) $('open').textContent = 'Preview Rack link';
message('Open a link or build a bank from local files.');
render();
