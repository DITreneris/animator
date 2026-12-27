#!/bin/sh
# Sofía, Bug in My Sobriety -> Bug_in_My_Sobriety_FINAL_1080.mp4 (25.25 s, not committed) and the cover    sh build.sh [film|cover]
# First put the four files named in local/README.md into local/. Needs a checkout of DITreneris/uptimez beside animator (or UPTIMEZ=...).
set -e
cd "$(dirname "$0")"; export BUG_WORK="${BUG_WORK:-$PWD/rw}" OPENBLAS_NUM_THREADS=2; mkdir -p "$BUG_WORK"
fc-list | grep -q "Lilita One" || { mkdir -p ~/.fonts; cp ../../../../../fonts/LilitaOne-Regular.ttf ~/.fonts/; fc-cache -f; }
if [ "$1" != cover ]; then
  i=1; for t in ponytail dress client; do mkdir -p "$BUG_WORK/vid/g$i"; ffmpeg -v error -y -i local/take_${i}_$t.mp4 "$BUG_WORK/vid/g$i/%03d.png"; i=$((i+1)); done
  python3 hd_a.py 1; python3 hd_a.py 2; python3 hd_a.py 3   # people and props, drawn once
  python3 hd_b.py 1; python3 hd_b.py 3                  # the stage, the eyes, the dress takes
  python3 hd_e.py                                       # the set (hd_c), the ponytail take, the Client's shots
  python3 hd_d.py; python3 hd_f.py                      # the Client close; layers raised clear of the apps' caption
  python3 sfx3.py; python3 aud.py .05                   # effects; the mix, its end faded into its start
  python3 filmhd4.py 0 303 & p=$!; python3 filmhd4.py 303 606; wait $p
  printf "file '%s/hd/p_0.mp4'\nfile '%s/hd/p_303.mp4'\n" "$BUG_WORK" "$BUG_WORK" > "$BUG_WORK/l.txt"
  ffmpeg -v error -y -f concat -safe 0 -i "$BUG_WORK/l.txt" -i "$BUG_WORK/mix.wav" -map 0:v -map 1:a \
    -vf "scale=in_color_matrix=bt601:out_color_matrix=bt709:in_range=tv:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
    -c:v libx264 -profile:v high -b:v 14M -maxrate 18M -bufsize 28M -preset medium -c:a aac -b:a 256k -movflags +faststart Bug_in_My_Sobriety_FINAL_1080.mp4
fi
if [ "$1" != film ]; then python3 cover_bug_v2.py; cp "$BUG_WORK/Bug_virselis_A_v2.png" ../covers/cover_bug_A_v2.png; fi
