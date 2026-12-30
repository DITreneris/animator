"""Sofía's 32 poses for Tomas's own Gemini run (28 Dec 07:35): the clean start picture and two numbered guide sheets, 16 poses each, in the film's order. Her rig, library_v3 hands.
  SOFIA_LIB3=<library_v3> python3 spoon_poses_v1.py <out dir>"""
import os, sys; OUT = sys.argv[1]
import spoon_board_v2 as B, cairo, numpy as np, cv2, math
from spoon_board_v2 import SS, SF, V
from kit import Ctx
from PIL import Image, ImageDraw, ImageFont
BG = (.86, .87, .88)
R, P1, P2, P3 = (-5, 0), (12, 112), (12, 130), (14, 146)          # her free arm: down, rising, nearly up, the "Oops." palm
D, L1, W1, W2, F0, F1, F2, U = (-14, -76), (-22, -86), (-20, -112), (-12, -136), (-44, -92), (-56, -72), (-64, -56), (-34, -114)      # her spoon arm: in the cup, lifted, wound up twice, the flick in three, held up
SP, FL, OP, NO = -217, -218, 206, None
#   spoon arm, spoon hand, free arm, free hand, face, lean
POSES = [(D, FL, R, NO, 322, 0), (D, FL, R, NO, 301, 0), (L1, FL, R, NO, 301, 0), (W1, SP, R, NO, 301, 1), (W2, SP, R, NO, 346, 3), (F0, FL, R, NO, 301, 0), (F1, FL, R, NO, 301, -2), (F2, FL, R, NO, 322, -3),
         (F2, FL, R, NO, 337, -2), (U, SP, R, NO, 311, 0), (U, SP, P1, OP, 303, 0), (U, SP, P2, OP, 307, 0), (U, SP, P3, OP, 9001, 0), (U, SP, P3, OP, 9004, 2), (U, SP, P3, OP, 9001, -2), (U, SP, P3, OP, 304, 0),
         (U, SP, P2, OP, 303, 0), (U, SP, R, NO, 504, 0), (U, SP, R, NO, 319, 0), (U, SP, R, NO, 9002, -3), (U, SP, R, NO, 9002, 3), (U, SP, R, NO, 9002, 0), (U, SP, R, NO, 309, 0), (U, SP, R, NO, 304, 0),
         (U, SP, R, NO, 9003, 0), (U, SP, P2, OP, 9003, 2), (U, SP, P3, OP, 9004, 3), (U, SP, P3, OP, 9001, 0), (U, SP, R, NO, 300, 0), (U, SP, R, NO, 323, 0), (U, SP, R, NO, 302, 0), (L1, FL, R, NO, 322, 0)]


def figure(p, w, h, scale, cx, foot):
    a1, h1, a2, h2, face, lean = p; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.set_source_rgb(*BG); c.paint(); k = Ctx(c, 0); x, y, _ = V.SOF
    c.translate(cx, foot); c.scale(scale, scale); c.rotate(math.radians(lean)); c.translate(-x, -y); V.sofia(k, a1 + a2, (h1, h2), face); s.flush()
    return np.ndarray((h, w, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    cv2.imwrite(OUT + "/start.png", figure((U, SP, R, NO, 303, 0), 1080, 1920, 5.3, 690, 1560))
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34); n = 512
    for b in (0, 1):
        S = Image.new("RGB", (4 * n, 4 * n), "white"); D_ = ImageDraw.Draw(S)
        for i, p in enumerate(POSES[b * 16:b * 16 + 16]):
            im = figure(p, n - 6, n - 6, 2.3, 285, 480); x, y = i % 4 * n + 3, i // 4 * n + 3; S.paste(Image.fromarray(im[..., ::-1]), (x, y)); D_.text((x + 14, y + 8), str(b * 16 + i + 1), "black", F)
        S.save("%s/guide_%d.png" % (OUT, b + 1))
