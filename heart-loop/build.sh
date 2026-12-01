#!/usr/bin/env bash
# The Heart That Operates Itself: rebuild the 7.5 s loop from the four stills in sources/.
set -euo pipefail
cd "$(dirname "$0")"
python3 src/prep.py                         # align and tone-match the stills -> build/*_1080.png
python3 src/sound.py                        # build/heart_loop.wav (+ _x3): five bars
python3 src/rig.py --size 1080 --credit     # build/f: the 225 frames
python3 src/encode.py                       # the posted cut, the x3 and the cover
python3 ../tools/loop_gate.py build/heart_operates_itself_1080.mp4 --bpm 160 --beats 4 --bars 5 || true
