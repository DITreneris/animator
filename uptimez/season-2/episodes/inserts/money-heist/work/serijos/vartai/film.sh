#!/bin/bash
# One finished 1080 film from nothing:  bash film.sh gu|os|gd|nm OUT.mp4     (sound, picture in two halves, mux)
set -e; F=$1; O=$2; V=/home/claude/ag/heist/serijos; W=${W:-/tmp/film_$F}; rm -rf $W /tmp/a2/w; mkdir -p $W /tmp/a2/w; . $V/vartai/env.sh
case $F in
gu) N=609; H=305; python3 $V/patikra_2/v17/garsas17.py $W/g.wav;;
os) N=515; H=258; python3 $V/s3/v15/os15_garsas.py $W/g.wav;;
gd) N=588; H=294; python3 $V/patikra_4/v14/gd14_garsas.py $W/g.wav;;
nm) N=658; H=333; cp $V/s5/v16/nm16.wav $W/g.wav;;      # rebuilt by s5/v16/garsas.sh
esac
python3 $V/vartai/render.py $F $W/a.mkv 0-$H; python3 $V/vartai/render.py $F $W/b.mkv $H-$N
if [ $F = os ]; then python3 $V/vartai/po.py $V/s3/v15/po.json $W/c.mkv $W/a.mkv $W/b.mkv; echo "file $W/c.mkv" > $W/l.txt; else printf "file $W/a.mkv\nfile $W/b.mkv\n" > $W/l.txt; fi
ffmpeg -v error -y -f concat -safe 0 -i $W/l.txt -i $W/g.wav -map 0:v -map 1:a -vf format=yuv420p -r 30 -c:v libx264 -crf 16 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart $O
ffprobe -v error -count_frames -select_streams v -show_entries stream=width,height,nb_read_frames,duration -of csv=p=0 $O
