// Local programmer only. Clients can select a validated Rack bank by ID.
// Filenames and folders never come from an HTTP request.
import fs from 'node:fs';
import path from 'node:path';
import { createHash, randomUUID } from 'node:crypto';
import { validateLink } from '../src/rack/format.ts';

const digest = (bytes) => createHash('sha256').update(bytes).digest('hex');
const check = (ok, msg) => {
  if (!ok) throw new Error(msg);
};

function readRegular(file, cap) {
  const st = fs.lstatSync(file);
  const safe = (s) =>
    s.isFile() &&
    s.nlink === 1 &&
    s.size > 0 &&
    s.size <= cap &&
    s.dev === st.dev &&
    s.ino === st.ino &&
    s.uid === process.getuid();
  check(safe(st), 'Expected a regular local file.');
  const fd = fs.openSync(file, fs.constants.O_RDONLY | fs.constants.O_NONBLOCK | fs.constants.O_NOFOLLOW);
  try {
    check(safe(fs.fstatSync(fd)), 'The file changed. Try again.');
    const bytes = Buffer.alloc(st.size);
    check(fs.readSync(fd, bytes) === st.size, 'Could not read the complete file.');
    return { bytes, st };
  } finally {
    fs.closeSync(fd);
  }
}

function readBank(file) {
  const { bytes, st } = readRegular(file, 150016);
  const { slots } = validateLink(bytes);
  return { bytes, st, slots, revision: digest(bytes) };
}

// A matching autosave is useful evidence that the audition bank reached Rack.
// It cannot establish which DSP is currently audible or whether a link is still open.
function audition(autosave) {
  if (!autosave) return null;
  try {
    const { bytes, st } = readRegular(autosave, 2_000_000);
    if (Math.abs(Date.now() - st.mtimeMs) > 45000) return null;
    const mods = JSON.parse(bytes).modules.filter(
      (m) => m.plugin === 'TahomaEuT3K' && ['euT3K', 'euT3Ks'].includes(m.model),
    );
    if (mods.length !== 1) return null;
    const bank = Buffer.from(mods[0].data.pages[0], 'base64');
    validateLink(Buffer.concat([Buffer.from('EUT3K-RACK-V1\n01'), bank]));
    return { bank, time: st.mtimeMs };
  } catch {
    return null;
  }
}

function replace(file, revision, next) {
  validateLink(next);
  const current = readBank(file);
  check(current.revision === revision, 'The Rack link changed. Check the slots and try again.');
  if (current.bytes.equals(next)) return;
  const temp = path.join(path.dirname(file), '.euT3K-' + randomUUID() + '.tmp');
  let staged = false;
  try {
    const fd = fs.openSync(temp, 'wx', 0o600);
    staged = true;
    try {
      fs.writeFileSync(fd, next);
      fs.fsyncSync(fd);
    } finally {
      fs.closeSync(fd);
    }
    const checkAgain = readBank(file);
    check(
      checkAgain.revision === revision && checkAgain.st.ino === current.st.ino,
      'The Rack link changed. Nothing written.',
    );
    fs.renameSync(temp, file);
    staged = false;
    check(readBank(file).bytes.equals(next), 'Link verification failed. Check PROG in Rack.');
  } finally {
    if (staged) fs.unlinkSync(temp);
  }
}

export function rackLinks({ port, directory, extraFile, autosave }) {
  const host = 'localhost:' + port;
  // File ownership and no-follow opens are required for filesystem access.
  const canRead = typeof process.getuid === 'function' && !!fs.constants.O_NOFOLLOW;
  function candidates() {
    const files = new Map();
    if (!canRead) return files;
    const add = (file) => {
      if (/\.eut3k$/i.test(file)) files.set(digest(file), file);
    };
    if (extraFile) add(extraFile);
    if (fs.existsSync(directory)) {
      check(fs.lstatSync(directory).isDirectory(), 'Choose the original Music/euT3K folder.');
      for (const d of fs.readdirSync(directory, { withFileTypes: true })) {
        if (d.isFile() && !d.name.startsWith('.')) add(path.join(directory, d.name));
      }
    }
    return files;
  }
  function perform(route, data) {
    const files = candidates();
    if (route === '/__rack/list') {
      const current = canRead && audition(autosave);
      const links = [];
      let rejected = 0;
      for (const [id, file] of files) {
        try {
          const { bytes, slots, st, revision } = readBank(file);
          const match = current && current.time >= st.mtimeMs && current.bank.equals(bytes.subarray(16));
          links.push({
            id,
            name: path.basename(file),
            slots,
            revision,
            match: !!match,
            location: path.dirname(file) === directory ? 'Music/euT3K' : 'Custom link',
            time: st.mtimeMs,
          });
        } catch {
          ++rejected;
        }
      }
      return { links: links.sort((a, b) => b.time - a.time), rejected };
    }
    const file = files.get(data.id);
    check(file, 'Choose a Rack link created with PROG.');
    if (route === '/__rack/write') {
      check(typeof data.bank === 'string' && data.bank.length <= 200024, 'Invalid Rack link size.');
      replace(file, data.revision, Buffer.from(data.bank, 'base64'));
      return { verified: true };
    }
    check(route === '/__rack/read', 'Unknown Rack operation.');
    const { bytes, revision } = readBank(file);
    return { revision, bank: bytes.toString('base64') };
  }
  return async function (req, res, next) {
    if (!req.url?.startsWith('/__rack')) return next();
    const reply = (code, data) => {
      res.writeHead(code, {
        'Content-Type': 'application/json',
        'Cache-Control': 'no-store',
        'X-Content-Type-Options': 'nosniff',
        'Cross-Origin-Resource-Policy': 'same-origin',
      });
      res.end(JSON.stringify(data));
    };
    if (
      req.headers.host !== host ||
      req.headers.origin !== 'http://' + host ||
      req.method !== 'POST' ||
      req.headers['x-eut3k'] !== '1' ||
      req.headers['content-type'] !== 'application/json' ||
      (req.headers['sec-fetch-site'] && req.headers['sec-fetch-site'] !== 'same-origin')
    ) {
      return reply(403, { error: 'Use the local Rack programmer.' });
    }
    const length = Number(req.headers['content-length']);
    if (!Number.isInteger(length) || length < 2 || length > 202000)
      return reply(413, { error: 'Invalid request size.' });
    try {
      const chunks = [];
      for await (const b of req) chunks.push(b);
      const data = JSON.parse(Buffer.concat(chunks).toString());
      return reply(200, perform(req.url, data));
    } catch (err) {
      const message =
        err.code || err instanceof TypeError || err instanceof SyntaxError
          ? 'Could not access the Rack link. Check the filename and folder permissions.'
          : err.message;
      return reply(409, { error: message });
    }
  };
}
