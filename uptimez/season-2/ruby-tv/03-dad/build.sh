#!/bin/sh
# Ruby TV 3, LOST COUNT -> <work dir>/Ruby_TV_3_LOST_COUNT.mp4      sh build.sh <uptimez repo> [work dir]
# one file a shot: SHOTS="13 14" sh build.sh ... renders only those again and joins everything
set -e
H=$(cd "$(dirname "$0")" && pwd); S=$(cd "$H/../.." && pwd); W=${2:-/tmp/ruby_tv_3}; mkdir -p "$W"; export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 "$H/work/film.py" "$S" "$1" "$W" sound
for i in ${SHOTS:-$(seq 0 17)}; do python3 "$H/work/film.py" "$S" "$1" "$W" "$i"; done
: > "$W/film.txt"; for i in $(seq -w 0 17); do echo "file '$W/seg$i.mp4'" >> "$W/film.txt"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$W/film.txt" -i "$W/film.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$W/Ruby_TV_3_LOST_COUNT.mp4"
