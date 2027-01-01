#!/bin/sh
# E08, the whole film: sh build.sh <out.mp4>      needs UPTIMEZ_CANON; about 10 minutes in one process (two at once ran out of memory)
set -e; O=$(realpath -m "$1"); cd "$(dirname "$0")"; T=$(mktemp -d)
python3 film.py "$T/pic.mp4"; python3 mix.py "$T/pic.mp4" "$O" 7.6; rm -r "$T"
