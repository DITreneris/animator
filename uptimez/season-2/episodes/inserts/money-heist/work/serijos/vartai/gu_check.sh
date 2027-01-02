#!/bin/bash
# pilnas vartų patikrinimas: bash vartai/gu_check.sh
cd /home/claude/ag/heist/serijos; python3 -B ${REPO:-/home/claude/animator}/tools/animation_check.py vartai/gu.mp4 --repo ${REPO:-/home/claude/animator} --cuts patikra_2/v17/cuts.json --loop --voice 0.52,1.20,797,790,44,32 --voice 6.10,6.70,204,826,28,22 --voice 9.43,10.53,222,746,54,44 --voice 12.36,13.33,146,815,68,32 --voice 17.02,17.64,418,650,92,50 --voice 19.12,19.92,800,1440,96,72 --set-text YES --set-text UPTIMEZ --set-text LIVE --out vartai/ac_gu
