#!/usr/bin/env bash
# Vendor jayasree's runtime files from node_modules into static/, so the
# server can serve them with no bundler and no runtime npm/CDN dependency.
# Regenerated from package.json on every build — never committed (see .gitignore).
set -euo pipefail

SRC="node_modules/jayasree/src"
FONT_SRC="node_modules/@jayasree-stroke/ml-font"
DEST="linguaalayam/static/vendor/jayasree"

if [[ ! -d "$SRC" || ! -d "$FONT_SRC" ]]; then
    echo "ERROR: ${SRC} or ${FONT_SRC} not found. Run 'npm install' first." >&2
    exit 1
fi

rm -rf "$DEST"
mkdir -p "$DEST/ml-font"
cp "$SRC/index.js" "$SRC/style.css" "$DEST/"
# The OFL requires the licence texts to travel with the font data.
cp "$FONT_SRC"/{index.js,glyph-data.json,stroke-data.json,LICENSE-DATA} "$FONT_SRC"/OFL-*.txt "$DEST/ml-font/"

echo "Synced jayasree $(node -p "require('./${SRC}/../package.json').version") and ml-font $(node -p "require('./${FONT_SRC}/package.json').version") into ${DEST}"
