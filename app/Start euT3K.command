#!/bin/zsh
# macOS convenience launcher. See rack/README.md for initial setup.
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if [[ ! -f dist-rack/index.html ]]; then
  echo 'Build the Rack programmer with npm run build:rack first. See rack/README.md.'
  exit 1
fi
if curl -fsS --max-time 2 http://localhost:3001/PROG.html 2>/dev/null | cmp -s - dist-rack/PROG.html; then
  open http://localhost:3001/
  exit 0
fi
echo 'Open http://localhost:3001/ in your browser. Use Control-C to stop this session.'
exec node scripts/serve-rack.mjs --open
