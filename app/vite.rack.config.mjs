// Separate local build. The stock Pages workflow continues to ship dist/.
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  root: 'rack',
  base: '/',
  envDir: false,
  publicDir: resolve('public'),
  build: {
    outDir: resolve('dist-rack'),
    emptyOutDir: true,
    copyPublicDir: false,
    rollupOptions: { input: [resolve('rack/index.html'), resolve('rack/PROG.html')] },
  },
  plugins: [
    react(),
    {
      name: 'rack-resources',
      generateBundle() {
        // Copy an explicit list. Never serve firmware staged in public/firmware.
        for (const asset of [
          'brand/t3k.svg',
          'brand/tone3000.svg',
          'fonts/RobotoMono-Regular.ttf',
          'fonts/RobotoMono-Bold.ttf',
          'fonts/RobotoMono-LICENSE.txt',
        ]) {
          this.emitFile({ type: 'asset', fileName: asset, source: readFileSync(resolve('public', asset)) });
        }
        for (const [fileName, path] of [
          ['LICENSE-pedal.txt', '../LICENSE'],
          ['Reference.namb', '../embedded/weights/a2lite.namb'],
          ['LICENSE-embedded.txt', '../embedded/LICENSE'],
          ['NOTICE-embedded.txt', '../embedded/NOTICE'],
        ]) {
          this.emitFile({ type: 'asset', fileName, source: readFileSync(resolve(path)) });
        }
      },
    },
  ],
});
