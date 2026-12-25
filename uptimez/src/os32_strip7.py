"""One Star v32 (grill 22 Dec 3/5 and 4/5): ONE asset for the 7, the long blue strip of Tomas's 4.3w drawings
(K43w_16: blue, the white 7 in a red ring, the plan lines), cut out once; and 4.3w's ending, the strip sliding into
the taped plan's slot and snapping in (code, 1.1 s), in place of v31's insert whose 7 was another drawing.

  strip()            -> RGBA, the strip alone (its top part, above his thumb), upright
  snap(i, base)      -> frame i (0..32) of the snap-in on `base` (4.2's last drawing: the slot empty)"""
import math
import os
import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "customer-success", "gemini32", "keys43w", "tomas", "K43w_16_clean.png")
SLOT = (282, 950, 470, 1330)          # the slot in 4.2's last drawing (1080 x 1920), inside its white outline
_S = []


def strip():
    if _S:
        return _S[0]
    k = cv2.resize(cv2.imread(SRC), (1080, 1920))
    hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
    blue = cv2.inRange(hsv, (100, 120, 120), (125, 255, 255))
    blue[880:] = 0                                            # his thumb from here down
    pts = cv2.findNonZero(blue)
    rect = cv2.minAreaRect(pts)                               # the strip, tilted in his hand
    (cx, cy), (w, h), ang = rect
    if w > h:
        w, h, ang = h, w, ang - 90
    M = cv2.getRotationMatrix2D((cx, cy), ang, 1.0)
    up = cv2.warpAffine(k, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderValue=(0, 0, 0))
    x0, y0 = int(cx - w / 2) + 4, int(cy - h / 2) + 4
    crop = up[y0:y0 + int(h) - 8, x0:x0 + int(w) - 8]
    rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2RGBA)
    rgba = cv2.copyMakeBorder(rgba, 5, 5, 5, 5, cv2.BORDER_CONSTANT, value=(40, 30, 28, 255))   # its ink edge
    _S.append(Image.fromarray(rgba))
    return _S[0]


def _ease(u):
    return 1 - (1 - u) ** 3


def snap(i, base):
    """0-5 the slot empty; 6-13 the strip slides down into it (eased); 14-18 it settles with a small overshoot;
    19-21 the snap: a 2 % pop of the whole picture; 22-32 it holds"""
    x0, y0, x1, y1 = SLOT
    st = strip()
    st = st.crop((0, 0, st.width, int(st.width * (y1 - y0) / (x1 - x0))))   # the slot's shape: its foot off, the 7 and the lines kept
    s = (x1 - x0) / st.width
    st = st.resize((int(st.width * s), int(st.height * s)), Image.LANCZOS)
    im = base.copy().convert("RGBA")
    if i >= 6:
        if i < 14:
            u = _ease((i - 6) / 8.0); y = (y0 - 700) + 700 * u
        elif i < 19:
            y = y0 + 14 * math.sin(math.pi * (i - 13) / 5.0) * (1 - (i - 13) / 6.0)
        else:
            y = y0
        y = int(y)
        sh = Image.new("RGBA", st.size, (0, 0, 0, 90))            # its shadow on the plan
        im.alpha_composite(sh, (x0 + 8, max(0, y + 8)))
        im.alpha_composite(st, (x0, y)) if y >= 0 else im.alpha_composite(st.crop((0, -y, st.width, st.height)), (x0, 0))
    im = im.convert("RGB")
    if 19 <= i < 22:
        z = 1.02; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        im = im.transform(im.size, Image.AFFINE, (1 / z, 0, cx - cx / z, 0, 1 / z, cy - cy / z), Image.BICUBIC)
    return im
