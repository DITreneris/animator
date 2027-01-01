#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="${DRAW_PY:-python3}"
AUDIO_PY="${AUDIO_PY:-$PY}"
export AUDIO_PY
$AUDIO_PY sound.py
./master.sh mix.wav fin.wav
$PY film.py
ffmpeg -v error -y -i HOODYZ_Wake_V6.mp4 -c:v copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -an HOODYZ_Wake_V6_bt709.mp4
mv HOODYZ_Wake_V6_bt709.mp4 HOODYZ_Wake_V6.mp4
ffmpeg -v error -y -i HOODYZ_Wake_V6.mp4 -i fin.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final_pre.mp4
ffmpeg -v error -y -i final_pre.mp4 -c:v copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -c:a copy -movflags +faststart final.mp4
rm -f final_pre.mp4
$PY covers.py
$PY cover_checks.py
mkdir -p ../covers
cp -f HOODYZ_Five_More_A.png HOODYZ_Five_More_B.png HOODYZ_Five_More_C.png ../covers/
