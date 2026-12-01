#!/usr/bin/env bash
# LULLABY: rebuild the 7.5 s loop. Needs data/ (not in the repo): src.npy (the 16 frames), glass08.npy,
# and the registered edits gem.npz, devils.npz, eyes.npz, hand1.npy, states.npz, palms.npz.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p build; cd data
export PYTHONPATH=../src
START=108                                           # the file starts at the top of the third push: the face is in the window
python3 ../src/prep.py                              # flows.npz, win_aff.npy
python3 ../src/plate.py                             # plate.npz
seq 0 224 | xargs -P "$(nproc)" -n 15 python3 ../src/lullaby.py ../build/frames
python3 ../src/sound.py                             # ../build/lullaby_loop.wav and _x3.wav, turned by the same START
cd ../build; rm -rf rot; mkdir rot
for n in $(seq 0 224); do ln -s ../frames/$(printf f%03d.png $(( (n+START)%225 ))) rot/$(printf f%03d.png $n); done
A="-vf noise=alls=2:allf=t+u -c:v libx264 -preset slow -crf 16 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -v error -y -framerate 30 -i rot/f%03d.png -i lullaby_loop.wav $A -t 7.5 lullaby_1080.mp4
ffmpeg -v error -y -stream_loop 2 -framerate 30 -i rot/f%03d.png -i lullaby_loop_x3.wav $A -t 22.5 lullaby_1080_x3.mp4
cp rot/f000.png ../lullaby_cover.png
python3 ../../tools/loop_gate.py lullaby_1080.mp4 --subject 380,760,710,1410
