import { useState } from 'react';
import { ArrowUpRight, Copy, ArrowRight, Check } from 'lucide-react';
import { CLIENT_KEY, PUBLISHABLE_KEY, REDIRECT_URI, isPublicClient, credentialsKey, presetsKey } from './config';
import { Header } from './Header';

export function disconnect() {
  localStorage.removeItem(credentialsKey);
  localStorage.removeItem(presetsKey);
  sessionStorage.removeItem('t3k_code_verifier');
  sessionStorage.removeItem('t3k_state');
  localStorage.removeItem(CLIENT_KEY);
  location.replace('/');
}

export function Connect() {
  const [notice, setNotice] = useState('');
  const [copied, setCopied] = useState(false);
  const [value, setValue] = useState('');
  const urlMismatch = location.origin !== REDIRECT_URI;
  return (
    <>
      <Header user={null} />
      <main className="rack-home setup">
        <div className="rack-title">
          <h1>
            euT3K <span>/</span> Rack programmer
          </h1>
          <a className="text-link" href="/?local=1">
            Use local files
          </a>
        </div>
        <form
          className="card"
          onSubmit={(e) => {
            e.preventDefault();
            const key = value.trim();
            if (!isPublicClient(key)) {
              setValue('');
              setNotice(
                'Enter only the publishable key starting with t3k_pub_. Leave the secret key on TONE3000.',
              );
              return;
            }
            if (PUBLISHABLE_KEY && key !== PUBLISHABLE_KEY) {
              localStorage.removeItem(credentialsKey);
              localStorage.removeItem(presetsKey);
            }
            localStorage.setItem(CLIENT_KEY, key);
            location.replace('/');
          }}
        >
          <span className="label">One-time setup</span>
          <h2>Connect to TONE3000</h2>
          <p>Browse captures, audition a chain and send a preset straight to euT3K or euT3Ks in VCV Rack.</p>
          <div className="step">
            <span className="step-num">1</span>
            <div className="step-body">
              <h3>Register this redirect URI</h3>
              <p>
                Open{' '}
                <a
                  className="text-link"
                  href="https://www.tone3000.com/settings"
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  TONE3000 Settings <ArrowUpRight size={13} />
                </a>{' '}
                → API Keys. Add this address to the allowed redirects and save it.
              </p>
              <button
                className="addr"
                type="button"
                onClick={async () => {
                  try {
                    await navigator.clipboard.writeText(REDIRECT_URI);
                    setCopied(true);
                  } catch {
                    setNotice('Copy the address shown above into the redirect URI field.');
                  }
                }}
              >
                <code>{REDIRECT_URI}</code>
                <span>
                  {copied ? <Check size={15} /> : <Copy size={15} />}
                  {copied ? 'Copied' : 'Copy'}
                </span>
              </button>
            </div>
          </div>
          <div className="step">
            <span className="step-num">2</span>
            <div className="step-body">
              <label htmlFor="public-key">Publishable key</label>
              <input
                id="public-key"
                autoComplete="off"
                spellCheck={false}
                placeholder="t3k_pub_…"
                value={value}
                onChange={(e) => {
                  const next = e.target.value;
                  if (/t3k_cs_/i.test(next)) {
                    setValue('');
                    setNotice('Secret keys are not accepted. Copy the publishable key only.');
                  } else {
                    setValue(next);
                    setNotice('');
                  }
                }}
              />
              <p>Saved only in this browser. Sign in on TONE3000 when the picker opens.</p>
            </div>
          </div>
          {notice && (
            <p className="banner banner-error" role="alert">
              {notice}
            </p>
          )}
          {urlMismatch ? (
            <a className="text-link" href={REDIRECT_URI}>
              Open the programmer at {REDIRECT_URI}
            </a>
          ) : (
            <button className="btn btn-primary rack-send" disabled={!value.trim()}>
              Save and continue <ArrowRight size={16} />
            </button>
          )}
          {PUBLISHABLE_KEY && (
            <div className="tools">
              <a className="text-link" href="/">
                Return to presets
              </a>
              <button type="button" className="text-link" onClick={disconnect}>
                Disconnect and forget key
              </button>
            </div>
          )}
        </form>
        <p className="setup-caption">
          Rack plays 48 kHz A2-Lite models. Your linked presets stay on this computer.
        </p>
      </main>
    </>
  );
}
