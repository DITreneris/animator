"""E04 10.2, the film's last image (Tomas 23 Dec: "Benny searches for himself"): Benny behind the counter holds his own
phone up, the bagel icon and 0 RESULTS, under his own BAGELS sign. Work frame for Gemini (order 35): Benny's pose
from body cell 6 (the bagel held up) with a code phone where the bagel was; Gemini repaints the hand round the phone
and his face. The screen is code (find_screen) and stays. The FIND sticker is added later in code (s2_sales.py).
    python3 e04_benny_self_search_v1.py <out dir> [phone x] [phone y]"""
import os, sys, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, sign, find_screen, U, local, path

W, H = F.W, F.H


def frame(px=520, py=810, ang=-0.10):
    base = cv2.resize(cv2.imread(F.PLATE), (W, H))
    s, c = surf(); sign(c); base = over(base, s)
    img, al = F.cell(F.BODIES, 5)                       # cell 6: the bagel held up, the other hand on his chest
    F.paste(base, img, al, 690, 735, 0.92, clip_below=1132)
    s, c = surf()
    with local(c, px, py, angle=ang):                    # the phone over where the bagel was, screen to us
        U.rr(c, -95, -190, 190, 380, 30); c.set_source_rgb(.10, .11, .14); c.fill_preserve()
        c.set_source_rgb(41 / 255, 28 / 255, 23 / 255); c.set_line_width(5); c.stroke()
        U.full(c, -84, -179, 168, 358, find_screen)
    return over(base, s)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    a = [int(v) for v in sys.argv[2:4]]
    im = frame(*a)
    cv2.imwrite(os.path.join(od, "35_benny_self_search_work.png"), im)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); m = F.mock(t5.copy())
    t2 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2
    cv2.imwrite(os.path.join(od, "35_check.jpg"), np.hstack([t5, m, col]))
