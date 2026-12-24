import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { T3kPlayerProvider } from 'neural-amp-modeler-wasm';
import '../index.css';
import './rack.css';
import App, { relayPopupCallback } from './App';
import { PUBLISHABLE_KEY } from './config';
import { Connect } from './Connect';
import { LocalRack } from './LocalRack';

if (!relayPopupCallback()) {
  const query = new URLSearchParams(location.search);
  createRoot(document.getElementById('root')!).render(
    <StrictMode>
      {query.get('local') === '1' ? (
        <LocalRack />
      ) : !PUBLISHABLE_KEY || query.get('setup') === '1' ? (
        <Connect />
      ) : (
        <T3kPlayerProvider>
          <App />
        </T3kPlayerProvider>
      )}
    </StrictMode>,
  );
}
