#!/bin/sh
# Loudness: -14 to -16 LUFS, true peak under -1 dBTP (uptimez/CLAUDE.md, G5).
# Ruby TV 2, How to Be a Politician's Wife -> $WORK/Ruby_TV_2_Suzan.mp4      sh build.sh <uptimez repo> [work dir]
set -e
H=$(cd "$(dirname "$0")" && pwd); S=$(cd "$H/../../.." && pwd); W=${2:-/tmp/ruby_tv_2}; mkdir -p "$W"; export OPENBLAS_NUM_THREADS=1; cd "$H"
python3 suzan_record_montage_v3.py "$S" "$1" "$W"
python3 film.py "$S" "$1" "$W" 0 2          # one half after the other: each takes 3 GB
python3 film.py "$S" "$1" "$W" 1 2
printf "file '%s/part0.mp4'\nfile '%s/part1.mp4'\n" "$W" "$W" > "$W/parts.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/parts.txt" -i "$W/mix.wav" -map 0:v -map 1:a -af "volume=4.6dB,alimiter=limit=0.70:level=disabled:attack=2:release=60" -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart "$W/Ruby_TV_2_Suzan.mp4"
