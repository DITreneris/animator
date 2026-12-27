#!/bin/sh
# DJ Jay 2 -> out/DJ_Jay_2_filmas_1080.mp4 (40.4 s, not committed) and the cover      sh build.sh [film|cover|check]
# First put the clip named in local/README.md into local/.
set -e
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
case "$1" in
  check) python3 filmas2.py kadrai;;                        # 40 frames on one sheet: out/w.png
  film) python3 filmas2.py;;
  cover) python3 cover3.py;;
  *) python3 filmas2.py; python3 cover3.py;;
esac
