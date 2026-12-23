#!/usr/bin/env bash
# PAYDAY: ./build.sh stems | A | B | all      (UPTIMEZ_CANON, PAYDAY_SONG, UVR_MODEL, PAYDAY_OUT: see src/payday_paths.py)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE/src"
OUT="$(python3 -c 'import payday_paths as p;print(p.OUT)')"
[ -f "$OUT/gem/d1_raw.png" ] || python3 gem_cut.py
stems(){ # the voices out of the song, one short piece at a time (memory)
  while read -r n a b; do python3 sep.py "$n" "$a" "$b"; done <<< "b0 119.5 124.5
up 136.5 144.5
r0 152 159
r1 155 163
r2 162 169
r3 166 174
r4 171 176"
}
film(){ # version, mode, file prefix, name
  python3 film.py "$2" part 0 2 & a=$!; python3 film.py "$2" part 1 2 & b=$!; wait $a; wait $b
  python3 garsas.py "$1"
  printf "file %s0.mp4\nfile %s1.mp4\n" "$3" "$3" > "$OUT/$3.txt"
  ffmpeg -v error -y -f concat -safe 0 -i "$OUT/$3.txt" -i "$OUT/garsas_$1.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "$OUT/$4.mp4"
  python3 chk.py "$OUT/$4.mp4"
}
case "${1:-}" in
  stems) stems;;
  A) film A full full payday_A_building;;
  B) film B hd hd payday_B_cameras;;
  all) stems; "$HERE/build.sh" A; "$HERE/build.sh" B;;
  *) sed -n 2p "$HERE/build.sh"; exit 2;;
esac
