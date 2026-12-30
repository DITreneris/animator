"""E04 2.1b rethought (Tomas 23 Dec: "cut the girl out, make her front a first-person view; four frames with the
same phone is not good"): Zoe's POV. The bagel kiosk fills the view, Benny waves straight at us (at her), and her own
hand holds the phone low in the frame: the bagel icon, 0 RESULTS. The screen is smaller than in 1.1/2.1 and the
picture is about Benny waving at the viewer. Work frame for Gemini (order 37): Benny's wave and her hand are repainted.
    python3 e04_pov_zoe_v1.py <out dir>"""
import os, sys, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, sign, find_screen, U, local, path

W, H = 1080, 1920
SKIN = "f0c4a0"


def frame():
    base = cv2.resize(cv2.imread(F.PLATE), (W, H))
    s, c = surf(); sign(c); base = over(base, s)
    img, al = F.cell(F.BODIES, 1)                        # cell 2 (pointing): Gemini turns it into a wave at us
    F.paste(base, img, al, 690, 735, 0.92, clip_below=1132)
    base = cv2.resize(base, None, fx=1.25, fy=1.25)[120:120 + H, 60:60 + W]   # a step closer: her eyes, not Don's
    s, c = surf()
    # her right forearm up from the bottom edge, the hand round the phone, the phone low-left and tilted to her
    path(c, [(330, 1920), (300, 1580), (330, 1440), (470, 1440), (520, 1580), (560, 1920)], SKIN, F.INK, 5)
    with local(c, 330, 1170, angle=-0.22):
        path(c, [(-80, 230), (-90, 190), (100, 180), (110, 240), (60, 280), (-40, 280)], SKIN, F.INK, 4)
        U.rr(c, -115, -230, 230, 460, 34); c.set_source_rgb(.10, .11, .14); c.fill_preserve()
        c.set_source_rgb(41 / 255, 28 / 255, 23 / 255); c.set_line_width(5); c.stroke()
        U.full(c, -102, -217, 204, 434, find_screen)
        path(c, [(-128, 200), (-150, 150), (-142, 80), (-122, 66), (-104, 86), (-104, 160)], SKIN, F.INK, 4)
        for k in range(4):
            path(c, [(112, 20 + k * 48), (140, 24 + k * 48), (146, 50 + k * 48), (122, 60 + k * 48), (110, 48 + k * 48)], SKIN, F.INK, 3.5)
    return over(base, s)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    im = frame()
    cv2.imwrite(os.path.join(od, "37_zoe_pov_work.png"), im)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(od, "37_check.jpg"), np.hstack([t5, F.mock(t5.copy())]))
