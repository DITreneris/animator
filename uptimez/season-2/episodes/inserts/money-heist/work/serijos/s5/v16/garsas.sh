#!/bin/bash
# the sound of v16 from nothing -> nm16.wav (the times are v15's own, the bubbles' first frames are written here)
set -e; . /home/claude/ag/heist/serijos/vartai/env.sh; D=/home/claude/ag/heist/serijos/s5/v16; mkdir -p /tmp/nm16/t /tmp/nm16/j /tmp/a2/w; python3 $D/../v15/nm15_film.py laikai /tmp/nm16/t/laikai_A.json > /dev/null
echo '{"4":"Who stole the bag?","51":"Me.","89":"No comment.","110":"I am asleep.","262":"Whose is this?","310":"Ask him.","341":"Not mine!","604":"We are open."}' > /tmp/nm16/j/a.json
python3 $D/nm16_garsas.py $D/nm16.wav "/tmp/nm16/j/*.json"; rm -rf /tmp/nm16 /tmp/nm16_raw.wav
