#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
output_dir="${DEST:-./exports}"
mkdir -p "$output_dir" tests
export FONTCONFIG_FILE="$PWD/fonts.conf"
width="${WIDTH:-1080}"
height=$((width*16/9))
g++ -std=c++17 -O3 -Wno-narrowing episode.cpp -l:libcairo.so.2 -o anim
python3 voice.py
ffmpeg -y -v error -i hushed.wav -af 'highpass=f=102,lowpass=f=7850' -ar 48000 -ac 1 voice_h.wav
ffmpeg -y -v error -i ai_slt.wav -af 'highpass=f=130,lowpass=f=7800' -ar 48000 -ac 1 voice_a.wav
python3 mix.py

encode_shot () {
  local name="$1" soundtrack="$2" title="$3"
  echo "Rendering $name at ${width}x${height}" >&2
  ffmpeg -y -nostdin -loglevel error -f rawvideo -video_size "${width}x${height}" \
    -pixel_format bgr0 -framerate 30 -i pipe:0 -i "$soundtrack" -map 0:v:0 -map 1:a:0 \
    -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 15 -threads 6 \
    -preset fast -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k \
    -ar 48000 -movflags +faststart -metadata title="$title" -metadata artist="Hoodyz" "$output_dir/$name.mp4"
}
if [ "${ONLY_TAGS:-0}" != "1" ]; then
  ./anim "$width" A | encode_shot Hoodyz_2AM_v6A mix_A.wav 'I Gave My AI My Phone at 2 AM | Hoodyz · v6A'
  ./anim "$width" B | encode_shot Hoodyz_2AM_v6B mix_B.wav 'I Gave My AI My Phone at 2 AM | Hoodyz · v6B'
fi
{ ./anim "$width" A ending; ./anim "$width" B ending; } | encode_shot Hoodyz_2AM_v6_AB AB.wav 'Hoodyz | Two endings · A then B · v6'
echo "Files written to $output_dir"
