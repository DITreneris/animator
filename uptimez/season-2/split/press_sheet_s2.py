"""Season 2 set sheet for the lock: Don's press conference in the club, variant A (Tomas 20 Dec: "A"; Ruby as host later).
The set_sheets_s2 layout (clean set, marks, cast, dead zones, feed); there is no TV in this shot, so the sheet's "TV frame"
line measures the backdrop (the FIGHT NIGHT wall). A second strip shows the broadcast: the shot's own 16:9 camera and the
hall TV (split D) showing it. Gemini hands on (s2_hands: the Client K1).
  python3 press_sheet_s2.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, HERE)
import press_s2_v1 as PR                                    # rv_poses first, then split_s2_v1 (CE.setup)
import set_sheets_s2 as SS
import s2_hands as SH
import cv2
import numpy as np

SS.bezel = lambda img: (30 * 2, 170 * 2, 510 * 2, 760 * 2)  # the backdrop wall, frame units x2

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    SH.install()
    sh = PR.SHOTS["A"]
    marks = {w.capitalize() if w != "don" else "Don": (x * 2, 760 * 2 - 24) for w, x, f, s in sh["cast"]}
    rows = ["The 'TV frame' line above measures the backdrop (no TV in this shot). Frame units 540x960 at 2x.",
            "The club, noir (from E12; D24, D26), the stage end: velvet curtains, the paired neon, PAM-CAT, the stage floor "
            "at 760; Ruby's brand on the backdrop (D25, D28).",
            "Marks (x, feet, scale): 1 the Client (104, 862, 0.78; client_ob pre-E16 look, 'stand', Gemini K1 hands) "
            "· 2 Don (272, 866, 0.95; behind the lectern, his hands hidden) · 3 the robot (424, 862, 1.0, arms down).",
            "The wall: navy with a spotlight's warm pool behind the three (L 133 behind the heads, was 38); two Office Noir 3 "
            "fight bills (poster_on3.bill, real colours, 0.70) over the Client and the robot; the HUMAN vs ROBOT strip is off.",
            "Lectern (x 272, top 716, w 160): Ruby's sun on red, four mics with plain flags. The press in silhouette and "
            "flashes in the caption zone (nothing to read there). Faces in y 1040-1300 at 1080, clear of the rail.",
            "Broadcast: its own 16:9 camera (x -216, y 190, w 972 in frame units), the same graphics on every screen."]
    tv = SS.sheet("SEASON 2 · CLUB PRESS CONFERENCE, A (the Client, Don, the robot) · sheet v1 for the lock",
                  PR.render("A", cast=False), PR.render("A"), marks, rows,
                  os.path.join(OUT, "set_s2_press_A_sheet_v1.png"))
    b16 = PR.render16("A")
    hall = PR.broadcast(None, "A")
    strip = np.full((1060, 1080 + 40 + 540 + 60, 3), 245, np.uint8)
    strip[20:20 + 608, 20:1100] = b16
    strip[20:980, 1140:1680] = cv2.resize(hall, (540, 960))
    cv2.putText(strip, "broadcast camera 16:9 (1080x608)", (20, 660), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
    cv2.putText(strip, "on the hall TV (split D)", (1140, 1020), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, "set_s2_press_A_broadcast_v1.png"), strip)
    print("wrote", OUT)
