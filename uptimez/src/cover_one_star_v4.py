"""ONE STAR (episode 11) cover v4, after the outside review of v3 (24 Dec): D's drama + A's close-up + the Ruby TV
cover dressing (warm rays behind, gold Lilita title as cover_suzan_v1). Don from the 0:01 gag's locked pose (hands on
his head, the horror face; V33m s1 frame 66), the robot with its 1/5 visor from frame 60; their room taken out by
flood fill for the cover only. Canon looks kept (the HR plate, the shirt's stain).
  PYTHONPATH=/home/claude/stubs python3 cover_one_star_v4.py [s1 frames dir]   -> ../customer-success/one_star_cover_v4.png"""
import math
import os
import sys
import cv2
import numpy as np
import cover_one_star_v3 as V3
import os32_strips as ST

S1 = sys.argv[1] if len(sys.argv) > 1 else "/tmp/os32_anim/s1"
W, H = 1080, 1920


def cut(img, seeds, tol=18):
    """alpha of the drawing with its room flooded away from the seeds (the ink lines stop the fill)"""
    m = np.zeros((img.shape[0] + 2, img.shape[1] + 2), np.uint8)
    for p in seeds:
        cv2.floodFill(img.copy(), m, p, 0, (tol,) * 3, (tol,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    a = 255 - m[1:-1, 1:-1]
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > 128).astype(np.uint8))   # the biggest piece only
    if n > 1:
        a[lab != 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))] = 0
    return cv2.GaussianBlur(a, (3, 3), 0)


def rays(cx=560, cy=1080, n=11):
    yy, xx = np.mgrid[0:H, 0:W]
    im = np.zeros((H, W, 3), np.uint8); im[:] = (120, 182, 250)                     # BGR warm orange
    im[(np.floor(np.arctan2(yy - cy, xx - cx) / (math.pi / n)) % 2) == 0] = (92, 160, 244)
    g = np.clip(1 - np.hypot(yy - cy, xx - cx) / 1500., 0, 1)[..., None]           # brighter at the middle
    return np.clip(im * (0.85 + 0.25 * g), 0, 255).astype(np.uint8)


def over(bg, fg, a, dx=0, dy=0, k=1.0, cx=540, cy=960):
    M = np.float32([[k, 0, cx * (1 - k) + dx], [0, k, cy * (1 - k) + dy]])
    f = cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_CUBIC)
    al = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR)[..., None] / 255.
    return (bg * (1 - al) + f * al).astype(np.uint8)


def layers(f=62):
    """Don and the robot as the gag draws them at frame f (os32_gag: hands on his head, the robot's 1/5), RGBA"""
    import os32_gag as GG
    ST._setup()
    g_ = GG._src(f); cam = GG.cam33(f)
    rob = np.asarray(GG.robot_layer(g_, cam).convert("RGBA")).copy()
    don = np.zeros((H, W, 4), np.uint8)
    from PIL import Image
    d = Image.fromarray(don, "RGBA")
    lays = GG.don_layers(g_, cam)
    for l in lays:
        d.alpha_composite(l)
    don = np.asarray(d).copy()
    for q in (don, rob):                                         # no soft shadows on the rays: solid drawing only
        q[..., 3] = np.where(q[..., 3] >= 150, q[..., 3], 0)
    wall = cv2.imread(os.path.join(S1, "f0060.png"))[8, 540][::-1].astype(int)      # the room seen inside his arms
    near = np.abs(don[..., :3].astype(int) - wall).sum(2) < 36
    don[near, 3] = 0
    # (after the clean-ups below, which ate pupil pixels of the wall's colour)
    # Tomas 24 Dec ("kodėl tokia bloga akis"): the D4 hands (a Gemini cut, lays[1:]) lie over the eyes; on the cover
    # the eyes go back on top: the whites of the face under the hands (lays[0]), their pupils and rims with them
    from scipy import ndimage
    body = np.asarray(lays[0].convert("RGBA"))
    white = (body[..., :3].min(2) > 232) & (body[..., 3] > 200)
    lab, n = ndimage.label(white); sz = ndimage.sum(white, lab, range(1, n + 1))
    ys, xs = np.nonzero(don[..., 3] > 128); top = ys.min()
    keep = np.zeros_like(white)
    for i in range(n):                                   # the two eye whites: big, high on the head
        cy = np.nonzero(lab == i + 1)[0].mean()
        yy_, xx_ = np.nonzero(lab == i + 1)
        w_, h_ = np.ptp(xx_) + 1, np.ptp(yy_) + 1
        if 2000 < sz[i] < 10000 and 0.7 < w_ / h_ < 1.4:             # round and eye-sized (not a sleeve)
            keep |= lab == i + 1
    kl, kn = ndimage.label(keep)                          # the two highest round whites are the eyes (not teeth)
    if kn > 2:
        cy_ = [ndimage.center_of_mass(kl == i)[0] for i in range(1, kn + 1)]
        top2 = np.argsort(cy_)[:2] + 1
        keep = np.isin(kl, top2)
    eyes = np.zeros(keep.shape, np.uint8)                 # each eye a filled ellipse over its white's box plus the
    kl, kn = ndimage.label(keep)                          # rim: the pupil touches the rim, so it is no hole to fill
    for i in range(1, kn + 1):
        yy_, xx_ = np.nonzero(kl == i)
        cv2.ellipse(eyes, ((float(xx_.min() + xx_.max()) / 2, float(yy_.min() + yy_.max()) / 2),
                           (float(np.ptp(xx_) + 22), float(np.ptp(yy_) + 22)), 0), 1, -1)
    eyes = eyes.astype(bool)
    don[eyes] = body[eyes]
    # the left eye is notched by the arm's own line even under the hands: it gets a copy of the right eye (same
    # shape, the pupil looks the same way), moved onto its centre
    lab2, n2 = ndimage.label(eyes)
    if n2 == 2:
        cs = [ndimage.center_of_mass(lab2 == i) for i in (1, 2)]
        (li, (ly, lx)), (ri, (ry, rx)) = sorted(zip((1, 2), cs), key=lambda e: e[1][1])
        m = lab2 == ri
        yy, xx = np.nonzero(m)
        ty, tx = (yy + int(round(ly - ry))), (xx + int(round(lx - rx)))
        ok = (ty >= 0) & (ty < H) & (tx >= 0) & (tx < W)
        don[ty[ok], tx[ok]] = don[yy[ok], xx[ok]]
    return don, rob


def place(bg, rgba, k, src, dst):
    """rgba scaled by k so its point src lands on dst, laid over bg (BGR)"""
    M = np.float32([[k, 0, dst[0] - k * src[0]], [0, k, dst[1] - k * src[1]]])
    f = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_CUBIC)
    a = f[..., 3:4] / 255.
    return (bg * (1 - a) + f[..., 2::-1] * a).astype(np.uint8)


def bbox(rgba):
    ys, xs = np.nonzero(rgba[..., 3] > 128)
    return xs.min(), ys.min(), xs.max(), ys.max()


def build():
    don, rob = layers()
    dx0, dy0, dx1, dy1 = bbox(don); rx0, ry0, rx1, ry1 = bbox(rob)
    im = rays()
    kd = 1000 / (dx1 - dx0)                                                         # Don's arms across the cover
    im = place(im, don, kd, ((dx0 + dx1) / 2, dy0), (600, 700))
    kr = 560 / (rx1 - rx0)                                                          # the robot in front, its 1/5 big
    im = place(im, rob, kr, ((rx0 + rx1) / 2, ry0), (250, 1200))
    from PIL import Image
    pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    return V3.headline(pil, ["STUPID", "HUMAN."], 470, 225)


if __name__ == "__main__":
    out = os.path.join(ST.CS, "one_star_cover_v4.png"); build().save(out); print(out)
