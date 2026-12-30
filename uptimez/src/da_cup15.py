"""The Double Agent 15a part 2 (30 Dec, Tomas: "A"): the SMALL cup Pam gave him stays small to the end (5.2). The hold is the
library's own cell for this job, F-C1 / C2 (father_library_C_personal.png: an espresso cup by its ear over a saucer): only the
hand and the cup, no ring, no velvet; Don's sleeve is drawn to it. His lists have no such cell; the hands are one for the
whole cast. Mirrored here to read as da_canon_mug's cells (the screen-left arm).  build: python3 da_cup15.py <the sheet>"""
import json
import math
import os

import numpy as np

import da_canon_mug as M

ON = [False]
N, U = "demi", M.U
X0, Y0, W_, H_ = 146, 170, 132, 100                          # the piece of the sheet
_g = lambda pts: [(145 + x / 9.0, 165 + y / 9.0) for x, y in pts]
HAND = _g([(458, 290), (480, 220), (540, 165), (640, 115), (700, 100), (800, 105), (900, 130), (990, 170), (1040, 230), (1080, 320),
           (1110, 420), (1135, 530), (1135, 640), (1115, 740), (1080, 810), (1020, 870), (940, 895), (860, 880), (810, 830), (795, 797),
           (720, 790), (670, 750), (650, 690), (610, 650), (595, 590), (560, 570), (520, 520), (510, 450), (525, 395), (520, 385),
           (480, 360), (458, 320)])
CUP = _g([(60, 215), (75, 180), (130, 160), (250, 155), (380, 160), (430, 185), (440, 222), (470, 225), (520, 250), (545, 330), (540, 385),
          (500, 425), (440, 437), (415, 440), (395, 490), (340, 535), (250, 548), (170, 530), (100, 470), (72, 380), (60, 290)])
S = 2.0
_m = lambda p: (1253 - p[0], p[1])
WRIST = _m(_g([(985, 700)])[0])                             # inside the hand's heel: the sleeve ends under it
CUPM, RIM = _m(_g([(250, 0)])[0])[0], _g([(0, 180)])[0][1]
M.CELLS[N] = dict(sheet="father C1", s=S, S=WRIST, whole=None, unit=True, mug=True, inside=None, holes=[],
                  body=(_m(_g([(415, 0)])[0])[0], _m(_g([(88, 0)])[0])[0], 185, 222.5))
CUP_DX, RIM_DY = (CUPM - WRIST[0]) / S, (RIM - WRIST[1]) / S
REST, SIP = (46.0, 31.0), (42.0, -27.0)                      # the cup's middle and its rim: at his chest, at his lips (rig units)


ELBOW = (-17.0, 45.0)                                        # at the sip (C2: the forearm nearly upright)


def build(sheet):
    import cv2
    im = cv2.imread(sheet)[Y0:Y0 + H_, X0:X0 + W_]
    u = cv2.GaussianBlur(cv2.resize(im, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), U * .3).astype(int)
    B, G, R = u[..., 0], u[..., 1], u[..., 2]

    def poly(p):
        m = np.zeros(R.shape, np.uint8)
        cv2.fillPoly(m, [np.round((np.array(p) + .5 - (X0, Y0)) * U).astype(np.int32)], 255, cv2.LINE_AA)
        return np.clip((cv2.GaussianBlur(m, (0, 0), 9) / 255. - .5) * 7 + .5, 0, 1)
    hand, cup = poly(HAND), poly(CUP)
    box = lambda x0, y0, x1, y1: (slice(int((165 + y0 / 9. - Y0 + .5) * U), int((165 + y1 / 9. - Y0 + .5) * U)),
                                  slice(int((145 + x0 / 9. - X0 + .5) * U), int((145 + x1 / 9. - X0 + .5) * U)))
    lum = (R + G + B) / 3; light = lum > 140; skin = light & (R - B > 34) & (hand > .5)
    skin[box(780, 474, 960, 592)] = True; skin[box(880, 430, 962, 632)] = True            # his ring off: bare finger
    white = light & ~skin & (cup > .5)
    ys, xs = np.mgrid[:R.shape[0], :R.shape[1]]; q = _g([(250, 224)])[0]
    ins = (((xs / U + X0 - .5 - q[0]) / 16.6) ** 2 + ((ys / U + Y0 - .5 - q[1]) / 3.1) ** 2) < 1
    ink_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(.55 * U) + 1,) * 2)     # the thin lines up to the film's
    skin = cv2.erode(skin.astype(np.uint8), ink_) > 0; white = cv2.erode(white.astype(np.uint8), ink_) > 0
    a = np.maximum(hand, cup)
    k_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(3.6 * U) + 1,) * 2)
    ring = (a > .02) & (cv2.erode((a > .5).astype(np.uint8), k_) == 0)
    soft = lambda m: (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.6) * 255).round().astype(np.uint8)
    f = os.path.join(M.OUT, N + "_unit.png")
    zero = np.zeros(R.shape, np.uint8)
    cv2.imwrite(f, np.dstack([zero, soft(skin & ~ins & ~ring), soft(white & ~ins & ~ring), (a * 255).astype(np.uint8)])[:, ::-1])
    cv2.imwrite(f[:-4] + "_in.png", soft(ins)[:, ::-1])
    p = os.path.join(M.OUT, "mug_bank.json"); b = json.load(open(p)); b[N] = [1254 - X0 - W_, Y0]; json.dump(b, open(p, "w"))


def arm(k, flip, sx, sy, col, skin, u=0.0, tip=0.0):
    """Don's arm with the small cup: u 0 at his chest .. 1 at his lips; tip: degrees it tips toward him"""
    import da_canon_arms as CA
    c = k.c
    at = [a + (b - a) * u for a, b in zip(REST, SIP)]
    W = (at[0] - CUP_DX, at[1] - RIM_DY)
    W0 = (REST[0] - CUP_DX, REST[1] - RIM_DY)
    E0 = CA._elbow((0, 0), W0, 47.0, 41.0, (-34, 80))         # the elbow outside him, and there it stays as the cup goes up
    E = [a + (b - a) * u for a, b in zip(E0, ELBOW)]
    c.save(); c.translate(sx, sy); c.scale(-1 if flip else 1, 1)
    CA.sleeve(k, (0, 0), E, W, 24.0, col, crease=False)
    import kit
    q = math.atan2(W[1] - E[1], W[0] - E[0]); h = 12.0 - CA.LW / 2   # the cuff closed: its end shows past the hand's heel
    c.set_source_rgb(*kit.INK); c.set_line_width(CA.LW); c.set_line_cap(1); c.new_path()
    c.move_to(W[0] - math.sin(q) * h, W[1] + math.cos(q) * h); c.line_to(W[0] + math.sin(q) * h, W[1] - math.cos(q) * h); c.stroke(); c.set_line_cap(0)
    c.translate(*W); c.translate(CUP_DX, RIM_DY); c.rotate(-math.radians(tip)); c.translate(-CUP_DX, -RIM_DY)
    M._place(k, N, "unit", M._surf(N, "unit", col, skin, M.WHITE, M.COFFEE), False)
    c.restore()


if __name__ == "__main__":
    import sys
    build(sys.argv[1])
