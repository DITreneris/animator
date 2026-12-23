#!/usr/bin/env bash
# v7 pass (ending A only): the v6 code with HOODYZ_V7=1 plus Tomas's recordings in vo7/.
# render.sh still rebuilds v6 unchanged.
set -euo pipefail
cd "$(dirname "$0")"
output_dir="${DEST:-./exports}"
mkdir -p "$output_dir" tests
export FONTCONFIG_FILE="$PWD/fonts.conf" HOODYZ_V7=1
width="${WIDTH:-1080}"; height=$((width*16/9))
g++ -std=c++17 -O3 -Wno-narrowing episode.cpp -l:libcairo.so.2 -o anim
# v6's voices are still built: their levels are the reference the v7 takes are matched to.
python3 voice.py
ffmpeg -y -v error -i hushed.wav -af 'highpass=f=102,lowpass=f=7850' -ar 48000 -ac 1 voice_h.wav
ffmpeg -y -v error -i ai_slt.wav -af 'highpass=f=130,lowpass=f=7800' -ar 48000 -ac 1 voice_a.wav
python3 mix.py
# -15 LUFS with true peak under -1 dBTP after AAC: the mix stays at v6 gain (its tanh guard would clip the voices),
# the level is raised here into a 4x oversampled limiter.
ffmpeg -y -v error -i mix_A.wav -af "volume=6.5dB,aresample=192000,alimiter=limit=0.78:attack=1:release=60:level=disabled,aresample=48000" mix_A_v7.wav
python3 - <<'PY'
import numpy as np, soundfile as sf
y,fs=sf.read('mix_A_v7.wav'); a,b=536*1600,546*1600; n=480
w=np.linspace(1,0,n)[:,None] if y.ndim>1 else np.linspace(1,0,n)
y[a-n:a]=y[a-n:a]*w+y[b-n:b]*(1-w)   # 10 ms crossfade over the cut
sf.write('mix_A_v7.wav',np.concatenate([y[:a],y[b:]]),fs,subtype='PCM_24')
PY
./anim "$width" A | ffmpeg -y -nostdin -loglevel error -f rawvideo -video_size "${width}x${height}" \
  -pixel_format bgr0 -framerate 30 -i pipe:0 -i mix_A_v7.wav -map 0:v:0 -map 1:a:0 \
  -vf "tpad=stop_mode=clone:stop_duration=0.7,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -af apad -shortest -c:v libx264 -crf 15 -threads 6 \
  -preset veryfast -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k \
  -ar 48000 -movflags +faststart -metadata title="I Gave My AI My Phone at 2 AM | Hoodyz · v7" -metadata artist="Hoodyz" \
  "$output_dir/Hoodyz_2AM_v7.mp4"
echo "Written $output_dir/Hoodyz_2AM_v7.mp4"
