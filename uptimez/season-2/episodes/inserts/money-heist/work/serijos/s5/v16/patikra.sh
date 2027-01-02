#!/bin/bash
# the whole gate on vartai/nm.mp4 -> vartai/nm.txt
cd /home/claude/ag/heist/serijos; . /home/claude/ag/heist/serijos/vartai/env.sh; V=$(grep -v '^#' s5/v16/burnos.txt | sed 's/^/--voice /' | tr '\n' ' ')
python3 ${REPO:-/home/claude/animator}/tools/animation_check.py vartai/nm.mp4 --repo ${REPO:-/home/claude/animator} --cuts s5/v16/kirpimai.json --loop --hold lion $V --set-text YES --set-text OPEN --out vartai/ac_nm > vartai/nm.txt 2>&1
python3 vartai/suoliai.py vartai/nm.mp4 s5/v16/kirpimai.json vartai/ac_nm/suoliai.jpg
