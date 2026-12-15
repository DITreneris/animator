"""Approved. (episode 16): the talking board v3 (15 Dec): script v9's cut (rv_timing_v5.json, 55.8 s), Sofía's line,
no tag (review 3), Pam whole (GLASS_SPARES_PAM), the climax's calculating face, 4.2b Father's eyes on the hand.
Method and checks: rv_talkboard2 (speech_gate on every bubble; nothing written on a fault).

  python3 rv_talkboard3.py   ->  ../the-review/rv_talkboard_v3.mp4 (540, not committed)
"""
import os
import sys

import rv_talkboard2 as T2

T2.TIMING[0] = os.path.join(T2.EP, "rv_timing_v5.json")
T2.OUT_[0] = os.path.join(T2.EP, "rv_talkboard_v3.mp4")
T2.TAG[0] = None
T2.WORK = "/tmp/rv_talkboard3"
T2.KEYS["2.6"] = ["2.6a"]                               # NOTED. cut (v9)

if __name__ == "__main__":
    sys.exit(0 if T2.main() else 1)
