#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ "${1:-}" != audio ]; then
 ffmpeg -y -loglevel error -framerate 30 -start_number 0 -i 'out/%d.png' -frames:v 600 -vf 'scale=out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_trc bt709 -color_primaries bt709 -an -c:v libx264 -preset fast -crf 15 -threads 6 -movflags +faststart RICH_v4_Silent.mp4
fi
if [ "${1:-}" != silent ]; then
 python3 sounds.py
 python3 mix.py
 for name in speech effects;do
   if [ "$name" = speech ];then target=My_AI_Made_Me_Rich_v4.mp4;else target=RICH_v4_No_Voice.mp4;fi
   ffmpeg -y -loglevel error -i RICH_v4_Silent.mp4 -i "$name.wav" -c:v copy -af 'loudnorm=I=-16:TP=-2.6:LRA=9' -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$target"
 done
fi
