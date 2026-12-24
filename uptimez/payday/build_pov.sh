#!/usr/bin/env bash
# PAYDAY POV (Sofia in the lift): ./build_pov.sh [out.mp4]      (UPTIMEZ_CANON, PAYDAY_SONG, PAYDAY_OUT: see src/payday_paths.py)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE/src"
OUT="$(python3 -c 'import payday_paths as p;print(p.OUT)')"; SONG="$(python3 -c 'import payday_paths as p;print(p.SONG)')"; UZ="${UPTIMEZ_CANON:?a checkout of DITreneris/uptimez}"
L=the-blueprint/rough_work/pic_hands/sofia_gemini/library_v3; S="$OUT/sofia"; SEAT="$S/look_seated_1-4.png"
if [ ! -f "$S/319.png" ]; then      # her seated sheet and faces live on this uptimez branch until it is merged
  mkdir -p "$S"; git -C "$UZ" fetch -q --depth 1 origin sofia-s2-hands-looks
  git -C "$UZ" show "FETCH_HEAD:$(git -C "$UZ" ls-tree -r --name-only FETCH_HEAD | grep look_seated_1-4.png | head -1)" > "$SEAT"
  for n in 315 316 317 319; do git -C "$UZ" show "FETCH_HEAD:$L/faces/cut/$n.png" > "$S/$n.png"; done
fi
python3 pov_sound.py "$SONG" "$HERE/voice/going_up_sofia.wav" "$OUT/pov_sound.wav"
python3 pov_film.py "$SEAT" "$S" part 0 2 2 & a=$!; python3 pov_film.py "$SEAT" "$S" part 1 2 2 & b=$!; wait $a; wait $b
printf "file povf0.mp4\nfile povf1.mp4\n" > "$OUT/povf.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$OUT/povf.txt" -i "$OUT/pov_sound.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart "${1:-$OUT/payday_pov.mp4}"
python3 cover_pov.py "$SEAT" "$S" up
