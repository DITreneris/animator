#!/usr/bin/env bash
# Every Night at Midnight: rebuild the 6 s loop from the source frames in sources/.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build && cd build
python3 ../src/load.py            # frames.npz: main frames + devil in-betweens at 1080x1920
python3 ../src/load_start.py      # startframes.npz: the 17 smoke in-betweens
python3 ../src/plate2.py          # plate.npy: median stage plate (needed for the first alpha pass)
python3 ../src/cleanplate.py      # cleanplate.npy: empty stage from frame 0001, dancer painted out
python3 ../src/stage_a_frames.py  # out11/ + seq11.txt: spin, swallow, devil spin, return on the clean stage
python3 ../src/new_frames.py     # newframes.npz: the six frames generated on 29 Nov, placed on the stage
python3 ../src/music.py           # macabre_loop.wav (+ _x3): synthesized 120 BPM waltz, 7.5 s (5 bars) seamless
python3 ../src/stage_b_render.py  # out/ frames, every_night_at_midnight_1080.mp4 and _540_x3.mp4
python3 ../src/social_cut.py      # every_night_at_midnight_social_1080.mp4 (+ _1080_x3, _540_x3): starts one bar in; cover.png (3.0 s)
