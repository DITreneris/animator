#!/bin/bash
# Gathers what the film loads: pictures from the repo, the club kit, and Tomas's five clips (not in git: TAKES=<folder with them>).
set -e; cd "$(dirname "$0")"; U=$(cd ../../../../.. && pwd); K=/dev/shm/k; C=$U/season-2/location-pack/club; mkdir -p $K/c dekoracijos/gemini props/gemini dad klipai
X(){ cp -n "$U/$1" "$K/$2"; }
X season-2/location-kit/concepts/01_club_door.png r2.png; X series/building-gemini-entrance-v1.png r5.png; X series/building-gemini-bigshot-low-v1.png r7.png; X daddys-home/mom_hands/mom_hands_up_L_cut.png r9.png
X season-2/location-pack/tests/Booth_empty.png r12.png; X pick-a-side/gemini/3_Pen_051_gemini.jpg h7.jpg; X season-2/props/bag_sheet_v3.py bag.py; X series/building-gemini-lobby-v1.png lob.png; cp -n dad_stills/*.png $K/c/
cp $C/sets/front.jpg dekoracijos/gemini/1_durys.jpg; cp $C/sets/window.jpg dekoracijos/gemini/2_langas.jpg; cp $C/sets/above.jpg dekoracijos/gemini/3_virve.jpg; cp $C/sets/side.jpg dekoracijos/gemini/4_suvis.jpg; cp $C/sets/sign_wall.jpg dekoracijos/gemini/5_zenklas.jpg
cp $C/props/cigar.png props/gemini/11_Cigar.png; for c in back diamond spade; do cp $C/props/card_$c.png props/gemini/Card_$c.png; done
cp $C/dad/dad_front.jpg dad/dad_A.jpg; cp $C/dad/dad_below.jpg dad/dad_B.jpg; cp $C/dad/dad_above.jpg dad/dad_C.jpg
T=${TAKES:?TAKES=the folder with the five clips, see README}; G(){ cp "$T/$1" "$2"; echo "$3  $2" | md5sum -c --quiet; }
G v3.mp4 klipai/v3.mp4 3d3e50cac7769909351e3f0f62c04efc; G v6_ieina.mp4 klipai/v6_ieina.mp4 118803aeeb8f1dcd49b25ca2d466cc81; G v8_house_b.mp4 klipai/v8_house_b.mp4 e953adc3f899b336ea0dd913e7d8b0d5
G v9_zenklas.mp4 klipai/v9_zenklas.mp4 c146d826e3b34d4c56fa7bae1caa9b74; G v11_dad_casino.mp4 klipai/v11_dad_casino.mp4 ce7c5a51ab37f8384b0e14f24842738e; G dad_shot.mp4 dad/dad_shot.mp4 17c141bfc9af2dad08aa6240cd93d0d8; echo ready
