#!/bin/sh
# E06 Same Again: rebuild the 540 review film and the 1080 master (2 Jan 2027).
# The code reads its inputs by absolute path from /home/claude/e06g, so point that path at this folder:
#   ln -s "$(pwd)" /home/claude/e06g        (run inside film/)
# Also needed, not in this folder:
#   - the frame sequences listed in SEQUENCES-NOT-IN-GIT.sha1 (620 MB, cut from Tomas's and Runway's clips; kept outside git)
#   - /home/claude/repo/uptimez/src on commit 879df600 (kit.py differs from main; speech, speech_gate, sound_on are as on main)
#   - the Kokoro voice model in $KOKORO_DIR (default /home/claude/kokoro)
set -e
cd /home/claude/e06g
timeout 595 python3 animatic_v16.py > /tmp/render.log 2>&1          # 540 film + raw sound; prints GATE B0
ffmpeg -v error -y -i e06_animatic_v16.mp4 -i e06_animatic_v16_raw.wav -map 0:v -map 1:a \
  -af "alimiter=limit=0.35:attack=2:release=60:level=disabled,loudnorm=I=-15:TP=-1.5:LRA=11,volume=1.6dB,alimiter=limit=0.82:attack=1:release=50:level=disabled" \
  -ar 48000 -c:v copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -shortest /tmp/e06_snd.mp4 && mv /tmp/e06_snd.mp4 e06_animatic_v16.mp4
mkdir -p m1080
python3 render1080.py 0 300 & python3 render1080.py 300 570; wait; python3 render1080.py 570 879   # at most two at a time (memory)
printf "file 'part_0000.mp4'\nfile 'part_0300.mp4'\nfile 'part_0570.mp4'\n" > m1080/list.txt
ffmpeg -v error -y -f concat -safe 0 -i m1080/list.txt -c copy /tmp/v1080.mp4
ffmpeg -v error -y -i /tmp/v1080.mp4 -i e06_animatic_v16_raw.wav -map 0:v -map 1:a \
  -af "alimiter=limit=0.35:attack=2:release=60:level=disabled,loudnorm=I=-15:TP=-1.5:LRA=11,volume=1.6dB,alimiter=limit=0.82:attack=1:release=50:level=disabled" \
  -ar 48000 -c:v copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -shortest E06_Same_Again_1080.mp4
python3 cover_e06_v1.py                                               # covers/cover_e06_{A,B,C}_v1.png
