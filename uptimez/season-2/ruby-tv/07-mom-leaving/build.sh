#!/bin/bash
# UPTIMEZ_CANON=<uptimez repo> bash build.sh <absolute folder with Tomas's clips> <absolute out.mp4>
# The clips and the picture are not in git. In the folder: mom.mp4 (guards carry Mom), ruby.mp4 (guards carry Ruby), guards.png, shake.mp4 (Fotelis), mic.mp4 (microphone and hand).
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; C="$1"
python3 film.py "$C/mom.mp4" "$C/ruby.mp4" "$C/guards.png" "$C/shake.mp4" "$C/mic.mp4" "$2"
