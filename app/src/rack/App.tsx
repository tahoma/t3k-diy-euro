import { useState, useEffect, useRef } from 'react';
import { X } from 'lucide-react';
import { PUBLISHABLE_KEY, REDIRECT_URI, presetsKey } from './config';
import { startOAuthPopup, handleOAuthCallbackFromPopup } from '../tone3000-client';
import type { OAuthPopupOptions } from '../tone3000-client';
import { t3kClient } from './client';
import type { Model, EmbeddedUser } from '../types';
import type { Preset, BlockKind, NamKind, Slot } from '../lib/flash';
import { emptyPresets, isNamFile, isIrFile, isNamKind } from '../lib/flash';
import { parseModel } from './local';
import { loadPresets, savePresets } from '../lib/store';
import { Header } from './Header';
import { Chain } from '../components/Chain';
import { BlockDetail } from '../components/BlockDetail';
import { PresetPreview, previewKey, hasBlocks } from '../components/PresetPreview';
import { RackBank } from './RackBank';
import { Spinner } from '../components/Spinner';

// Popup side of the OAuth flow: relay the callback to the opener and close.
// BroadcastChannel covers the case where window.opener was cleared by a cross-origin login.
export function relayPopupCallback() {
  if (!(window.opener || sessionStorage.getItem('t3k_popup_mode') === '1')) return;
  const q = new URLSearchParams(window.location.search);
  if (!q.has('code') && !(q.has('error') && q.has('state')) && !q.has('canceled')) return;
  const msg = {
    type: 't3k_oauth_callback',
    code: q.get('code'),
    state: q.get('state'),
    error: q.get('error'),
    tone_id: q.get('tone_id'),
    canceled: q.get('canceled') === 'true',
  };
  if (window.opener) {
    window.opener.postMessage(msg, window.location.origin);
  } else {
    const bc = new BroadcastChannel('t3k_oauth');
    bc.postMessage(msg);
    bc.close();
  }
  history.replaceState(null, '', '/');
  window.close();
  return true;
}

const KINDS = ['nam', 'nam2', 'ir'] as const;
// Slot 1 is an A2 capture. Slot 2 takes a second capture or a cab IR, so its
// picker is open to both formats and every gear but spaces (room/reverb IRs);
// IR tones pass through the architecture filter untouched.
const SELECT_OPTIONS: Record<Slot, OAuthPopupOptions> = {
  1: { prompt: 'select_tone', format: 'nam', architecture: 2, menubar: true, preview: true },
  2: {
    prompt: 'select_tone',
    architecture: 2,
    gears: 'amp_amp-cab_pedal_outboard_cab_experimental',
    menubar: true,
    preview: true,
  },
};

// The last session's presets come back from localStorage (without the parsed
// .nam, which is re-downloaded once signed in).
const restored = loadPresets(presetsKey);

export default function App() {
  const [user, setUser] = useState<EmbeddedUser | null>(null);
  const [presets, setPresets] = useState<Preset[]>(() => restored?.presets ?? emptyPresets());
  const [selected, setSelected] = useState(restored?.selected ?? 0);
  const [previewInput, setPreviewInput] = useState<string | null>(restored?.previewInput ?? null);
  const [block, setBlock] = useState<BlockKind>('nam');
  const [loading, setLoading] = useState(false);
  // Number of .nam downloads in flight (restore and sync check several at once).
  const [checkCount, setCheckCount] = useState(0);
  const checking = checkCount > 0;
  const [browsing, setBrowsing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const popup = useRef<Window | null>(null);
  // Which chain slot the open select popup is for.
  const target = useRef<{ preset: number; slot: Slot }>({ preset: 0, slot: 1 });

  const updatePreset = (i: number, fn: (p: Preset) => Preset) =>
    setPresets((prev) => prev.map((p, j) => (j === i ? fn(p) : p)));

  // Remember the session for next time.
  useEffect(() => savePresets(presets, selected, previewInput, presetsKey), [presets, selected, previewInput]);

  // Download and validate a .nam; store the parsed JSON on the block or report why not.
  const checkNam = async (i: number, kind: NamKind, model: Model) => {
    setCheckCount((c) => c + 1);
    setError(null);
    try {
      const res = await t3kClient.fetchFile(model.model_url);
      if (!res.ok) throw new Error(`Download failed: ${res.status}`);
      const bytes = new Uint8Array(await res.arrayBuffer());
      parseModel(bytes);
      const namJson = JSON.parse(new TextDecoder().decode(bytes));
      updatePreset(i, (p) => (p[kind]?.model.id === model.id ? { ...p, [kind]: { ...p[kind]!, namJson } } : p));
    } catch (err) {
      setError(`${model.name}: ${(err as Error).message}`);
    } finally {
      setCheckCount((c) => c - 1);
    }
  };

  // Re-validate every NAM block that has no parsed .nam yet (restored or synced).
  const checkPending = (list: Preset[]) => {
    list.forEach((p, i) => {
      for (const kind of ['nam', 'nam2'] as const) {
        const b = p[kind];
        if (b && b.namJson == null) checkNam(i, kind, b.model);
      }
    });
  };

  const setModel = (model: Model) => {
    const i = selected;
    const kind = detailKind;
    if (isNamKind(kind)) {
      updatePreset(i, (p) => (p[kind] ? { ...p, [kind]: { ...p[kind]!, model, namJson: null } } : p));
      checkNam(i, kind, model);
    } else {
      updatePreset(i, (p) => (p.ir ? { ...p, ir: { ...p.ir, model } } : p));
    }
  };

  // Restore a stored session.
  useEffect(() => {
    if (!t3kClient.isConnected()) return;
    t3kClient
      .getUser()
      .then((me) => {
        setUser(me);
        if (restored) checkPending(restored.presets);
      })
      .catch(() => setError('Use Browse TONE3000 to reconnect your account.'));
  }, []);

  useEffect(() => {
    const onMessage = async (event: MessageEvent) => {
      if (event.origin !== location.origin || event.data?.type !== 't3k_oauth_callback') return;
      if (event.source && event.source !== popup.current) return;
      if (!event.data.state || sessionStorage.getItem('t3k_state') !== event.data.state) return;
      popup.current = null;
      const result = await handleOAuthCallbackFromPopup(PUBLISHABLE_KEY, REDIRECT_URI, event);
      setBrowsing(false);
      if (!result) return;
      if (!result.ok) {
        if (result.error !== 'canceled')
          setError(
            'TONE3000 sign-in failed. Check the publishable key and registered redirect URI in Connection settings.',
          );
        return;
      }
      t3kClient.setTokens(result.tokens);

      if (!user) {
        t3kClient
          .getUser()
          .then(setUser)
          .catch(() => {});
        checkPending(presets);
      }
      if (result.canceled || !result.toneId) return;
      if (!/^[1-9][0-9]*$/.test(result.toneId)) {
        setError('Unexpected TONE3000 selection. Please choose a tone again.');
        return;
      }

      const { preset: i, slot } = target.current;
      setLoading(true);
      try {
        const [tone, list] = await Promise.all([
          t3kClient.getTone(result.toneId),
          t3kClient.listModels(result.toneId),
        ]);
        // Slot 2 accepts either format; the tone's files decide which block it becomes.
        const nams = list.data.filter(isNamFile);
        const irs = slot === 2 ? list.data.filter(isIrFile) : [];
        const kind: BlockKind = nams.length ? (slot === 1 ? 'nam' : 'nam2') : 'ir';
        const models = kind === 'ir' ? irs : nams;
        if (models.length === 0)
          throw new Error(slot === 1 ? 'No A2 models in this tone.' : 'No A2 models or IR files in this tone.');
        const blk = { tone, models, model: models[0] };
        if (isNamKind(kind)) {
          // Slot 2 holds one block: a new NAM replaces any IR, and vice versa.
          updatePreset(i, (p) => ({ ...p, ir: kind === 'nam2' ? null : p.ir, [kind]: { ...blk, namJson: null } }));
          setLoading(false);
          await checkNam(i, kind, models[0]);
        } else {
          updatePreset(i, (p) => ({ ...p, nam2: null, ir: blk }));
        }
        setSelected(i);
        setBlock(kind);
      } catch (err) {
        setError((err as Error).message || 'Could not load the tone. Try again.');
      } finally {
        setLoading(false);
      }
    };

    window.addEventListener('message', onMessage);
    const bc = new BroadcastChannel('t3k_oauth');
    bc.onmessage = onMessage;
    return () => {
      window.removeEventListener('message', onMessage);
      bc.close();
    };
  }, [user, presets]);

  // Clear the browsing state if the popup is closed without a result.
  useEffect(() => {
    if (!browsing) return;
    const id = setInterval(() => {
      if (popup.current?.closed) {
        setBrowsing(false);
        popup.current = null;
      }
    }, 500);
    return () => clearInterval(id);
  }, [browsing]);

  const open = async (options: OAuthPopupOptions) => {
    setError(null);
    setBrowsing(true);
    try {
      popup.current = await startOAuthPopup(PUBLISHABLE_KEY, REDIRECT_URI, options);
      if (!popup.current) {
        sessionStorage.removeItem('t3k_state');
        sessionStorage.removeItem('t3k_code_verifier');
        throw new Error('Allow pop-ups from localhost:3001, then choose Browse TONE3000 again.');
      }
    } catch (err) {
      setBrowsing(false);
      setError((err as Error).message);
    }
  };
  const busy = browsing || loading || checking;
  const select = (slot: Slot) => {
    if (busy) return;
    target.current = { preset: selected, slot };
    open(SELECT_OPTIONS[slot]);
  };
  const remove = (kind: BlockKind) => updatePreset(selected, (p) => ({ ...p, [kind]: null }));

  const preset = presets[selected];
  // Show the chosen block, else fall back to whatever is assigned (block 1 first).
  const detailKind: BlockKind = (preset[block] ? block : KINDS.find((k) => preset[k])) ?? 'nam';
  const detail = preset[detailKind];

  return (
    <>
      <Header user={user} />

      {error && (
        <div className="banner banner-error banner-top">
          <span>{error}</span>
          <button className="btn-icon plain" onClick={() => setError(null)} aria-label="Dismiss">
            <X size={14} />
          </button>
        </div>
      )}
      <div className="rack-home cloud">
        <div className="rack-title">
          <h1>
            euT3K <span>/</span> Rack programmer
          </h1>
          <div className="rack-nav">
            <a className="text-link" href="/?local=1" target="_blank" rel="noopener noreferrer">
              Local files ↗
            </a>
            <a className="text-link" href="/?setup=1">
              Connection settings
            </a>
          </div>
        </div>
        <main className="main">
          <section className="card">
            <div className="section-title">
              <span className="label">Preset {selected + 1}</span>
              <button className="btn browse" disabled={busy} onClick={() => select(1)}>
                {busy && <Spinner />}
                {browsing ? 'Waiting for TONE3000' : 'Browse TONE3000'}
              </button>
            </div>
            <Chain
              preset={preset}
              active={detailKind}
              checking={checking}
              onOpen={setBlock}
              onSwap={select}
              onRemove={remove}
            />
            {!hasBlocks(preset) && (
              <div className="empty-guide">
                <h2>Choose your first capture</h2>
                <p>
                  Use the left tile for an amp or pedal. Add a second model or cabinet impulse on the right, then
                  preview the chain.
                </p>
                <span className="label">NAM A2-Lite · 48 kHz</span>
              </div>
            )}
            {hasBlocks(preset) && (
              <PresetPreview
                client={t3kClient}
                key={previewKey(preset, selected)}
                index={selected}
                preset={preset}
                checking={checking}
                input={previewInput}
                onInput={setPreviewInput}
              />
            )}
            {detail && <BlockDetail kind={detailKind} block={detail} checking={checking} onModel={setModel} />}
          </section>
          <RackBank
            presets={presets}
            selected={selected}
            syncing={busy}
            onSelect={(i) => {
              if (!busy) {
                setSelected(i);
                setBlock('nam');
              }
            }}
          />
        </main>
        <section className="rack-help">
          <strong>Connect your module</strong>
          <p>
            In Rack, click <b>PROG → Link slots 1–4 to browser</b> and save a new <b>.eut3k</b> file in{' '}
            <b>~/Music/euT3K/</b>. Choose <b>Send preset {selected + 1} to Rack</b> and confirm the filename. Only
            P{selected + 1} changes. Save your patch to keep the bank.
          </p>
          <p>
            SEL cycles through P1–P4. Turn to browse. Click the knob without dragging or click the number to load.
            An empty slot keeps the last model playing. The preset list above shows your web selections.
          </p>
        </section>
      </div>
    </>
  );
}
