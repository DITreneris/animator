#!/usr/bin/env bash
# Thank You v3, New Year 2027: sound (audio.py: v2's mix, the insult pushed, a room tone) -> picture -> gates. Needs pycairo, numpy, ffmpeg, the font Lilita One.
# The picture is converted with the BT.709 matrix it is tagged with (v2's file was converted with BT.601 and tagged BT.709).
set -euo pipefail
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
python3 audio.py
python3 - <<'PY'
import subprocess, sys, film2 as N
p = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','30','-i','-',
    '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','video.mp4'], stdin=subprocess.PIPE)
for f in range(N.NF): p.stdin.write(bytes(N.draw(f).get_data()))
p.stdin.close(); sys.exit(p.wait())
PY
ffmpeg -y -v error -i video.mp4 -i fin.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart thank_you_2027.mp4
python3 -c "import film2 as N; N.draw(N.START['I'] + 46).write_to_png('cover.png')"
rm -f video.mp4 fin.wav
python3 check.py
python3 ../../qa.py thank_you_2027.mp4 475 lines.json
