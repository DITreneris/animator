#!/bin/sh
# E09, the whole film: sh build.sh      needs UPTIMEZ_CANON; -> E09_Popular.mp4 in this folder. One process: two at once run out of memory
set -e; cd "$(dirname "$0")"; python3 frames.py; python3 master.py; E09_FULL=1 python3 mix.py
