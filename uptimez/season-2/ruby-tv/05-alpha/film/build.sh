#!/bin/bash
# bash build.sh <uptimez repo> <out.mp4>        about 2 minutes on two cores; stills: python3 film.py A stills 4.7 17.3
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 UPTIMEZ_CANON="$1" ALPHA_OUT="${ALPHA_OUT:-/tmp/alpha}"
python3 gate.py && python3 film.py A && cp "$ALPHA_OUT/ruby_tv_alpha.mp4" "$2"
