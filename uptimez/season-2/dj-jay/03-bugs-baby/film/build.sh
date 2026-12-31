#!/bin/sh
# DJ Jay 3 -> out/DJ_Jay_3_filmas_1080.mp4 (29.4 s, not committed) and the covers      sh build.sh [frames|film|cover|check]
# First put the clips named in local/README.md into local/. UPTIMEZ=<a checkout of DITreneris/uptimez>
set -e
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; O="$PWD/out"; : "${UPTIMEZ:=$PWD/../../../../../../uptimez}"; export UPTIMEZ
frames() { for k in "k56 local/gemini_generated_video_8e5fb531.mp4" "k57 local/gemini_generated_video_32e336c8.mp4" "kg $UPTIMEZ/the-blueprint/rough_work/gags/library_v1/dad_revolver/take.mp4"; do
    set -- $k; mkdir -p "$O/$1"; [ -f "$O/$1/0240.png" ] || ffmpeg -v error -y -i "$2" "$O/$1/%04d.png"; done
  [ -f "$O/kt/0240.png" ] || python3 skuduras.py; }
film() { python3 filmas3.py garsas; python3 filmas3.py dalis 0 450 "$O/d1.mp4"; python3 filmas3.py dalis 450 9999 "$O/d2.mp4"   # one half at a time: 8 GB of memory
  printf "file 'd1.mp4'\nfile 'd2.mp4'\n" > "$O/l.txt"
  ffmpeg -v error -y -f concat -i "$O/l.txt" -i "$O/g.wav" -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 256k -movflags +faststart "$O/DJ_Jay_3_filmas_1080.mp4"; }
frames
case "$1" in
  frames) ;;
  check) python3 filmas3.py kadrai;;                        # about 50 frames on one sheet: out/w.png
  film) film;;
  cover) python3 cover3.py;;
  *) film; python3 cover3.py;;
esac
