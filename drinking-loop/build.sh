#!/bin/sh
# ONE MORE.: sources/ holds drink_01.png .. drink_16.png (the 16 generated frames; not in git).
# data/glass.npz holds the empty glass (Gemini edit 2 of drink_01, aligned) and the traced glass masks.
set -e
cd "$(dirname "$0")"
python3 src/rig.py --part 0/2 & python3 src/rig.py --part 1/2; wait                    # build/f, 225 frames
python3 src/rig.py --fps 60 --part 0/2 & python3 src/rig.py --fps 60 --part 1/2; wait  # build/f60, 450
python3 src/sound.py
python3 src/encode.py 30
python3 src/encode.py 60
python3 ../tools/loop_gate.py build/one_more_1080.mp4 --bpm 120 --beats 3 --bars 5
