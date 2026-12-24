import { useEffect, useRef, useState } from 'react';
import { PanelsTopLeft } from 'lucide-react';
import { buildBank, type BankPreset } from '../lib/bank';
import type { Preset } from '../lib/flash';
import { buildBankImage, emptyPresets, isReady } from '../lib/flash';
import { LinkStatus, useRackLinks } from './LinkStatus';
import { sendToRack } from './rack';
import { t3kClient } from './client';

import { Spinner } from '../components/Spinner';
import { Face } from '../components/Pedal';

interface Props {
  presets: Preset[];
  local?: BankPreset[];
  selected: number;
  syncing: boolean;
  onSelect: (i: number) => void;
}

export function RackBank({ local, presets, selected, syncing, onSelect }: Props) {
  const count = local ? local.filter((p) => p.namb.length).length : presets.filter(isReady).length;
  const [sending, setSending] = useState(false);
  const [rackMessage, setRackMessage] = useState('');
  const rack = useRackLinks();
  const notice = useRef<HTMLParagraphElement>(null);
  const [problem, setProblem] = useState(false);
  const busy = syncing || sending;
  useEffect(() => setRackMessage(''), [selected, rack.link?.id]);
  useEffect(() => {
    if (rackMessage) notice.current?.scrollIntoView({ block: 'nearest' });
  }, [rackMessage]);
  const pending = presets.some((p) => (p.nam || p.nam2 || p.ir) && !isReady(p));
  const canSendPreset = !local && isReady(presets[selected]);

  function prepare(only?: number) {
    const source = only === undefined ? presets : emptyPresets();
    if (only !== undefined) source[only] = presets[only];
    return local
      ? Promise.resolve(buildBank(local))
      : buildBankImage(source, async (url) => {
          const response = await t3kClient.fetchFile(url);
          if (!response.ok) throw new Error('Cabinet download failed. Check the selected IR.');
          return response.arrayBuffer();
        });
  }

  const send = async (only?: number, download = false) => {
    setSending(true);
    setProblem(false);
    setRackMessage(download ? 'Preparing bank…' : 'Preparing transfer…');
    try {
      if (download) {
        const bytes = new Uint8Array(await prepare());
        const a = document.createElement('a');
        a.href = URL.createObjectURL(new Blob([bytes], { type: 'application/octet-stream' }));
        a.download = 'euT3K-bank.bin';
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 30000);
        setRackMessage(
          'Download requested. Disconnect any browser link, then use PROG → Import bank in Rack. Import replaces all four slots.',
        );
        return;
      }
      if (rack.links.length > 1 && !rack.link && rack.choice !== 'picker') {
        throw new Error('Choose the link for this module first.');
      }
      const message = await sendToRack(() => prepare(only), only, rack.link);
      setRackMessage(message);
      rack.refresh();
    } catch (err) {
      const canceled = err instanceof DOMException && err.name === 'AbortError';
      setProblem(!canceled);
      setRackMessage(
        canceled
          ? 'Transfer canceled.'
          : (download ? 'Could not export. ' : 'Could not send to Rack. ') +
              (err instanceof Error ? err.message : String(err)),
      );
    } finally {
      setSending(false);
    }
  };

  return (
    <aside className="card">
      <div className="section-title">
        <span className="label">Rack bank</span>
        <span className="label">
          {count}/{local?.length ?? presets.length} ready
        </span>
      </div>
      <Face selected={selected} onSelect={onSelect} />
      {!local && (
        <div className="preset-list">
          {presets.map((p, i) => (
            <button
              key={i}
              className={i === selected ? 'active' : ''}
              aria-pressed={i === selected}
              onClick={() => onSelect(i)}
              disabled={busy}
            >
              <b>P{i + 1}</b>
              <span>{p.nam?.model.name || 'Empty'}</span>
            </button>
          ))}
        </div>
      )}
      <LinkStatus state={rack} busy={busy} onChange={() => setRackMessage('')} />
      <p ref={notice} role="status" className={'rack-result' + (problem ? ' failure' : '')}>
        {rackMessage ||
          (syncing
            ? 'Checking model files…'
            : pending
              ? 'Finish loading compatible models before sending all four.'
              : !local && !canSendPreset
                ? 'Choose a model for P' + (selected + 1) + ' to send it on its own.'
                : '')}
      </p>
      {!local && (
        <button
          className="btn btn-block btn-primary rack-send"
          disabled={!canSendPreset || busy}
          onClick={() => send(selected)}
          title="Leave the other three presets unchanged"
        >
          {sending ? <Spinner /> : <PanelsTopLeft size={14} />}Send preset {selected + 1} to Rack
        </button>
      )}
      <button
        className={local ? 'btn btn-block btn-primary pedal-sync rack-send' : 'btn btn-block pedal-sync'}
        disabled={count === 0 || pending || busy}
        onClick={() => send()}
        title="Replace all four slots in the link file, including empty slots"
      >
        {local && <PanelsTopLeft size={14} />}
        {local ? 'Send to Rack' : 'Replace all four presets'}
      </button>
      {!local && (
        <button
          className="text-link export-link"
          disabled={count === 0 || pending || busy}
          onClick={() => send(undefined, true)}
        >
          Download bank .bin for manual import
        </button>
      )}
    </aside>
  );
}
