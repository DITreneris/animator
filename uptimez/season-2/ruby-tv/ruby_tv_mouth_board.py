"""HERO SAVES TWO: Ruby's talking mouths (host_s2.TALK, opt-in) on her R01 face at close: ON AIR and FAKE EMPATHY.
python3 ruby_tv_mouth_board.py OUT.png"""
import sys, cv2, numpy as np
import ruby_tv_hero_lib as L
Hs = L.Hs
sp = [s for s in Hs.R_POSES if s[0] == "R01"][0]
NAMES = {"X": "rest (ON AIR)", "M": "M B P", "A": "A I", "E": "E", "O": "O", "U": "U W OO", "F": "F V", "C": "other cons.", "L": "L"}
rows = []
for face in ("onair", "empathy"):
    row = []
    for v in Hs.VISEMES:
        Hs.TALK[0] = v
        img = L._render(sp, face=face, shot=(232, 472, 2.2)); Hs.TALK[0] = None
        t = cv2.resize(img[640:1080, 300:660], (240, 293))
        t = np.vstack([t, np.full((40, 240, 3), 245, np.uint8)])
        cv2.putText(t, f"{v}  {NAMES[v]}", (6, 318), 0, 0.5, (40, 20, 20), 1, cv2.LINE_AA)
        row.append(t)
    rows.append(np.hstack(row))
hdr = np.full((60, rows[0].shape[1], 3), 245, np.uint8)
cv2.putText(hdr, "Ruby talking mouths (opt-in host_s2.TALK) - row 1: ON AIR, row 2: FAKE EMPATHY", (10, 40), 0, 0.9,
            (40, 20, 20), 2, cv2.LINE_AA)
cv2.imwrite(sys.argv[1], np.vstack([hdr] + rows))
