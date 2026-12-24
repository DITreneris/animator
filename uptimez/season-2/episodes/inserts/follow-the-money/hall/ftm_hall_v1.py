"""Follow the Money, beats 0 and 0b in the hall (24 Dec): the canon hall D with the TV showing Suzan Cain on Ruby's
morning show (her armchair still), Mom at mark 1 and the robot at its mark (s2_closeups_v1's own rigs and marks);
0b is s2_closeups_v1's H-RCU with RECORDING ●. Nothing shared is edited: the TV picture is swapped through SP.STILL.
  python3 ftm_hall_v1.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "..", "..", "..", "..")
sys.argv = [sys.argv[0], "/tmp/ftm_hall"]
sys.path.insert(0, os.path.join(S2, "split"))
import cv2, numpy as np
import s2_closeups_v1 as CU
SP = CU.SP

# the TV picture: Ruby's studio (split/studio_downtime_C_v3.png, rows 900-1508) with Suzan's front cell from
# suzan_armchair.jpg cut out and seated between the two armchairs; built once, kept as tv_still_suzan.png
SP.STILL = os.path.join(HERE, "tv_still_suzan.png")

tv = SP.LAYOUTS["D"]["tv"]
cv2.imwrite(os.path.join(HERE, "hall_0_work.png"), SP.render(SP.LAYOUTS["D"]["cam"], tv, [CU.robot(None), CU.mom]))
cv2.imwrite(os.path.join(HERE, "hall_0b_recording.png"), SP.render(CU.CAMS["H-RCU"], tv, [CU.robot("RECORDING")]))
print("ok")
