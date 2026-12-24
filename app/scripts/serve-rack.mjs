// Serve the programmer and link API on the same loopback origin.
import { preview } from 'vite';
import { homedir } from 'node:os';
import path from 'node:path';
import { existsSync } from 'node:fs';
import { rackLinks } from './rack-links.mjs';

const fixture = process.env.RACK_TEST_DIRECTORY;
const port = fixture ? Number(process.env.RACK_TEST_PORT || 3017) : 3001;
if (
  fixture &&
  (!path.isAbsolute(fixture) || !Number.isInteger(port) || port === 3001 || port < 1024 || port > 65535)
) {
  throw Error('Use an absolute test directory and a separate unprivileged port.');
}
if (!existsSync('dist-rack/index.html')) throw Error('Run npm run build:rack first.');
function optionalPath(variable, suffix) {
  if (fixture || !process.env[variable]) return null;
  const file = process.env[variable];
  if (!path.isAbsolute(file) || !file.toLowerCase().endsWith(suffix)) {
    throw Error(variable + ' must be an absolute path ending in ' + suffix);
  }
  return path.normalize(file);
}
const links = rackLinks({
  port,
  directory: fixture || path.join(homedir(), 'Music', 'euT3K'),
  extraFile: optionalPath('EUT3K_LINK', '.eut3k'),
  autosave: fixture ? path.join(fixture, 'patch.json') : optionalPath('EUT3K_AUTOSAVE', '.json'),
});
const app = await preview({
  configFile: false,
  envDir: false,
  base: '/',
  publicDir: false,
  build: { outDir: 'dist-rack' },
  preview: {
    port,
    host: 'localhost',
    strictPort: true,
    open: process.argv.includes('--open'),
    cors: false,
    headers: { 'Cache-Control': 'no-cache', 'X-Frame-Options': 'DENY' },
  },
  plugins: [
    {
      name: 'local-rack-link',
      configurePreviewServer(server) {
        server.middlewares.use(links);
      },
    },
  ],
});
app.printUrls();
