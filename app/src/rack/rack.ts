// A local .eut3k link created by Rack's PROG menu points to four consecutive slots.
// Rack polls the file. No USB device, DFU command or firmware is involved here.
import { buildBank, ENTRY_SIZE, HEADER_SIZE, type BankPreset } from '../lib/bank.ts';
import { checkBank, parseLink, LINK_HEADER_SIZE, MAX_BANK_SIZE } from './format.ts';
import { linkedFile, type RackLink } from './link.ts';

type Picker = Window & {
  showOpenFilePicker?: (options: object) => Promise<FileSystemFileHandle[]>;
};

async function readLink(handle: Pick<FileSystemFileHandle, 'getFile'>) {
  const file = await handle.getFile();
  if (!/\.eut3k$/i.test(file.name) || file.size > LINK_HEADER_SIZE + MAX_BANK_SIZE) {
    throw new Error('Choose the .eut3k file created with PROG in Rack.');
  }
  const bytes = new Uint8Array(await file.arrayBuffer());
  return { bytes, ...parseLink(bytes) };
}

// Reuse the pedal writer to relocate model and IR offsets. Preserve even
// reserved header bytes and name padding in the untouched rows.
function replacePreset(original: Uint8Array, current: BankPreset[], next: BankPreset, slot: number) {
  const bank = buildBank(current.map((p, i) => (i === slot ? next : p)));
  bank.set(original.subarray(0, HEADER_SIZE));
  for (let i = 0; i < current.length; ++i) {
    const base = HEADER_SIZE + i * ENTRY_SIZE;
    if (i !== slot) bank.set(original.subarray(base, base + 32), base);
  }
  return bank;
}

export async function sendToRack(
  build: () => Promise<Uint8Array>,
  slot?: number,
  link?: RackLink,
): Promise<string> {
  if (slot !== undefined && (!Number.isInteger(slot) || slot < 0 || slot >= 4)) {
    throw new Error('Choose a Rack preset from 1 to 4.');
  }
  const browser = window as Picker;
  if (!link && !browser.showOpenFilePicker) {
    throw new Error(
      'In Rack, choose PROG → Link slots 1–4 to browser. Save a new .eut3k file in the configured link folder and return here.',
    );
  }
  const handle = link
    ? linkedFile(link)
    : (
        await browser.showOpenFilePicker!({
          types: [{ description: 'euT3K Rack link', accept: { 'application/octet-stream': ['.eut3k'] } }],
          multiple: false,
          excludeAcceptAllOption: true,
        })
      )[0];
  const { bytes, start: first, slots } = await readLink(handle);
  if (slot !== undefined && first !== 1) {
    throw new Error('Single preset updates require a Rack link for slots 1–4.');
  }
  const range = first + '–' + (first + 3);
  const prompt =
    slot === undefined
      ? 'Replace Rack slots ' +
        range +
        ' in ' +
        handle.name +
        '? Empty presets clear their corresponding slots. This only writes the local link file.'
      : 'Replace only Rack preset ' +
        (slot + 1) +
        ' in ' +
        handle.name +
        '? The other three presets will stay unchanged. An empty preset clears this slot.';
  const details = link
    ? '\n\n' +
      slots.map((p, i) => 'P' + (i + first) + '   ' + (p.namb.length ? p.name || 'Unnamed' : 'Empty')).join('\n') +
      '\n\nCheck that PROG shows Linked 1–4 for this file.'
    : '';
  if (!window.confirm(prompt + details)) {
    return 'Canceled. No changes made.';
  }
  // Request write access while the picker gesture is recent, before any IR download.
  const stream = await handle.createWritable({ keepExistingData: false });
  try {
    const incoming = await build();
    const replacements = checkBank(incoming);
    const bank =
      slot === undefined
        ? incoming
        : replacePreset(bytes.subarray(LINK_HEADER_SIZE), slots, replacements[slot], slot);
    const current = (await readLink(handle)).bytes;
    if (bytes.length !== current.length || !bytes.every((v, i) => v === current[i])) {
      throw new Error('The link changed during preparation. Check the slots and try again.');
    }
    const output = new Uint8Array(LINK_HEADER_SIZE + bank.length);
    output.set(bytes.subarray(0, LINK_HEADER_SIZE));
    output.set(bank, LINK_HEADER_SIZE);
    parseLink(output);
    await stream.write(output);
    await stream.close();
    const verify = (await readLink(handle)).bytes;
    if (verify.length !== output.length || !verify.every((v, i) => output[i] === v)) {
      throw new Error('Read-back differs from the requested bank. Check PROG before retrying.');
    }
  } catch (err) {
    await stream.abort().catch(() => {});
    throw err;
  }
  return (
    (slot === undefined ? 'Saved slots ' + range : 'Saved preset ' + (slot + 1)) +
    '. File verified. Click SEL or the number in Rack to load a different slot.'
  );
}
