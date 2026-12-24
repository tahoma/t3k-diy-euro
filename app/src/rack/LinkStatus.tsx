import { useEffect, useState } from 'react';
import { listLinks, type LinkList, type RackLink } from './link';

export function useRackLinks() {
  const [result, setResult] = useState<LinkList>();
  const [choice, choose] = useState('');
  const [tick, refresh] = useState(0);
  useEffect(() => {
    if (location.hostname !== 'localhost') return;
    let mounted = true;
    let timer: number;
    async function poll() {
      try {
        const next = await listLinks();
        if (mounted) setResult(next);
      } catch {
        if (mounted) setResult(undefined);
      }
      if (mounted) timer = window.setTimeout(poll, document.hidden ? 6500 : 1600);
    }
    poll();
    return () => {
      mounted = false;
      window.clearTimeout(timer);
    };
  }, [tick]);
  const links = result?.links ?? [];
  const link = !choice && links.length === 1 ? links[0] : links.find((l) => l.id === choice);
  return { links, choice, link, choose, rejected: result?.rejected, refresh: () => refresh((i) => i + 1) };
}

export function LinkStatus({
  state,
  busy,
  onChange,
}: {
  state: ReturnType<typeof useRackLinks>;
  busy: boolean;
  onChange: () => void;
}) {
  const { link, links, choice, choose, rejected } = state;
  const picker = typeof (window as Window & { showOpenFilePicker?: unknown }).showOpenFilePicker === 'function';
  return (
    <section className="rack-link">
      <div className="section-title">
        <span className="label">Rack link</span>
        {link && (
          <span className={'link-indicator' + (link.match ? ' matched' : '')}>
            {link.match ? 'Autosave matches' : 'File found'}
          </span>
        )}
      </div>
      {links.length > 1 || (links.length && picker) || choice ? (
        <select
          aria-label="Rack link file"
          value={link?.id || choice}
          disabled={busy}
          onChange={(e) => {
            choose(e.target.value);
            onChange();
          }}
        >
          {(links.length !== 1 || (choice && !link && choice !== 'picker')) && (
            <option value="" disabled>
              Choose a link…
            </option>
          )}
          {links.map((it) => (
            <option key={it.id} value={it.id}>
              {it.name}
            </option>
          ))}
          {picker && <option value="picker">Browse for another file on send…</option>}
        </select>
      ) : null}
      {link ? (
        <CurrentLink file={link} />
      ) : (
        <div className="link-guide">
          {links.length > 1 && !choice ? (
            'Choose the file created by this module.'
          ) : choice === 'picker' ? (
            'Choose your .eut3k file when you send.'
          ) : (
            <>
              In Rack choose <b>PROG → Link slots 1–4 to browser</b>. Save a new file in <b>~/Music/euT3K/</b>.
              {picker && ' Or pick a file on send.'}
            </>
          )}
          {!!rejected && <div>Skipped {rejected} invalid or unsupported link(s).</div>}
        </div>
      )}
    </section>
  );
}

function CurrentLink({ file }: { file: RackLink }) {
  const [now, setNow] = useState(Date.now);
  useEffect(() => {
    const id = window.setInterval(() => setNow(Date.now()), 4000);
    return () => window.clearInterval(id);
  }, []);
  return (
    <>
      <div className="link-path">
        {file.location} / {file.name}
      </div>
      <details>
        <summary>{file.slots.filter(Boolean).length} of 4 slots filled in file</summary>
        {file.slots.map((name, i) => (
          <div key={i}>
            P{i + 1} · {name || 'Empty'}
          </div>
        ))}
      </details>
      {!file.match && now - file.time > 22000 && (
        <div className="link-guide">
          Check that PROG shows <b>Linked 1–4</b> for this file. Rack links expire on patch reload.
        </div>
      )}
    </>
  );
}
