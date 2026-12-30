#!/bin/bash
# UPTIMEZ_CANON=<uptimez repo> bash build.sh <absolute folder with Tomas's clips> <absolute out.mp4>
# Without a folder (""): the clips and the picture are taken from the uptimez repo. A folder holds mom.mp4 (guards carry Mom), ruby.mp4 (guards carry Ruby), guards.png, shake.mp4, mic.mp4.
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; C="$1"
if [ -z "$C" ]; then C="$(mktemp -d)"; R="$UPTIMEZ_CANON/the-blueprint/rough_work"; G="$R/gags/library_v1"
  ln -s "$G/mom_carried/take.mp4" "$C/mom.mp4"; ln -s "$G/ruby_carried/take.mp4" "$C/ruby.mp4"; ln -s "$G/chair_shake/take.mp4" "$C/shake.mp4"; ln -s "$G/mom_hand/take.mp4" "$C/mic.mp4"; ln -s "$R/pic_hands/big_men_gemini/carry_v1/guards_carry_mom.png" "$C/guards.png"; fi
python3 film.py "$C/mom.mp4" "$C/ruby.mp4" "$C/guards.png" "$C/shake.mp4" "$C/mic.mp4" "$2"
