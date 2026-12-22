"""Blooper 2, the carousel (Tomas 22 Dec): the throne spins on the spot in the burnt hall; every turn somebody else sits in it: Pam, the robot, Father.
The swap happens while its back is to us. Song C. python3 blp_carousel.py <canon> <out %s.png> stills"""
import sys
CAN, DST = sys.argv[1:3]; MODE = sys.argv[3] if len(sys.argv) > 3 else "film"; sys.argv = [sys.argv[0], CAN]
import blp_two as W, blp_board as B, ps_set as PS, kit, cairo, cv2, os, math, numpy as np
FEET, S = 492, .64; X, CROP = 408, (240, 63, 613)                                    # world: the throne's middle; the 9:16 window x0, y0, height
T = os.path.join(CAN, "the-blueprint/rough_work/pic_hands/father_gemini/library_v2/father_library_T_turn.png")


def dad_cut():
    """Father seated, front (library T, row 3): the office chair taken off him."""
    im = cv2.imread(T); n = im.shape[0] / 4; c = im[int(2 * n) + 5:int(3 * n) - 5, 5:int(n) - 5]; c = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); c = cv2.addWeighted(c, 1.5, cv2.GaussianBlur(c, (0, 0), 1.6), -.5, 0)
    lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(int); bg = np.median(lab[6:60, 6:60].reshape(-1, 3), 0); near = (np.abs(lab - bg).max(2) < 14).astype(np.uint8); h, w = near.shape
    nl, l = cv2.connectedComponents(near, connectivity=4); rim = set(np.r_[l[0], l[-1], l[:, 0], l[:, -1]]) - {0}; near = (np.isin(l, list(rim)) | ((near > 0) & (np.arange(h)[:, None] > h * .62))).astype(np.uint8)          # his grey hair stays whole
    i = c.astype(int); g = (np.abs(i.max(2) - i.min(2)) < 22) & (i[..., 1] > 95) & (i[..., 1] < 175); g[:int(h * .60)] = False                                  # the chair's grey, below his hands' height
    out = cv2.dilate(near | cv2.dilate(g.astype(np.uint8), np.ones((5, 5), np.uint8)) * (np.arange(h)[:, None] > h * .60), np.ones((3, 3), np.uint8))
    nl, l, st, _ = cv2.connectedComponentsWithStats((1 - out).astype(np.uint8), connectivity=4); a = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); lo = int(h * .66); a[lo:] = cv2.medianBlur(a * 255, 13)[lo:] // 255; a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .9)
    ys, xs = np.where(a > .5); q = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)); c, a = c[q], a[q]
    return np.ascontiguousarray(np.dstack([(c * a[..., None]).astype(np.uint8), (a * 255).astype(np.uint8)]))


def paste(k, im, x, y, z, ox, oy):
    c = k.c; f = cairo.ImageSurface.create_for_data(im, cairo.FORMAT_ARGB32, im.shape[1], im.shape[0]); c.save(); c.translate(x, y); c.scale(z, z); c.translate(-ox, -oy)
    c.set_source_surface(f, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


DAD = dad_cut(); PUSH = B.pam_cut(1, 3, free=214); PH = B.pam_cut(1, 3).shape[0]


def no_badge(im):
    """Pam without her card and lanyard (Tomas 22 Dec, for the carousel): the cloth painted over them, the body's edge drawn back."""
    o = im.copy(); x0, y0 = im.shape[1] - 150, 110; q = 8; P = lambda pts: np.int32([[round((x / 6 + x0) * q), round((y / 6 + y0) * q)] for x, y in pts])
    cloth = [int(v) for v in np.median(im[y0 + 45:y0 + 60, x0 + 74:x0 + 78].reshape(-1, 4), 0)]; ink = im[y0 + 75, x0 + 24:x0 + 30].min(0).tolist()[:3] + [255]
    for pts in ([(494, 140), (522, 128), (572, 400), (512, 400), (466, 160), (436, 166), (436, 147)], [(533, 118), (592, 106), (632, 300), (636, 400), (570, 400)], [(456, 372), (634, 372), (646, 440), (654, 505), (656, 580), (644, 640), (634, 735), (456, 735)]):
        cv2.fillPoly(o, [P(pts)], cloth, cv2.LINE_AA, 3)
    cv2.polylines(o, [P([(664, 560), (652, 640), (641, 718)])], False, ink, 2, cv2.LINE_AA, 3); return np.ascontiguousarray(o)


PUSH = no_badge(PUSH)


def pam_push(k, x, feet, f, lean=-.05):
    """Pam at the throne's right, her open palm on its edge (library D, row 2)."""
    B.shadow(k, x, feet, 34 * f); kh, sk = (0.80, 0.70, 0.53), (0.94, 0.94, 0.92); h = 212 * .62 * f; z = h / PH; hem = feet - 70 * f
    for sx in (-1, 1):
        kit.cut(k, [(x + sx * 12 * f - 9 * f, hem - 6 * f), (x + sx * 12 * f + 9 * f, hem - 6 * f), (x + sx * 12 * f + 8 * f, feet - 7 * f), (x + sx * 12 * f - 8 * f, feet - 7 * f)], kh, shadow=False, lw=1.8)
        kit.cut(k, [(x + sx * 13 * f - 11 * f, feet - 9 * f), (x + sx * 13 * f + 11 * f, feet - 9 * f), (x + sx * 14 * f + 12 * f, feet), (x + sx * 14 * f - 12 * f, feet)], sk, shadow=False, lw=1.6)
    c = k.c; c.save(); c.translate(x, feet); c.rotate(lean); c.translate(-x, -feet); paste(k, PUSH, x, hem, z, PUSH.shape[1] - 88, PH); c.restore()


def seat(k, who, x, feet, s, th):
    """the throne turned by th (0 = to us) as a paper cut-out: it narrows to its edge, then its back."""
    c = k.c; f = s / .60; q = math.cos(th); sx = max(.07, abs(q)); B.shadow(k, x, feet, 78 * f * (.82 + .18 * sx))
    c.save(); c.translate(x, 0); c.scale(sx, 1); c.translate(-x, 0)
    if q >= 0:
        B.throne(k, x, feet, s); keep, B.SHADOW[0] = B.SHADOW[0], False
        if who == "pam": B.pam_seated(k, x, feet - 104 * s, feet - 12 * f, .62 * f)
        elif who == "robot": B.robot(k, x, feet - 100 * s + 33 * f, .50 * f, B.ROBOT_SIT, 0, (0, 0))
        else: z = 192 * f / DAD.shape[0]; paste(k, DAD, x, feet - 8 * f, z, DAD.shape[1] / 2, DAD.shape[0])
        B.SHADOW[0] = keep
    else:
        import rv_board3 as b3
        with b3.look("TOMORROW"): B.dhp.ceo_chair(k, x, feet, s)
        g = S / .64; kit.rect(k, x - 62 * g, feet - 241 * g, 60 * g, 33 * g, (.99, .98, .94), 7401, shadow=False, lw=1.6)                          # the tag's blank back
        PS.throne_back(k, x, feet, s, card=False)
    c.restore()


def shot(who, th=0.0, t=0.0):
    x0, y0, hh = CROP; Z = 1920 / hh; pl = W.floor_on(cv2.imread(B.PLATE)); u = 960 / pl.shape[1]
    bg = cv2.warpAffine(pl, np.float32([[Z * u, 0, -x0 * Z], [0, Z * u, -y0 * Z]]), (1080, 1920), flags=cv2.INTER_CUBIC); bg = cv2.addWeighted(bg, 1.6, cv2.GaussianBlur(bg, (0, 0), 2.2), -.6, 0)
    buf = np.ascontiguousarray(cv2.cvtColor(bg, cv2.COLOR_BGR2BGRA)); s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.scale(Z, Z); c.translate(-x0, -y0); f = S / .60
    if who != "pam": pam_push(k, X + 118 * f, FEET + 4 * f, f)
    seat(k, who, X, FEET, S, th)
    if who != "robot": rx = X - 98 * f; B.shadow(k, rx, FEET + 8 * f, 26 * f); B.robot(k, rx, FEET + 8 * f, .50 * f, ((-22, -6), (66, 112)), .10, (1, 0))
    s.flush(); return buf[..., :3].copy()


if __name__ == "__main__" and MODE == "stills":
    for n, a in (("1_pam", ("pam",)), ("2_robot", ("robot",)), ("3_dad", ("dad",)), ("4_edge", ("dad", math.pi * .33)), ("5_back", ("dad", math.pi))): cv2.imwrite(DST % n, shot(*a))
