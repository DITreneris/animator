"""The Double Agent, 29 Dec: Mom's fists on her hips, the canon's own (uptimez, mom_library_E_basic cell 5; the hand is the
library's ready cut of it, daddys_home_gemini/library_v2/mom_hip.png). The sleeve is the cell's: its width, its line, its bend.
  python3 da_canon_mom.py <uptimez/the-blueprint/rough_work/pic_hands>   rebuilds the cut"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "the-double-agent", "canon_arms")
SRC = "daddys_home_gemini/library_v2/mom_hip.png"
WR = (61.5, 73.3)                                           # the wrist in the cut (the library's mom.json)
Z = 0.155                                                   # rig units to a pixel of the cut
FORE = 33.0                                                 # E5: the forearm's way, degrees in from straight down
L2, WIDE = 43.0, 23.0


def build(lib):
    import cv2
    m = cv2.imread(os.path.join(lib, SRC), -1).astype(int); B, G, R, a = [m[..., i] for i in range(4)]
    sk = ((R > 150) & (a > 128)).astype(np.float32)
    cv2.imwrite(os.path.join(OUT, "mom_hip.png"), np.dstack([np.zeros(a.shape), cv2.GaussianBlur(sk, (0, 0), .7) * 255, np.zeros(a.shape), a]).astype(np.uint8))


_P = {}


def _surf(skin):
    import cairo, cv2, kit
    key = tuple(skin[:3])
    if key not in _P:
        m = cv2.imread(os.path.join(OUT, "mom_hip.png"), -1).astype(np.float32) / 255; a = m[..., 3:]; h = m[..., 1:2]
        rgb = np.array(kit.INK) * (1 - h) + np.array(skin[:3]) * h
        px = (np.dstack([rgb[..., ::-1] * a, a]).clip(0, 1) * 255).astype(np.uint8).copy(order="C"); _P[key] = (px, cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]))
    return _P[key][1]


def hip(k, side, sx, sy, a1, a2, col, skin, ln=50):
    """her arm akimbo at the rig's shoulder: the rig's own upper arm, then the cell's forearm and hand"""
    import cairo, da_canon_arms as CA
    a1, a2 = side * 60.98, -side * 106.26                   # (E5's bend always: in a lean the rig's solver pulled one hand off her)
    c = k.c; r = math.radians; q = -side; E = (sx + math.sin(r(a1)) * ln, sy + math.cos(r(a1)) * ln)
    f = FORE + (abs(a1 + a2) - 45) * 0.8; W = (E[0] + q * math.sin(r(f)) * L2, E[1] + math.cos(r(f)) * L2)
    CA.sleeve(k, (sx, sy), E, W, WIDE, col, crease=True)
    c.save(); c.translate(*W); c.scale(q, 1); c.rotate(-r(f - FORE)); c.scale(Z, Z); c.set_source_surface(_surf(skin), -WR[0], -WR[1]); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    return W


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
