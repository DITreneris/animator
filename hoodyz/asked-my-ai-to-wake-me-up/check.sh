#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="${DRAW_PY:-python3}"
export ASR_DIR="${ASR_DIR:-/tmp/asr-models/sherpa-onnx-whisper-base.en}"
echo "=== QA ==="
$PY gates/qa.py final.mp4 435 lines.json
echo "=== ROOM ==="
$PY roomtone.py
echo "=== SAFE ==="
$PY safe.py
echo "=== DEADZONES ==="
$PY deadzones.py
echo "=== MOTION ==="
$PY gates/motion.py final.mp4 cuts.json
echo "=== CONTINUITY ==="
CUTS=$(cat continuity_cuts.txt)
$PY gates/continuity.py final.mp4 --cuts "$CUTS"
echo "=== ANATOMY ==="
$PY anatomy.py
echo "=== PROBE ==="
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames,color_primaries,color_transfer,color_space -of default=nw=1 final.mp4
echo CHECK_DONE
