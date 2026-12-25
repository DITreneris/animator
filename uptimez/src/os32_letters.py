"""One Star V33 (Tomas 23 Dec, "A2" / "padarom raides"): UPTIMEZ in the middle of the film, the bloopers' way
(blp_letters_in.py, origin/main): Tomas's own letters (customer-success/letters/word_h.png, a copy of
bloopers/letters/word_h.png) pop onto the wall left of the portrait one by one as the Client walks in (3.2w) and
stay. The sound: one note a letter (os32_mix, fx.pop). Opt-in: os32_anim.s3 calls wall()."""
import os
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W = cv2.imread(os.path.join(HERE, "..", "customer-success", "letters", "word_h.png"), -1)
_, L, S, _ = cv2.connectedComponentsWithStats((W[..., 3] > 60).astype(np.uint8))
IDS = sorted([i for i in range(1, len(S)) if S[i][4] > 400], key=lambda i: S[i][0])
assert len(IDS) == 7
SPR = []
for i in IDS:
    x, y, w, h, _ = S[i]
    m = cv2.dilate((L == i).astype(np.uint8), np.ones((5, 5), np.uint8))
    SPR.append((Image.fromarray(cv2.cvtColor((W * m[..., None])[max(0, y - 3):y + h + 3, max(0, x - 3):x + w + 3],
                                             cv2.COLOR_BGRA2RGBA)), x + w / 2, y + h / 2, h))
X0, Y0, WIDTH = 80, 340, 470          # on the wall left of OUR FIRST CLIENT, inside the 900 x 1400 box (x >= 90 - 10)
T0, DT, UP = 0.05, 0.06, 0.20         # the first pop, the gap between letters, each pop's length
NOTES = (523, 587, 659, 698, 784, 880, 1047)


def _back(u):
    return 0.0 if u <= 0 else 1.0 if u >= 1 else 1 + 2.9 * (u - 1) ** 3 + 1.9 * (u - 1) ** 2


def pops():
    """(seconds into 3.2w, note) of each letter's pop"""
    return [(T0 + i * DT, NOTES[i]) for i in range(7)]


def wall(im, t):
    im = im.convert("RGBA")
    sc = WIDTH / W.shape[1]
    for i, (sp, cx, cy, h) in enumerate(SPR):
        k = _back((t - T0 - i * DT) / UP)
        if k < 0.02:
            continue
        s = (h + 6) * sc / sp.height * k
        q = sp.resize((max(1, round(sp.width * s)), max(1, round(sp.height * s))), Image.LANCZOS)
        im.alpha_composite(q, (round(X0 + cx * sc - q.width / 2), round(Y0 + (cy - W.shape[0] / 2) * sc - q.height / 2)))
    return im.convert("RGB")
