#!/bin/sh
# DJ Jay 1 -> DJ_Jay_1_filmas_1080.mp4 (41.2 s, not committed) and the cover      sh build.sh [film|cover]
# First put the seven clips named in local/README.md into local/.
set -e
cd "$(dirname "$0")"; mkdir -p rw an virselis; export PYTHONPATH="$PWD" OPENBLAS_NUM_THREADS=1
ffmpeg -y -v error -i local/corporate_paradise_720.mp4 -vn -ar 48000 -ac 1 -af loudnorm=I=-16 -ar 48000 an/m.wav
ffmpeg -y -v error -i jingle/2_water_your_plants.mp3 -ar 48000 -ac 1 an/c48.wav
if [ "$1" != cover ]; then
  python3 mygtukas.py                                   # the button's frames
  python3 gagai.py; python3 gagas_f1.py; python3 laisto.py   # the pop, the slam, then the hand and the water
  python3 filmas1.py
fi
if [ "$1" != film ]; then
  python3 cover_jay_v3.py; python3 cover_jay_v4.py; python3 cover_jay_v5.py; cp virselis/DJ_Jay_virselis_B_v5.png ../covers/cover_dj_jay_B_v5.png
fi
