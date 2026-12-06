#!/usr/bin/env bash
# Every Failure p12: render animatic_p12 frames, mix p11, master, mux; cover. Writes every_failure_p12.mp4 + cover_p12.png.
set -euo pipefail
cd "$(dirname "$0")"
python3 - <<'P'
import sys, subprocess; sys.path.insert(0, '.'); sys.argv = ['x']
import animatic_p12 as P
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1080x1920', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-colorspace', 'bt709', 'tmp_p12.mp4'], stdin=subprocess.PIPE)
for n in range(P.NF): ff.stdin.write(bytes(P.draw(n).get_data()))
ff.stdin.close(); ff.wait(); print('video ok', P.NF)
P
python3 mix_p11.py
bash master.sh mix_p11.wav fin.wav
ffmpeg -v error -y -i tmp_p12.mp4 -i fin.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart every_failure_p12.mp4
rm -f tmp_p12.mp4 fin.wav _st.wav mix_p11.wav
python3 cover_p12.py
echo "every_failure_p12.mp4 + cover_p12.png"
