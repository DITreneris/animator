#!/usr/bin/env bash
# Linux / WSL. Use a user-provided checkout, never modify or switch its revision.
set -euo pipefail
if [[ -n ${1:-} ]]; then export ANIMATOR_ROOT="$(cd "$1" && pwd -P)"; fi
cd "$(dirname "$0")"
for bin in python3 fc-match ffmpeg ffprobe; do
  command -v "$bin" >/dev/null || { echo "Missing $bin. See README.md"; exit 2; }
done
if [[ ! -x .venv/bin/python ]]; then python3 -m venv .venv; fi
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python check.py
export FONTCONFIG_FILE="$PWD/out/fontconfig.xml"
.venv/bin/python render.py
