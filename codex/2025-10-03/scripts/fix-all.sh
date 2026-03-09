#!/usr/bin/env bash
set -euo pipefail

pushd "$(dirname "$0")/.." >/dev/null

if command -v npm >/dev/null 2>&1; then
  pushd frontend >/dev/null
  npm install
  npm run build
  popd >/dev/null
else
  echo "npm not found; skipping frontend build" >&2
fi

if command -v python >/dev/null 2>&1; then
  python -m venv .venv
  source .venv/bin/activate
  pip install --upgrade pip
  pip install -r backend/requirements.txt
  python -m compileall backend
fi

popd >/dev/null
