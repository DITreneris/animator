"""DADDY'S HOME loop 2: Don from behind, painted (Gemini, Tomas 24 Dec) in place of dh_back's rig: a black vest, a black headset and a hair he has not from the front.
Six pictures of one figure: his arms down, then his right arm rising in five steps. One body for all (the first picture's), only the arm changes.
  python3 dh_back2.py build REST UP1 UP2 UP3 UP4      the cut-outs into daddys-home/don_back/
  draw(k, step, x, y, w)     x, y: the head's middle, w: the head's width; step 0..4     raise_(i), lower(i): the step at a drawing of 3.1, 3.2"""
import os
import sys

import cairo

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "daddys-home", "don_back")
Z = 0.62                                                    # the files' size against the paints' 1725 px
HX, HY, HW = 718 * Z, 730 * Z, 720 * Z                      # the head in the files
AT31, AT113 = (112, 655, 156), (36, 768, 208)               # 3.1 and 3.2: he stands whole in the frame; 11.3, 11.4: over his shoulder
_S = {}


def build(files):
    import cv2
    import numpy as np
    pal = np.array([(166, 199, 245), (84, 47, 32), (244, 250, 249), (143, 142, 142), (222, 228, 249), (24, 28, 38)], float); body = None
    for n, f in enumerate(files):
        a = cv2.imread(f); a = cv2.resize(a, (1725, int(round(a.shape[0] * 1725.0 / a.shape[1]))), interpolation=cv2.INTER_CUBIC)[:2150]; h, w = a.shape[:2]
        q = cv2.medianBlur(a, 3); bg = np.zeros((h + 2, w + 2), np.uint8)
        for p in [(5, 5), (w - 5, 5), (5, h - 5), (w - 5, h - 5)] + [(x, h - 4) for x in range(190, 1300) if (np.abs(q[h - 4, x].astype(int) - (216, 207, 204)) < 14).all()]:
            if not bg[p[1] + 1, p[0] + 1]:
                cv2.floodFill(q, bg, p, 0, (18, 18, 18), (18, 18, 18), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
        fig = cv2.erode(255 - bg[1:-1, 1:-1], np.ones((3, 3), np.uint8), iterations=1); m, lab, st, _ = cv2.connectedComponentsWithStats(fig); fig = np.where(lab == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8)
        d = np.sqrt(((a[:, :, None, :].astype(np.float32) - pal[None, None].astype(np.float32)) ** 2).sum(3)); j = d.argmin(2); near = d.min(2) < 26; a = np.where(near[..., None], pal[j], a).astype(np.uint8); a = cv2.erode(a, np.ones((5, 5), np.uint8))     # the line as thick as the room's; flat paint: the blotches of the picture gone
        b = np.dstack([a, cv2.GaussianBlur(fig, (3, 3), 0)])
        if body is None:
            body = b
        else:                                               # the arm: right of the armhole, and all that is right of the ear piece
            yy, xx = np.mgrid[:h, :w]; arm = ((xx > 1052) & (yy > 1165)) | (xx > 1160); b = np.where(arm[..., None], b, body)
        p = b.astype(np.float32); p[..., :3] *= p[..., 3:] / 255.0; p = cv2.resize(p, None, fx=Z, fy=Z, interpolation=cv2.INTER_AREA); al = np.maximum(p[..., 3:], 1e-3); p[..., :3] = np.minimum(p[..., :3] / al * 255.0, 255)
        cv2.imwrite(os.path.join(DIR, "don_back_%d.png" % n), p.round().astype(np.uint8))


def draw(k, step, x, y, w):
    if step not in _S:
        _S[step] = cairo.ImageSurface.create_from_png(os.path.join(DIR, "don_back_%d.png" % step))
    c = k.c; z = w / HW; c.save(); c.translate(x, y); c.scale(z, z); c.translate(-HX, -HY); c.set_source_surface(_S[step], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def raise_(i):
    return ([0, 1, 2, 4] + [3] * 99)[i]                     # up, a little past, and there it stays


def lower(i):
    return ([2, 1] + [0] * 99)[i]


def shot(k, sid, i):
    """in the frame's own 540 units"""
    draw(k, *((raise_(i) if sid == "3.1" else lower(i) if sid == "3.2" else 0,) + (AT31 if sid in ("3.1", "3.2") else AT113)))


if __name__ == "__main__":
    os.makedirs(DIR, exist_ok=True); build(sys.argv[2:])
