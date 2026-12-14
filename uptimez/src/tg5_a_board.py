"""Raises for Everyone v5, joke A pose board (plan step 5): six key stills of tg_a5 in the canon office, full size
and at feed size, with the gates on each: canon_picture (no hand drawn by anything but the canon), hands_lr arms
(ELBOW, FOLD, TUCK), tg_room's sign check (G3), and the bubble's box inside the safe area, off the face.
  python3 tg5_a_board.py -> ../raises-for-everyone/regress/tg5_a_board_v8b.png"""
import os

import cairo
import numpy as np
import kit
from kit import Ctx

import tg_a5 as A
import tg_canon
import tg_room
import tg_sb as sb
import tg_set as ts
import xmas_bubbles as xb

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")
KEYS = [(0.0, "0.00 brow up, palm up"), (0.13, "0.13 the slap"), (0.35, "0.35 the leg flies"),
        (0.62, "0.62 the reach, eyes on it"), (0.84, "0.84 caught, wrist gives"), (1.60, "1.60 trophy, proud smirk")]
LINE = "Raises for\neveryone!"
SAFE = (18, 96, 522, 820)


def bubble(k, t):
    if True:                                            # O4 (Tomas 13 Dec): no bubble in joke A; the line is Don's
        return None                                     # note on the form, read in the insert
    if t < A.T_LINE:
        return None
    hx, hy = ts.to_screen(A.CAM, A.X_DON, A.FEET + sb.DON_HY * A.S)
    z = A.CAM[2]
    cheek = (hx - 44 * z, hy + 18 * z)                  # rules-bubbles `side`: the tip on cheek skin, mouth height
    bw, bh = 150, 74                                    # two rows at 28
    box = (cheek[0] - 15 - bw / 2, cheek[1] - 30)       # the box's edge 15 short of the tip (tail 10-20); its
    #                                                     bottom at the mouth, so the held leg stays clear under it
    xb.speech(k, LINE, [cheek], t, A.T_LINE, at=box, size=28)
    return (box[0] - bw / 2, box[1] - bh / 2, box[0] + bw / 2, box[1] + bh / 2), (hx, hy, 50 * z)


def frame(t, flag=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.save(); ts.with_cam(c, A.CAM); A.draw(k, t); c.restore()
    b = bubble(k, t)
    return s, b


def gates(t, b):
    import canon_picture as cp
    import hands_lr
    bad = []
    hands_lr.reset_log(); hands_lr.frame(cut=True)
    frame(t)
    bad += [x[1] for x in hands_lr.check_arms()]
    bad += tg_room.sign_faults()
    head = ts.to_screen(A.CAM, A.X_DON, A.FEET + sb.DON_HY * A.S)

    def draw(k):
        k.c.save(); ts.with_cam(k.c, A.CAM); A.draw(k, t); k.c.restore()
    bad += ["PICTURE " + p for p in cp.check(draw, (540, 960), [(head[0], head[1], 50 * A.CAM[2])], 17 * A.CAM[2])]
    if b and A.LAST_HELD[0] is not None:
        import math as _m
        bx, by, ang = A.LAST_HELD[0]
        ex, ey = bx + 72 * _m.cos(_m.radians(ang)), by + 72 * _m.sin(_m.radians(ang))
        (lx, ly), (mx, my) = ts.to_screen(A.CAM, bx, by), ts.to_screen(A.CAM, ex, ey)
        x0, y0, x1, y1 = b[0]
        if min(lx, mx) - 20 < x1 and max(lx, mx) + 20 > x0 and min(ly, my) - 20 < y1 and max(ly, my) + 20 > y0:
            bad.append("BUBBLE over the held leg")
    if b:
        (x0, y0, x1, y1), (fx, fy, fr) = b
        if x0 < SAFE[0] or y0 < SAFE[1] or x1 > SAFE[2] or y1 > SAFE[3]:
            bad.append("BUBBLE outside the safe area")
        if x1 > fx - fr and x0 < fx + fr and y1 > fy - fr and y0 < fy + fr:
            bad.append("BUBBLE over the face")
    return bad


def main():
    os.makedirs(OUT, exist_ok=True)
    import tg_v5
    tg_v5.enable()
    try:
        cols = []
        for t, label in KEYS:
            s, b = frame(t)
            bad = gates(t, b)
            a = np.frombuffer(s.get_data(), np.uint8).reshape(960, 540, 4)[:, :, :3].copy()
            cols.append((a, label, bad))
            print(("OK    " if not bad else "FAULT ") + label + ("" if not bad else ": " + "; ".join(bad)))
    finally:
        tg_v5.disable()
    import cv2
    pad = 12
    W = len(cols) * (540 + pad) + pad
    sheet = np.full((960 + 60 + 480 + 40, W, 3), 255, np.uint8)
    for i, (a, label, bad) in enumerate(cols):
        x = pad + i * (540 + pad)
        sheet[50:1010, x:x + 540] = a
        cv2.putText(sheet, label, (x, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (40, 40, 40) if not bad else (0, 0, 200), 2)
        small = cv2.resize(a, (135, 240), interpolation=cv2.INTER_AREA)
        sheet[1030:1270, x:x + 135] = small
    cv2.putText(sheet, "feed size (270 px wide frame, shown at 135)", (pad, 1300), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (40, 40, 40), 2)
    p = os.path.join(OUT, "tg5_a_board_v8b.png")
    cv2.imwrite(p, sheet)
    print("wrote", p)


if __name__ == "__main__":
    main()
