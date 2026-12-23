"""Zoe (the waitress) walking RIGHT with a takeaway cup, from order 34 (23 Dec): one row of four cells on lavender,
white gutters, a drawn ground line and soft floor shadows. Same cutter, scale and canvas rule as build_crowd.py;
the ground line and the shadows are erased first. Writes waitress/cup_walk_R_01..04.png (+ mirrored cup_walk_L).
    python3 build_zoe_cup.py [take]"""
import os, sys, cv2, numpy as np
from build_npc_walkers import quant, CANVAS_H
from build_crowd import cut
HERE = os.path.dirname(os.path.abspath(__file__))


def cells(im):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    m = cv2.morphologyEx((g < 248).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    b = sorted([tuple(int(v) for v in st[k][:4]) for k in range(1, n) if st[k][4] > 100000], key=lambda r: r[0])
    return b


def clean_floor(c):
    """Erase the drawn ground line and the soft shadows: ink-dark pixels on rows that are mostly ink (the line), and
    shadow pixels (a little darker than the ground, same hue) under the feet, wherever both the pixel 6 rows above and
    6 rows below are ground or shadow."""
    c = c.copy(); h, w = c.shape[:2]
    bg = np.median(c[:40].reshape(-1, 3), axis=0)
    d = np.abs(c.astype(int) - bg).max(2)
    groundish = d < 34
    dark = c.max(2) < 110
    line_rows = np.where(dark.mean(1) > 0.35)[0]
    for y in line_rows:
        for yy in range(max(0, y - 3), min(h, y + 4)):
            up, dn = max(0, yy - 7), min(h - 1, yy + 7)
            sel = groundish[up] & groundish[dn]
            c[yy][sel] = bg
    lo = int(h * 0.8)
    d = np.abs(c.astype(int) - bg).max(2)
    lav = (c[lo:, :, 0].astype(int) - c[lo:, :, 2] > 6) & (c[lo:].max(2) > 120) & (d[lo:] < 60)   # cool lavender shadows; the cream
    c[lo:][lav] = bg                                                                # sneakers are warm (R > B) and stay
    return c


if __name__ == "__main__":
    take = sys.argv[1] if len(sys.argv) > 1 else "1"
    im = cv2.imread(os.path.join(HERE, "src", "34", f"34_take{take}.jpg"))
    fr = []
    for (x, y, w, h) in cells(im):
        c = clean_floor(im[y + 6:y + h - 6, x + 6:x + w - 6])
        rgba = cut(c)
        hole = (rgba[..., 3] < 128).astype(np.uint8)                      # white sneaker highlights taken as ground:
        n, lb, st, _ = cv2.connectedComponentsWithStats(hole, connectivity=4)   # fill enclosed holes under 1500 px
        for i in range(1, n):
            x_, y_, w_, h_, a_ = st[i]
            if a_ < 1500 and x_ > 0 and y_ > 0 and x_ + w_ < hole.shape[1] and y_ + h_ < hole.shape[0]:
                rgba[..., 3][lb == i] = 255
        ys, xs = np.where(rgba[..., 3] > 128)
        fr.append((rgba, ys.min(), ys.max(), xs.min(), xs.max()))
    print(len(fr), "cells")
    s_ = CANVAS_H * 0.96 / max(f[2] - f[1] for f in fr)
    wid = int(max(f[4] - f[3] for f in fr) * s_) + 40
    out = os.path.join(HERE, "waitress")
    for k, (rgba, y0, y1, x0, x1) in enumerate(fr):
        crop = cv2.resize(rgba[y0:y1 + 1, x0:x1 + 1], None, fx=s_, fy=s_, interpolation=cv2.INTER_AREA)
        can = np.zeros((CANVAS_H, wid, 4), np.uint8); hh, ww = crop.shape[:2]; ox = (wid - ww) // 2
        can[CANVAS_H - hh:, ox:ox + ww] = crop
        quant(can).save(os.path.join(out, f"cup_walk_R_{k + 1:02d}.png"))
        quant(can[:, ::-1].copy()).save(os.path.join(out, f"cup_walk_L_{k + 1:02d}.png"))
    print("ok")
