#!/bin/sh
set -a; : ${E02_CUT:=/home/claude/E02-gagai/E02_juodrastis_v13.mp4}; set +a
# E03 / Ruby TV:  sh build_v1.sh <film.py> <sound.py> <work dir> <seconds> <out.mp4>   (frames drawn first: <film.py> <work>/f)
set -e
cd "$(dirname "$0")"; W=$3; T=$4; O=$5
python3 $1 $W/f list; tail -2 $W/f/list.txt >> $W/f/list.txt; python3 $2 $W/mix.wav
S=$(python3 -c "print(int(48000*$T))"); I=$(ffmpeg -hide_banner -i $W/mix.wav -af loudnorm=I=-15:TP=-1.7:print_format=json -f null - 2>&1 | grep input_i | tr -dc '0-9.-')
G=$(python3 -c "print(round(${LIFT:--13.4} - ($I), 2))")
ffmpeg -v error -y -stream_loop 2 -i $W/mix.wav -af "volume=${G}dB,alimiter=limit=${LIM:-0.60}:level=disabled:attack=3:release=60" -c:a pcm_f32le $W/x3.wav
ffmpeg -v error -y -i $W/x3.wav -af "atrim=start_sample=$S:end_sample=$((2*S)),asetpts=PTS-STARTPTS" -c:a pcm_f32le $W/lim.wav
[ -n "$KEEP" ] || nice ffmpeg -v error -y -f concat -safe 0 -i $W/f/list.txt -vf "fps=30,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -frames:v $(python3 -c "print(round(30*$T))") -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 17 -preset medium -threads 2 $W/pic.mp4
ffmpeg -v error -y -i $W/pic.mp4 -i $W/lim.wav -c:v copy -c:a aac -b:a 224k -t $T -movflags +faststart $O
ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,nb_read_packets,color_space -of csv $O; ffmpeg -hide_banner -i $O -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "  I:|Peak:" 
