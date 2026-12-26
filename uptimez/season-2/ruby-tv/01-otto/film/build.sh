#!/bin/sh
# Ruby TV 1, Dr. Otto -> <work dir>/Ruby_TV_1_Otto.mp4      sh build.sh <uptimez repo> [work dir]
set -e
H=$(cd "$(dirname "$0")" && pwd); S=$(cd "$H/../../.." && pwd); W=${2:-/tmp/ruby_tv_1}; mkdir -p "$W"; export OPENBLAS_NUM_THREADS=1; cd "$H"
[ -n "$SKIP" ] || { python3 film.py "$S" "$1" "$W" 0 2; python3 film.py "$S" "$1" "$W" 1 2; }
printf "file '%s/part0.mp4'\nfile '%s/part1.mp4'\n" "$W" "$W" > "$W/parts.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/parts.txt" -i "$W/mix.wav" -map 0:v -map 1:a -af "volume=${VOL:-6.6}dB,alimiter=limit=0.66:level=disabled:attack=2:release=60" -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart "$W/Ruby_TV_1_Otto.mp4"
