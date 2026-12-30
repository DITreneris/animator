#!/bin/sh
# E04 draft film v1:  sh build_v1.sh <work dir> <out.mp4>   (frames must be drawn: e04_film_v1.py <work>/f)
set -e
cd "$(dirname "$0")"; W=$1; O=$2
python3 e04_film_v1.py $W/f list
python3 e04_sound_v1.py $W/mix.wav
I=$(ffmpeg -hide_banner -i $W/mix.wav -af loudnorm=I=-15:TP=-1.7:print_format=json -f null - 2>&1 | grep input_i | tr -dc '0-9.-')
G=$(python3 -c "print(round(-11.2 - ($I), 2))")
# the limiter hears the film three times, the middle one is kept: its gain runs through the seam
ffmpeg -v error -y -stream_loop 2 -i $W/mix.wav -af "volume=${G}dB,alimiter=limit=0.55:level=disabled:attack=3:release=60" -c:a pcm_f32le $W/x3.wav
ffmpeg -v error -y -i $W/x3.wav -af "atrim=start_sample=1344000:end_sample=2688000,asetpts=PTS-STARTPTS" -c:a pcm_f32le $W/lim.wav
if [ ! -f $W/pic.mp4 ] || [ -n "$PIC" ]; then
nice ffmpeg -v error -y -r 30 -f concat -safe 0 -i $W/f/list.txt -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -r 30 -frames:v 840 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 16 -preset medium -threads 2 $W/pic.mp4
fi
ffmpeg -v error -y -i $W/pic.mp4 -i $W/lim.wav -c:v copy -c:a aac -b:a 224k -t 28 -movflags +faststart $O
