#!/usr/bin/env bash
# Masters a mono mix to stereo at -15 LUFS without touching its dynamics: one linear gain, then a peak limiter.
# (The series loudnorm master switches to dynamic mode when loudness range > 11 LU and flattens the punchline.)
# Usage: master.sh mix.wav fin.wav
set -euo pipefail
meas(){ ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | awk '/Summary/{s=1} s&&/ I:/{print $2; exit}'; }
ffmpeg -v error -y -i "$1" -af 'pan=stereo|c0=c0|c1=c0' -ar 48000 _st.wav
PY="${AUDIO_PY:-$HOME/bpvenv/bin/python}"
G=$($PY -c "print(-15-($(meas _st.wav)))")
for pass in 1 2; do
  ffmpeg -v error -y -i _st.wav -af "volume=${G}dB,alimiter=limit=0.70:attack=4:release=60:level=false" -ar 48000 "$2"
  G=$($PY -c "print($G+(-15-($(meas "$2"))))")
done
rm -f _st.wav
