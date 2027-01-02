#!/bin/sh
# E10 Pity: the whole film at 1080x1920. Needs local/inst.wav and local/voc.wav (see README.md). About 10 minutes, one render at a time.
#   sh build.sh OUT.mp4
set -e
cd "$(dirname "$0")"; mkdir -p build
python3 render1080.py
python3 mix_song.py
python3 gatedata.py > /dev/null        # build/cuts.json, build/voice.json for tools/motion_gate.py and tools/animation_check.py
ffmpeg -y -v error -i film_1080.mp4 -i film_a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$1"
