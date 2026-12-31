#!/bin/bash
# Vote for Her, from git alone: every folder of drawings, then the film (1080x1920, 24 a second, 985 frames, 41.0 s) or its covers.
#   ./build_vote.sh <uptimez repo> <Sofia's clip: Bug_in_My_Sobriety_FINAL_1080.mp4> <work folder> <out.mp4>       env COVERS=1: the covers only   SIZE=540: a small copy
# The takes come from uptimez, the-blueprint/rough_work/gags/library_v1 (dad_pays, dad_cash_grows, zoe_fame_wind, zoe_pours, vale_drum).
# Sofia's clip is not in git (45 MB): dj-jay/sofia-bug-in-my-sobriety/film makes it. Needs ffmpeg, opencv, pycairo, scipy, soundfile. About 25 minutes on two cores.
set -e
CANON=$(realpath "$1"); CLIP=$(realpath "$2"); mkdir -p "$3"; W=$(realpath "$3"); OUT=$(realpath -m "$4"); cd "$(dirname "$0")"; LIB="$CANON/the-blueprint/rough_work/gags/library_v1"
take() { [ -s "$W/$2/001.png" ] || { mkdir -p "$W/$2"; ffmpeg -v error -i "$LIB/$1/take.mp4" -fps_mode passthrough "$W/$2/%03d.png"; }; }
take zoe_fame_wind zw; take zoe_pours zp; take dad_pays dv; take vale_drum vv; take dad_cash_grows dg2
sofia() { [ -s "$W/$2/039.png" ] || UPTIMEZ="$CANON" BUG_WORK="$W/bug" python3 wom_vote_sofia.py "$1" "$W/$2"; }
sofia gag dg; sofia talk dt; sofia look dl; SONG=10.505 sofia song dx
export UPTIMEZ_CANON="$CANON" SIZE="${SIZE:-1080}"; A=("$PWD/vote_parts" "$W/f" "$CLIP" "$W/dg" "$OUT" "$W/zw" "$W/dt" "$PWD/voices_vote/fan.wav")
if [ -n "$COVERS" ]; then ONLY=ABCD python3 cover_vote_v1.py "${A[@]}"; exit; fi
for a in $(seq 0 165 984); do ONLY_F=$(python3 -c "print(','.join(map(str, range($a, min(985, $a + 165)))))") python3 wom_vote_film_v1.py "${A[@]}"; done      # in six parts: all at once ran out of memory
SOUND=1 python3 wom_vote_film_v1.py "${A[@]}"
