#!/bin/bash
# TAKES=<folder with the clips> bash build.sh [out.mp4]      540 wide: OW=540 CRF=17
set -e; cd "$(dirname "$0")"; bash setup.sh; OW=${OW:-1080} CRF=${CRF:-16} python3 film_v13.py "${1:-We_Closed_1080.mp4}"
