"""E04, the contract's tail (Tomas 30 Dec: the weakest part of the film): it runs, jams in the CEO door, pops through and lands in the office.
One ribbon function for the hall and the office; the roll is drawn in the same paper and turns. d61, d62, d71: (u, d) at 15 a second.
  python3 e04_strip_v2.py <dir>    eight stills"""
import os, sys, math, cv2, numpy as np
import e04_film_v1 as M, e04_door_strip_v1 as DR, e04_polish_v1 as PO
from e04_film_v1 import once, keys, eio, ss, XX, YY, W, H
INK, CREAM, SHADE = (.13, .08, .09), (.965, .945, .885), (.86, .82, .745)

def bez(p, n=70):
    t = np.linspace(0, 1, n)[:, None]; p = np.float64(p); return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]
def ribbon(im, pts, h0, h1, shadow=True):
    """a paper band standing on its edge along pts (its lower edge), h0 -> h1 high: one width, an unbroken outline, the inner side darker"""
    P = np.float64(pts); n = len(P); h = np.linspace(h0, h1, n)
    if shadow:
        s, c = M.surf(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_source_rgba(.25, .14, .06, .28); c.set_line_width(13); c.set_line_join(1); c.translate(0, 0); c.stroke(); im = M.over(im, s)
    s, c = M.surf(); c.set_line_join(1); c.set_line_cap(1)
    for i in sorted(range(n - 1), key=lambda i: P[i, 1] + P[i + 1, 1]):
        a, b = P[i], P[i + 1]; c.move_to(*a); c.line_to(*b); c.line_to(b[0], b[1] - h[i + 1]); c.line_to(a[0], a[1] - h[i]); c.close_path(); k = np.clip(.5 + (b[0] - a[0]) / (np.hypot(*(b - a)) + 1e-6), 0, 1); c.set_source_rgb(*[q * k + w * (1 - k) for q, w in zip(CREAM, SHADE)]); c.fill_preserve(); c.set_line_width(1.6); c.stroke()
        for j, o0, o1 in [(j, o0 * h[j], o0 * h[j + 1]) for j in (i - 1, i, i + 1) if 0 <= j < n - 1 for o0 in (0, 1)]: a, b = P[j], P[j + 1]; c.move_to(a[0], a[1] - o0); c.line_to(b[0], b[1] - o1); c.set_source_rgb(*INK); c.set_line_width(5.5); c.stroke()
    return M.over(im, s)

def roll(im, x, y, k=1., spin=0., sx=1., sy=1., deg=0., clip=None, shadow=True):
    """the contract's end, rolled: a cylinder in the ribbon's own paper and ink, turning round its spiral; x, y its middle"""
    if shadow: s, c = M.surf(); c.save(); c.translate(x + 6, y + 70 * k * sy); c.scale(112 * k * sx, 15 * k); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgba(.25, .14, .06, .30); c.fill(); im = M.over(im, s)
    s, c = M.surf(); c.translate(x, y); c.rotate(math.radians(deg)); c.scale(k * sx, k * sy); c.set_line_join(1); c.set_line_cap(1); rx, ry, ex, ey = 38., 64., 116., -16.; c.translate(-58, 8)
    def ell(dx, dy, q=1., a0=0, a1=7): c.save(); c.translate(dx, dy); c.scale(rx * q, ry * q); c.arc(0, 0, 1, a0, a1); c.restore()
    lw = 6 / k; hp = math.pi / 2; c.new_path(); c.move_to(0, -ry); c.line_to(ex, ey - ry); ell(ex, ey, 1, -hp, hp); c.line_to(0, ry); c.close_path(); c.set_source_rgb(*CREAM); c.fill_preserve(); c.save(); c.clip_preserve(); c.new_path()
    c.move_to(0, ry * .45); c.line_to(ex + 60, ey + ry * .42); c.line_to(ex + 60, ey + 90); c.line_to(0, 90); c.close_path(); c.set_source_rgb(*SHADE); c.fill(); c.restore(); c.new_path(); c.move_to(0, -ry); c.line_to(ex, ey - ry); ell(ex, ey, 1, -hp, hp); c.line_to(0, ry); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    ell(0, 0); c.set_source_rgb(.925, .885, .80); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    for i in range(131): r = .10 + .74 * i / 130; a = spin + i / 130 * 2 * math.pi * 2.6; (c.move_to if i == 0 else c.line_to)(rx * r * math.cos(a), ry * r * math.sin(a))
    c.set_source_rgb(*INK); c.set_line_width(3.6 / k); c.stroke(); q = M.over(im, s)
    return q if clip is None else (im * (1 - clip[..., None]) + q * clip[..., None]).astype(np.uint8)
def burst(im, x, y, r, n=7, a0=2.0, a1=5.4, w=8):
    s, c = M.surf(); [(c.move_to(x + r * math.cos(a), y + r * math.sin(a)), c.line_to(x + r * 1.45 * math.cos(a), y + r * 1.45 * math.sin(a))) for a in np.linspace(a0, a1, n)]; c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(1); c.stroke(); return M.over(im, s)
def puff(im, x, y, k):
    """dust on the floor, k 0..1"""
    s, c = M.surf()
    for i, (dx, dy, r) in enumerate(((-90, 6, 30), (-35, -12, 36), (40, 2, 32), (95, 10, 22))): c.arc(x + dx * (1 + 1.1 * k), y + dy - 26 * k, r * (1 - .75 * k), 0, 7); c.set_source_rgba(.93, .87, .76, .9 * (1 - k)); c.fill_preserve(); c.set_source_rgba(*INK, .8 * (1 - k)); c.set_line_width(4); c.stroke()
    return M.over(im, s)

def waving(fn, u0):
    """the kiosk: the painted ribbon keeps its drawing, a wave runs down it from his fist and grows toward the loose end"""
    def f(u, d):
        body, L, strip = keep(); w = strip.shape[1]; yy, xx = np.mgrid[0:strip.shape[0], 0:w].astype(np.float32); v = u + u0; a = 24 * ss((xx - 520) / 500) * ss(v / .25); q = cv2.remap(strip.astype(np.float32), xx, (yy + a * np.sin(xx / 95. - v * 15)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0); M.leaver = lambda: (body, L, q)
        try: return fn(u, d)
        finally: M.leaver = keep
    keep = M.leaver; return f
d52, d53 = waving(M.d5_2, 0), waving(M.d5_3, 1.)

# ---------------------------------------------------------------- the hall: the end jams in the door
JAM, TUG1, TUG2, POP, N61 = 8, 13, 18, 21, 27                 # drawings
def doorway(im, op):
    """the door swings `op` px wider at its free edge; its own paint is stretched between the jamb and the hinge"""
    if abs(op) < .3: return im
    xe = 710 - 40 * YY / 1076.; xj, xh = 604., 834.; ne = xe + op; m = np.where(XX < ne, xj + (XX - xj) * (xe - xj) / (ne - xj), xe + (XX - ne) * (xh - xe) / (xh - ne)); m = np.where((XX > xj) & (XX < xh) & (YY < 1086), m, XX); return cv2.remap(im, m.astype(np.float32), YY.astype(np.float32), cv2.INTER_CUBIC)
def d61(u, d):
    e = DR.load_clean(); t = d; J = (672, 1108); K = keys; G = (640, 1074)
    op = K(t, (JAM - 1, 0), (JAM, 26), (JAM + 1, -10), (JAM + 2, 8), (JAM + 4, 0), (TUG1, 0), (TUG1 + 1, 34), (TUG1 + 3, 6), (TUG2, 10), (POP - 1, 58), (POP, 84), (POP + 2, -30), (POP + 3, 18), (POP + 4, -8), (POP + 5, 0)); im = doorway(e, op)
    if t < POP:
        q = min(1., t / JAM); v = q ** 1.25; x, y = 1075 + (J[0] + 40 - 1075) * v, 1425 + (J[1] - 1425) * v; hop = 26 * abs(math.sin(q * math.pi * 2)) * (1 - q); k = 1.12 - .22 * v; spin = -(1075 - x) / 62.
        slack = K(t, (0, 1), (4, .85), (JAM, .04), (JAM + 2, .55), (TUG1, .5), (TUG1 + 1, 0), (TUG1 + 3, .45), (TUG2, .1), (TUG2 + 1, 0)); sx, sy = 1, 1; deg = 0
        if t >= JAM: sx = K(t, (JAM, .72), (JAM + 1, 1.1), (JAM + 2, .95), (JAM + 3, 1), (TUG1, 1), (TUG1 + 1, .70), (TUG1 + 2, .98), (TUG1 + 3, 1.04), (TUG2, .96), (POP - 1, .52)); sy = 1 + (1 - sx) * .55; x = J[0] + 40 - 70 * (1 - sx) + K(t, (JAM, 0), (JAM + 2, 26), (TUG1, 24), (TUG1 + 1, -4), (TUG1 + 3, 18), (TUG2, 6), (POP - 1, -14)); deg = K(t, (JAM, -8), (JAM + 2, 5), (TUG1, 4), (TUG1 + 1, -10), (TUG1 + 3, 4), (TUG2, -4), (POP - 1, -14)) + (3 * (-1) ** t if TUG2 < t < POP else 0)
        ex, ey = x - 62 * k * sx, y + 60 * k * sy; far = np.hypot(ex - G[0], ey - G[1]); w = slack * min(1, far / 260.); p = bez([G, (G[0] - 250 * w, G[1] + 80 * w + 10), (ex - 260 * w, ey + 40 * w - 10 * (1 - w)), (ex, ey)]); g = np.linspace(0, 1, len(p)); p[:, 1] += 13 * w * np.sin(g * 11 - t * 1.5) * np.sin(g * math.pi); p[:, 1] = np.maximum(p[:, 1], 1078)
        im = ribbon(im, p, 34, 50 * k); im = roll(im, x, y - hop, k, spin, sx, sy, deg)
        if t in (JAM, TUG1 + 1): im = burst(im, x + 30, y - 10, 150, 6, -1.35, 1.0)
    else:
        v = t - POP; hole = ((XX > 606) & (XX < 710 - 40 * YY / 1076. + op) & (YY < 1074)).astype(np.float32)
        if v == 0: im = ribbon(im, [(636, 1072), (640, 1090)], 34, 34, False); im = roll(im, 650, 1010, .82, 1, .46, 1.35, -12, clip=np.maximum(hole, (YY >= 1074) * (XX > 600) * (XX < 760)).astype(np.float32), shadow=False); im = burst(im, 660, 1060, 175, 9, .15, 3.0, 9)
        if v == 1: im = roll(im, 645, 980, .5, 2, .6, 1.2, -20, clip=hole, shadow=False)
        if v < 5: im = puff(im, 690, 1130, v / 5.)
    return cv2.warpAffine(im, np.float32([[1.22, 0, 540 - 1.22 * 637], [0, 1.22, 930 - 1.22 * 1060]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

# ---------------------------------------------------------------- the office: it lands, the Client does not look
HIT, LAND, N62 = 8, 14, 23
def d62(u, d):
    import e04_film_v2 as F, e04_tv_live_v1 as TV; bg, L = F.don62(); bg = TV.screen(bg, d); bg[1392:1452, 850:914] = bg[1392:1452, 914:915]; keep, kc = M.office, M.cam; M.office = lambda: (bg, np.zeros((H, W), np.float32)); M.cam = lambda im, *a, **k: im; kb = M.bend; M.bend = lambda b, w, px, py, *a: b if (px, py) in ((520, 1010), (330, 600), (590, 600)) else kb(b, w, px, py, *a)      # the Client is a rock (Tomas 30 Dec: his sway threw him out); the TV plays a real clip, no still is swayed
    try: im = M.d6_2(u, d)
    finally: M.office, M.cam, M.bend = keep, kc, kb
    t = d; q = keys(t, (0, 70), (1, 78), (2, 66), (3, 84), (4, 104), (6, 30), (HIT, 14), (HIT + 1, 74), (HIT + 3, 40), (HIT + 6, 0), (LAND, -2), (LAND + 1, 14), (LAND + 3, 0)); nod = keys(t, (HIT, 0), (HIT + 1, 26), (HIT + 3, 8), (HIT + 5, 0)); w = ss((1462 - YY) / 400); wn = ss((1230 - YY) / 40)
    L = cv2.remap(L, (XX - w * q * -1 * -1 - wn * nod).astype(np.float32), (YY - w * abs(q) * .16 - wn * nod * .5).astype(np.float32), cv2.INTER_LINEAR); k = .78
    if t >= LAND: im = desk(im, t - LAND)
    im = M.comp(im, L)
    if 5 <= t < LAND:
        if t <= HIT: v = (t - 5) / (HIT - 5.); x, y = 1130 + (965 - 1130) * v, 905 + (1085 - 905) * v ** 1.6
        else: v = (t - HIT) / float(LAND - HIT); x, y = 965 + (385 - 965) * v, 1085 + (1290 - 1085) * v - 4 * 330 * v * (1 - v)
        tail = [(x + 60 + 26 * i + 14 * math.sin(i + t), y + 44 + 30 * math.sin(i * .8 + t * 1.2) - i * 4) for i in range(9)] if t <= HIT else [(x + 50 + 24 * i, y + 40 - 13 * i + 22 * math.sin(i * .9 + t * 1.3)) for i in range(9)]
        im = ribbon(im, tail, 40, 34, False); im = roll(im, x, y, k, -t * 1.1, deg=-t * 24, shadow=False)
        if t == HIT: im = burst(im, 925, 1085, 120, 6, -1.9, 1.0)
    return M.cam(im, 1, 520, 880)
def desk(im, v):
    s = {0: .78, 1: 1.10, 2: .96}.get(v, 1.); x, y = 385, 1290; p = [(x + 40 + 26 * i, 1352 + 5 * math.sin(i * .9 + v) * (1 if v < 6 else .6)) for i in range(11)]; im = ribbon(im, p, 40, 36); im = roll(im, x, y + 58 * (1 - s), .78, -1.2 - .3 * min(v, 3), 2 - s, s); return burst(im, x, y, 135, 7, 3.3, 6.1) if v == 0 else im

# ---------------------------------------------------------------- the pen, blind: the whole arm is one layer, both men in the frame
@once
def pen71():
    """A: the arm at rest; B: the hand on the pen (48 take 1, Gemini). The arm of B whole, A without its arm, A's cuff to lie over the elbow"""
    A = M.hand71()[0]; B = M.rd("office/48_take1.jpg"); O = np.float32([340, 960]); P = lambda q, f=3: M.poly([tuple(np.float32(p) + O) for p in q], f)
    def skin(I, z):
        h = cv2.cvtColor(I, cv2.COLOR_BGR2HSV); k = ((h[..., 0] < 20) & (h[..., 1] > 60) & (h[..., 2] > 120) & (z > .5)).astype(np.uint8); k = M.big(cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))); return cv2.GaussianBlur((M.solid(cv2.dilate(k.astype(np.uint8), np.ones((9, 9), np.uint8))) * (z > .5)).astype(np.float32), (3, 3), 0)
    zb = P([(74, 162), (88, 124), (118, 98), (148, 85), (220, 99), (310, 57), (375, 43), (446, 58), (460, 100), (452, 142), (418, 177), (370, 189), (255, 183), (218, 194), (207, 209), (185, 211), (165, 200), (148, 193), (132, 181), (111, 162), (102, 181), (86, 180)], 1); za = P([(310, 100), (350, 66), (410, 48), (460, 58), (460, 130), (448, 165), (456, 190), (452, 275), (420, 296), (366, 290), (342, 266), (298, 248), (314, 212), (328, 180), (322, 140)], 1)
    ma, mb = skin(A, za), skin(B, zb); hole = cv2.dilate((ma > .02).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0; bg = A.copy(); clear = cv2.dilate((mb > .02).astype(np.uint8), np.ones((9, 9), np.uint8)) == 0; brown = np.median(B[1165:1200, 660:700].reshape(-1, 3), 0); bg[hole & clear] = B[hole & clear]; bg[hole & ~clear] = brown
    low = M.poly([(674, 1168), (724, 1150), (762, 1150), (752, 1118), (800, 1112), (862, 1112), (862, 1192), (803, 1196), (803, 1300), (752, 1322), (674, 1288)], 3); bg = M.comp(bg, M.layer(B, low)); s, c = M.surf(); c.set_source_rgb(*[float(v) / 255 for v in brown[::-1]]); [(c.move_to if i == 0 else c.line_to)(*q) for i, q in enumerate([(662, 1012), (700, 994), (794, 1000), (799, 1050), (796, 1104), (752, 1120), (724, 1150), (676, 1160), (664, 1100)])]; c.close_path(); c.fill(); c.move_to(799, 1046); c.line_to(797, 1106); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); bg = M.over(bg, s)
    held = np.maximum(zb, M.poly([(626, 990), (690, 948), (740, 935), (812, 935), (812, 1056), (800, 1108), (862, 1110), (862, 1192), (803, 1196), (803, 1300), (752, 1322), (668, 1288), (632, 1230), (632, 1150)], 3)); hold = M.comp(A, M.layer(B, held))
    cuff = P([(296, -20), (470, -20), (464, 62), (446, 68), (404, 55), (364, 68), (330, 99), (318, 92), (306, 60)], 1); return A, hold, bg, M.layer(B, mb), M.layer(A, cuff)
def d71(u, d):
    """his arm leaves the armrest and finds the pen blind; his eyes stay on Ruby; Don does not let go yet"""
    A, B, bg, arm, cuff = pen71(); t = d; G = 8
    if t < G - 2: im = A
    elif t < G: q = {-2: (-64, .84, -46, -20), -1: (-34, .94, -24, -8)}[t - G]; im = M.comp(M.comp(bg, arm, M.rot(785, 1050, *q)), cuff)
    else: im = B
    im = PO.eye(im, t); im = M.curl(im.copy(), 925, 906, 1.2);
    dw = ss((XX - 800) / 40) * ss((1240 - YY) / 60) * ss((YY - 770) / 30); im = M.bend(im, dw, 960, 1240, keys(t, (0, 3), (5, -3), (G, -3), (G + 1, 3), (G + 4, 0), (13, 4), (16, 4), (18, -2), (20, 0)), 0, keys(t, (0, 0), (G, 0), (G + 1, -10), (G + 3, 0)))
    im = roll(im, 210, 1440, 1.25, -2.1, deg=2); return im
if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for n, f, N in (("61", d61, N61), ("62", d62, N62), ("71", d71, 21), ("52", d52, 15), ("53", d53, 8)):
        for d in range(N): cv2.imwrite("%s/%s_%02d.png" % (o, n, d), cv2.resize(f(d / 15., d), (540, 960), interpolation=cv2.INTER_AREA))
