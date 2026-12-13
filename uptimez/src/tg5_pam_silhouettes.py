"""Raises for Everyone v5, step 3: Pam's hair pat has no row (rules-hands-and-phones.md, section 0 step 2): three
solid black silhouettes at 270 px wide, two cold viewers, his pick, then the row in uptimez first.
  A  a palm on the top of her bob, at its side (v4's primp)
  B  fluffing the bob from beneath at its side, the elbow low
  C  a palm on her own chest (an existing row: "Palm on his own chest (flattered: me? about me?)")
Each arm by tg_a5.solve (the canon's arm faults + no arm across the body), the canon hand of the row.
  python3 tg5_pam_silhouettes.py -> ../raises-for-everyone/regress/tg5_pam_silhouettes.png (and _color.png)"""
import os

import cairo
import numpy as np
import kit

import tg_v5
import tg_canon
import tg_a5 as A
import pam_tg as pt

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")
H = kit.PEOPLE["PAM"]["h"]
BT = -300 * H + 78
SH = (40.0, BT + 14)
HY = BT - 44                                        # her head's centre (rig units)
VARIANTS = [("A", (34.0, HY - 26), "palm"),         # the top of her bob, at its side
            ("B", (60.0, HY + 34), "palm"),         # under the bob's side, at the jaw
            ("C", (14.0, BT + 44), "palm")]         # mid-chest (the canon row: body point bt+44, 14 to the side)


def draw(k, target, job):
    a1, a2 = A.solve(SH, target, 1)
    with tg_canon._people("quiet", job):
        pt.pam(k, 135, 470, 0.95, (-8.0, 0.0, a1, a2), "soft", look=(0.9, 0.9), seed=96)
    return a1, a2


def main():
    tg_v5.enable()
    try:
        cells, colors, report = [], [], []
        for name, target, job in VARIANTS:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
            c = cairo.Context(s)
            a1, a2 = draw(kit.Ctx(c, 0), target, job)
            f, _ = tg_canon._arm_faults(a1, a2, 1)
            report.append((name, (a1, a2), f))
            col = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
            cc = cairo.Context(col); cc.set_source_rgb(0.93, 0.89, 0.82); cc.paint(); cc.set_source_surface(s); cc.paint()
            sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 480)
            sc = cairo.Context(sil); sc.set_source_rgb(1, 1, 1); sc.paint(); sc.set_source_rgb(0, 0, 0); sc.mask_surface(s)
            for surf, lst in ((sil, cells), (col, colors)):
                surf.flush()
                lst.append(np.frombuffer(surf.get_data(), np.uint8).reshape(480, 270, 4)[:, :, :3].copy())
    finally:
        tg_v5.disable()
    import cv2
    sep = np.full((480, 24, 3), 255, np.uint8)
    for lst, nm in ((cells, "tg5_pam_silhouettes.png"), (colors, "tg5_pam_silhouettes_color.png")):
        row = []
        for i, im in enumerate(lst):
            im = im.copy(); cv2.putText(im, str(i + 1), (10, 30), 0, 1.0, (0, 0, 220), 2); row += [im, sep]
        cv2.imwrite(os.path.join(OUT, nm), np.hstack(row[:-1]))
    for r in report:
        print(r)


if __name__ == "__main__":
    main()
