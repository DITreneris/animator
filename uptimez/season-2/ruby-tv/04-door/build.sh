#!/bin/bash
# bash build.sh <season-2> <uptimez repo> <work dir> <out.mp4> ; SHOTS="0 3" renders only those shots again
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1; W="$3"
printf '%s\n' ${SHOTS:-0 1 2 3 4 5 6 7 8 9 10 11} | xargs -P 2 -I{} python3 film.py "$1" "$2" "$3" {} > "$W/build.log" 2>&1
python3 film.py "$1" "$2" "$3" sound >> "$W/build.log" 2>&1
for i in 00 01 02 03 04 05 06 07 08 09 10 11; do echo "file seg$i.mp4"; done > "$W/segs.txt"
ffmpeg -y -v error -f concat -i "$W/segs.txt" -i "$W/door.wav" -c:v copy -c:a aac -b:a 256k -movflags +faststart "$4"
