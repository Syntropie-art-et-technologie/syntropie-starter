#!/usr/bin/env bash
# syntropie-starter — lancement local du socle.
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install -q -r requirements.txt
fi
echo "syntropie-starter → http://127.0.0.1:8000  (santé : /sante, API : /api/evenements)"
exec .venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
