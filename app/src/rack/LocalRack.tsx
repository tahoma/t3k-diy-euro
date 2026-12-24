import { useState, useEffect } from 'react';
import { Plus, ArrowRight, X } from 'lucide-react';
import { RackBank } from './RackBank';
import { Header } from './Header';
import { parseModel, readWave } from './local';
import { buildBank, type BankPreset } from '../lib/bank';

interface Entry extends BankPreset {
  second?: string;
}
const empty = (): Entry => ({ name: '', namb: new Uint8Array(), namb2: null, ir: null });

export function LocalRack() {
  const [bank, setBank] = useState<Entry[]>(() => Array.from({ length: 4 }, empty));
  const [slot, setSlot] = useState(0);
  const [error, setError] = useState('');
  const [example, setExample] = useState<Uint8Array>();
  const [busy, setBusy] = useState(false);
  const ref = (data: Uint8Array): Entry => ({ ...empty(), name: 'A2-Lite reference', namb: data });
  useEffect(() => {
    let active = true;
    fetch('/Reference.namb')
      .then((r) => r.arrayBuffer())
      .then((buf) => {
        if (!active) return;
        const data = parseModel(new Uint8Array(buf));
        setExample(data);
        setBank((b) => b.map((e, i) => (i === 0 && !e.namb.length ? ref(data) : e)));
      })
      .catch((e) => setError(e.message));
    return () => {
      active = false;
    };
  }, []);
  function change(i: number, item: Entry) {
    setSlot(i);
    setError('');
    setBank((b) => b.map((p, j) => (i === j ? item : p)));
  }
  async function choose(i: number, second: boolean, file?: File) {
    if (!file) return;
    setBusy(true);
    try {
      if (!file.size || file.size > 16 * 1024 * 1024) throw Error('Use a file under 16 MB.');
      const data = new Uint8Array(await file.arrayBuffer());
      const name = file.name
        .replace(/\.(nam|namb|wav)$/i, '')
        .replace(/[^ -~]/g, '?')
        .slice(0, 31);
      const wav = second && /\.wav$/i.test(file.name);
      change(
        i,
        second
          ? { ...bank[i], second: name, ir: wav ? readWave(data) : null, namb2: wav ? null : parseModel(data) }
          : { ...bank[i], name, namb: parseModel(data) },
      );
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  }
  function download() {
    const blob = new Blob([new Uint8Array(buildBank(bank))], { type: 'application/octet-stream' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'euT3K-bank.bin';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  return (
    <>
      <Header user={null} />
      <div className="rack-home">
        <div className="rack-title">
          <h1>
            euT3K <span>/</span> Rack programmer
          </h1>
          <a href="/" className="text-link" target="_blank" rel="noopener noreferrer">
            Browse TONE3000 ↗
          </a>
        </div>
        <main className="main">
          <section className="card">
            <div className="section-title">
              <span className="label">Preset chains</span>
              <button className="text-link" onClick={download} disabled={busy || !bank.some((b) => b.namb.length)}>
                Export .bin
              </button>
            </div>
            {bank.map((entry, i) => (
              <div key={i} className={'rack-row' + (i === slot ? ' chosen' : '')} onClick={() => setSlot(i)}>
                <button className="slot-num" aria-label={'Preset ' + (i + 1)}>
                  0{i + 1}
                </button>
                {[false, true].map((second) => {
                  const name = second ? entry.second : entry.name;
                  const disabled = busy || (second && !entry.namb.length);
                  return (
                    <div key={String(second)} className="rack-block">
                      {second && <ArrowRight size={15} />}
                      <label className={disabled ? 'disabled' : ''}>
                        <span className="label">
                          {second ? (entry.ir ? 'Cabinet' : entry.namb2 ? 'Model 2' : 'Optional') : 'Model 1'}
                        </span>
                        <strong>
                          {!name && <Plus size={14} />}
                          {name || (second ? 'NAM or WAV' : 'Load NAM')}
                        </strong>
                        <input
                          type="file"
                          aria-label={'Preset ' + (i + 1) + ' block ' + (second ? 2 : 1)}
                          disabled={disabled}
                          accept={second ? '.nam,.namb,.wav' : '.nam,.namb'}
                          onChange={(e) => {
                            void choose(i, second, e.target.files?.[0]);
                            e.target.value = '';
                          }}
                        />
                      </label>
                      {name && (
                        <button
                          className="remove"
                          disabled={busy}
                          aria-label={'Remove ' + name}
                          onClick={() =>
                            change(i, second ? { ...entry, ir: null, namb2: null, second: '' } : empty())
                          }
                        >
                          <X size={15} />
                        </button>
                      )}
                    </div>
                  );
                })}
              </div>
            ))}
            <div className="tools">
              <button
                className="text-link"
                disabled={busy || !example}
                onClick={() => example && change(slot, ref(example))}
              >
                Use reference in preset {slot + 1}
              </button>
              <a className="text-link" href="/PROG.html" target="_blank" rel="noreferrer">
                Edit an existing bank ↗
              </a>
            </div>
            {error && (
              <p className="banner banner-error" role="alert">
                {error}
              </p>
            )}
          </section>
          <RackBank presets={[]} local={bank} selected={slot} onSelect={setSlot} syncing={busy} />
        </main>
        <section className="rack-help">
          <strong>Connect to euT3K or euT3Ks</strong>
          <p>
            In Rack, click <b>PROG → Link slots 1–4 to browser</b> and save a new <b>.eut3k</b> file in{' '}
            <b>~/Music/euT3K/</b>. Choose <b>Send to Rack</b> and confirm the filename.
          </p>
          <p>
            Sending replaces all four linked slots, including empty ones. Save your Rack patch to keep the bank.
            Use{' '}
            <a href="/PROG.html" target="_blank" rel="noreferrer">
              the link editor
            </a>{' '}
            to read existing presets before changing them.
          </p>
        </section>
      </div>
    </>
  );
}
