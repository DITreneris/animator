#!/usr/bin/env bash
# BLACKOUT: rebuild the 7.5 s loop. Needs data/ (not in the repo): keys.npz (the 22 stabilised keys),
# wheel_median.npy, wheel_dark.npy, disc_mask.npy, wheel_layers.npz.
set -euo pipefail
cd "$(dirname "$0")"
ALL=$(seq 0 224)
python3 src/rig.py                          # build/out3: keys morphed, shutter rigged, spokes, flame, brain
python3 src/fix_tube.py $ALL                # build/out3b: brain + tube locked to one drawing, brain beat
python3 src/tube_pulse.py $ALL              # build/out3e: the wave up the tube, eye -> brain
python3 src/link.py build/out3e build/out4 $ALL   # disc, pin, rod, strap driven by the wheel; steam
python3 src/post.py build/out4 build/out5 $ALL    # lamp light, blackout, relight, grade, maker's plate
python3 src/sound.py A && python3 src/sound.py B  # machine; machine + cello
python3 src/encode.py A && python3 src/encode.py B
cp build/out5/f080.png blackout_cover.png
python3 ../tools/loop_gate.py build/blackout_1080_cello.mp4 || true
