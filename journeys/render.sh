#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
MMDC="${MMDC:-$HOME/.hermes/cache/scratch/mmdc/node_modules/.bin/mmdc}"
if [ ! -x "$MMDC" ]; then
  echo "mmdc not found. Install with: npm install @mermaid-js/mermaid-cli" >&2
  exit 1
fi
for src in *.mmd; do
  name="${src%.mmd}"
  "$MMDC" -i "$src" -o "svg/${name}.svg" -c mermaid-config.json -C mermaid.css -p puppeteer-config.json -b "#fdf6fb" --no-font-embed -q
  "$MMDC" -i "$src" -o "png/${name}.png" -c mermaid-config.json -C mermaid.css -p puppeteer-config.json -b "#fdf6fb" -s 2 -q
  echo "rendered ${name}"
done
