#!/bin/sh
# the whole film and its cover; needs the files named in local/README.md
set -e
cd "$(dirname "$0")"
mkdir -p mz grp rep pov/cut view
[ -f mz/0108.png ] || ffmpeg -v error -y -i local/Don_Mirror_Zoom_Bugs_Bugs_Baybe.mp4 -vsync 0 mz/%04d.png
[ -f grp/097.png ] || ffmpeg -v error -y -i local/runway_group.mp4 -vsync 0 grp/%03d.png
[ -f rep/032.png ] || ffmpeg -v error -y -i local/Don_auto_repas.mp4 -vsync 0 rep/%03d.png
python3 city.py film 0 256
python3 slot.py film
python3 prelip.py
python3 vdrive.py film 64 256
python3 gags.py film
python3 stage.py film
python3 kaz.py film 320 420
python3 kaz.py film 512 576
python3 finale.py film
python3 ed_mirror.py film
python3 ed_party.py film
python3 ed_slot.py film
python3 ed_fin.py film
python3 sfx.py
python3 final.py Bugs_Baby_FINAL.mp4 16
python3 cover.py
