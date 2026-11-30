#!/usr/bin/env bash
# Minify every JavaScript file under src/ into static/ (same relative path).
# Run from anywhere; commit the regenerated static/**/*.js along with src/.
# Uses esbuild via `go run` (no Node needed); the version is pinned for reproducible output.
set -euo pipefail
cd "$(dirname "$0")/.."

ESBUILD_VERSION=v0.28.2

mapfile -t files < <(find src -name '*.js' | sort)
if [ "${#files[@]}" -eq 0 ]; then
  echo "no JavaScript files in src/" >&2
  exit 1
fi

# Per-file transform (no bundling): files stay independent classic scripts,
# so globals, service workers and <script> tags keep working unchanged.
go run "github.com/evanw/esbuild/cmd/esbuild@${ESBUILD_VERSION}" \
  --minify --target=es2020 --log-level=warning \
  --outdir=static --outbase=src "${files[@]}"

echo "minified ${#files[@]} JavaScript files: src/ -> static/"
