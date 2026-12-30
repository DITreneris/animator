#!/bin/bash
# Good Investment (Dad's marionettes): the whole film from its sources. Everything it makes on the way goes to /tmp/m.
#   ./build_puppets.sh <clips folder> <checkout of DITreneris/uptimez> <out.mp4> [film arguments, e.g. --only 1,320]
# The clips folder (not in git) holds: 55b.mp4 (Gemini "3ddca209"), 56b.mp4 ("8e5fb531"), 57.mp4 ("32e336c8"), sofia.mp4 (Bug_in_My_Sobriety_FINAL_1080), jay2.mp4 (DJ_Jay_2_final_1080).
set -e
cd "$(dirname "$0")"; C=$(realpath "$1"); U=$(realpath "$2"); O=$(realpath -m "$3"); shift 3
mkdir -p /tmp/m/{a,k,o,shout,orders,studio,studio_hi} /tmp/c
ffmpeg -v error -y -i "$C/55b.mp4" /tmp/m/a/%04d.png; ffmpeg -v error -y -i "$C/56b.mp4" /tmp/m/k/%04d.png; ffmpeg -v error -y -i "$C/57.mp4" /tmp/m/o/%04d.png
cp voices_puppets/{two,three,four,five}.wav /tmp/m/shout/; cp voices_puppets/{visit,polite}_*.wav /tmp/m/orders/; cp voices_puppets/good_investment.wav /tmp/m/
cp "$U/the-blueprint/rough_work/gags/library_v1/dad_spill/take.mp4" /tmp/c/take.mp4                       # the coffee: canon gags/library_v1/dad_spill
python3 wom_jay_studio_wide.py "$C/sofia.mp4" 1.5,1.67,1.83,2.0,2.17,2.33,2.5,2.67,2.83,3.0 /tmp/m/studio_hi 3.2
python3 wom_puppets_film_v5.py /tmp/m/a "$C/sofia.mp4" "$C/jay2.mp4" "$U" "$O" "$@"
