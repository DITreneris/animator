set -e; cd "$(dirname "$0")"; . /tmp/cv/env.sh; OUT=$1; export OW=${OW:-540}
python3 film.py juodrastis/a.mkv 0-371 & python3 film.py juodrastis/b.mkv 371-743 & wait
python3 garsas.py juodrastis/g.wav >/dev/null 2>&1
printf "file a.mkv\nfile b.mkv\n" > juodrastis/l.txt
ffmpeg -v error -y -f concat -i juodrastis/l.txt -i juodrastis/g.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:v libx264 -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$OUT"
