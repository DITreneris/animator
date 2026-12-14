"""Raises for Everyone v5: the tablecloth's prop sheet (Tomas 13 Dec: "padaryk staltieses rekvizita, paziurim").
Top: the table with the cloth, and its black silhouette. Below: v4/v5-so-far | with the cloth, in joke A (0.80) and in
four film shots (s4, s7, s8c, s10a), full size, then the same row at feed size.
  python3 tg5_cloth_sheet.py -> ../raises-for-everyone/regress/tg5_cloth_sheet_v2.png"""
import os
import sys

import cairo
import cv2
import numpy as np
import kit

import engine_v
import tg_anim4 as M
import tg_canon
import tg_room
import tg_props5 as tp
import tg_set as ts

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")
FRAMES = [("s4", 237), ("s7", 438), ("s8c", 640), ("s10a", 828)]


def arr(s, w, h):
    s.flush()
    return np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4)[:, :, :3].copy()


def prop_row():
    out = []
    for black in (False, True):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 760, 260); c = cairo.Context(s)
        if not black:
            c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
        c.translate(20, -590); tp.cloth_table(kit.Ctx(c, 0))
        if black:
            o = cairo.ImageSurface(cairo.FORMAT_ARGB32, 760, 260); oc = cairo.Context(o)
            oc.set_source_rgb(1, 1, 1); oc.paint(); oc.set_source_rgb(0, 0, 0); oc.mask_surface(s, 0, 0); s = o
        out.append(arr(s, 760, 260))
    return np.hstack([out[0], np.full((260, 20, 3), 255, np.uint8), out[1]])


def shots(cloth):
    import tg5_a_board as B
    table0 = ts.table
    if cloth:
        ts.table = tp.cloth_table                       # before tg_canon wraps the table (its hands-on-table pass)
    tg_canon.enable(); tg_room.enable()
    try:
        s, _ = B.frame(0.80)
        out = [arr(s, 540, 960)]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        for _, f in FRAMES:
            engine_v.render(M, f, surf)
            out.append(arr(surf, 540, 960))
    finally:
        tg_room.disable(); tg_canon.disable()
        ts.table = table0
    return out


def main():
    a, b = shots(False), shots(True)
    names = ["A 0.80"] + [n for n, _ in FRAMES]
    pairs = []
    for x, y, n in zip(a, b, names):
        p = np.hstack([x, np.full((960, 6, 3), 255, np.uint8), y])
        cv2.putText(p, n + "  now | cloth", (10, 945), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 200), 2)
        pairs.append(p)
    sep = np.full((960, 16, 3), 255, np.uint8)
    full = np.hstack(sum([[p, sep] for p in pairs], []))
    full = cv2.resize(full, None, fx=0.5, fy=0.5)
    feed = np.hstack(sum([[cv2.resize(p, (p.shape[1] // 4, 240), interpolation=cv2.INTER_AREA),
                           np.full((240, 8, 3), 255, np.uint8)] for p in pairs], []))
    top = prop_row()
    W = max(full.shape[1], top.shape[1], feed.shape[1])

    def pad(img):
        return np.hstack([img, np.full((img.shape[0], W - img.shape[1], 3), 255, np.uint8)])
    sheet = np.vstack([pad(top), np.full((20, W, 3), 255, np.uint8), pad(full), np.full((20, W, 3), 255, np.uint8),
                       pad(feed)])
    p = os.path.join(OUT, "tg5_cloth_sheet_v2.png")
    cv2.imwrite(p, sheet)
    print("wrote", p)


if __name__ == "__main__":
    main()
