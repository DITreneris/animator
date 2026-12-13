#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [ ! -f levels.json ]; then python3 dialogue.py; fi
cat src/*.js > film.cjs
if [ "$#" -gt 0 ]; then
 node film.cjs "$@"
else
 node film.cjs sheets
 seq 0 599 | xargs -P 4 -n 50 node film.cjs
fi
