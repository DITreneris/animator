#!/bin/sh
# E07, the whole film from Tomas's three clips: sh build.sh <out.mp4>      needs UPTIMEZ_CANON
set -e; cd "$(dirname "$0")"; W=${E07_WORK:-/tmp/e07/parts}; mkdir -p "$W" /tmp/e07
python3 e07_shot1_clip.py gemini/clips/cannon.mp4 "$W/cannon.mp4"; python3 e07_shot6_clip.py gemini/clips/hands.mp4 "$W/hands.mp4" $E07_ST/6; python3 e07_shot8_clip.py gemini/clips/end.mp4 "$W/end.mp4" $E07_ST/8
python3 e07_rough.py "$W" "$1" $E07_ST/m
