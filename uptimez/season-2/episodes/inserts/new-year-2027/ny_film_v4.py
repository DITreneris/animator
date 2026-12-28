"""New Year 2027, "Stuck at 99.9%": silent motion draft v4 (the pressed side flattens a little) (Don under the hits: 32 phases by Tomas with a round head, don_round_gemini/; his flattened set is out), 9.3 s, one take, loops (frame 0 = the hit). Drawings: ny_stills_v3.py (approved 28 Dec), unchanged.
Two layouts of the stills are tweened by u: 0 = still 1 (close), 1 = still 2 (Pam holds him).   python3 ny_film_v1.py <out dir> [first last step]   -> 540x960 PNG frames, 30 fps"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); AV = sys.argv[1:]; sys.argv = ["x", "1", "/dev/null"]
import ny_stills_v3 as S, cairo, cv2, numpy as np, kit, pam_mf as pm
GA, DS, R0 = S.GA, S.DS, S.DS.HEAD_R; FPS, T = 30, 9.3; NF = round(T * FPS)
L = lambda a, b, q: a + (b - a) * q
def ss(t, a, b): q = min(1, max(0, (t - a) / (b - a))); return q * q * (3 - 2 * q)
def snap(t, a, b): q = min(1, max(0, (t - a) / (b - a))); return 1 - (1 - q) ** 3
def back(t, a, b, k=1.9): q = min(1, max(0, (t - a) / (b - a))) - 1; return 1 + (k + 1) * q ** 3 + k * q * q
HITS = ((0., .55), (.85, .78), (1.70, 1.)); GRAB, YANK, DOWN, FILL = 3.40, 3.72, 4.0, 3.93; DIP, UP, IN, REL = 7.30, 7.50, 8.05, 8.22


def push(t):
    """how hard the bar presses: a hit, a spring, a level that stays"""
    if t >= YANK or t < 0: return 0
    p = 0
    for i, (a, s) in enumerate(HITS):
        q = t - a
        if q < 0: continue
        nx = HITS[i + 1][0] if i < 2 else 99; lv = (.18, .34, .62)[i]; p = lv * s + (s - lv * s) * math.exp(-6 * q) * math.cos(17 * q)
        if q > .18 and nx - t < .17: p -= (.62, .85)[i] * ss(t, nx - .20, nx - .05)                        # draws back before the next one
        if i == 2: p += .07 * math.sin(t * 46) * ss(t, 2.0, 2.4)                                  # it presses and trembles
    return p


def legs(lift):
    """her own legs (pam_mf's), one foot off the floor at a time: the walk"""
    px = pm.px
    def f(k, seed, stance=1.0):
        c = k.c
        for i, sx in enumerate((-15, 15)):
            u = lift[i]; o = 1 if i else -1; kx, ky = sx + o * u * .22, (px.HEM - 12) / 2
            kit.cut(k, [(sx - 11, px.HEM - 6), (sx + 11, px.HEM - 6), (kx + 10.5, ky - u * .4), (sx + 10, -12 - u), (sx - 10, -12 - u), (kx - 10.5, ky - u * .4)], px.TROUSERS, shadow=False, lw=1.8)
            c.set_source_rgb(*px.TROUSERS_DARK); c.set_line_width(1.6); c.move_to(sx, px.HEM + 6); c.line_to(kx, ky); c.line_to(sx, -16 - u); c.stroke()
            kit.ellipse(k, sx + o * 3, -6 - u, 15, 8, px.TRAINER, seed + 70 + sx, lw=2); c.set_source_rgb(.55, .58, .64); c.set_line_width(1.6); c.move_to(sx + o * 3 - 12, -2 - u); c.line_to(sx + o * 3 + 12, -2 - u); c.stroke()
    return f


def pam(k, x, f, s, look, walk):
    """walk: None or the step phase (1 = one step); armless body as in still 2, no badge"""
    g, lg = pm.brand.GREEN, pm.px._legs; pm.brand.GREEN = pm.PURPLE; bob = 0
    if walk is not None:
        a = math.sin(math.pi * walk); up = max(0, a) * 15, max(0, -a) * 15; bob = abs(a) * 4; pm.px._legs = legs((up[0] - bob, up[1] - bob))
    f -= bob * s
    try:
        with GA.armless(): GA.pam_rig(k, x, f, s, "stare", look)
    finally: pm.brand.GREEN, pm.px._legs = g, lg
    c = k.c; c.save(); c.translate(x + 21 * s, f - 149 * s); c.arc(0, 0, 12.4 * s, 0, 7); c.restore(); c.set_source_rgb(*pm.PURPLE); c.fill(); return f


def bar(c, x1, ph):
    TY, TH, a = S.TY, S.TH, 74; y, h = TY + 7, TH - 14; c.save(); S.rr(c, -40, y, x1 + 40, h, 13); c.set_source_rgb(*S.GOLD); c.fill_preserve(); c.clip()
    c.set_source_rgb(*S.GOLD_L); c.rectangle(-40, y + 8, x1 + 26, 13); c.fill(); c.set_source_rgb(*S.GOLD_D); c.rectangle(-40, y + h - 19, x1 + 60, 19); c.fill(); c.set_source_rgba(1, 1, 1, .20)
    for q in range(-3, 9): z = (q + ph % 1) * a; c.new_path(); c.move_to(z, y + h); c.line_to(z + 30, y + h); c.line_to(z + 82, y); c.line_to(z + 52, y); c.fill()
    c.restore(); S.rr(c, -40, y, x1 + 40, h, 13); S.ink(c)


def word(c, t, x, y, size, col, z, *a, **q):
    c.save(); c.translate(x, y - size * .35); c.scale(z, z); S.text(c, t, 0, size * .35, size, col, *a, **q); c.restore()


ROOM, DON = {}, {}
def room(u):
    q = round(u * 14)
    if q not in ROOM: ROOM[q] = S.arr(S.room((285, 318, L(1.78, 1.62, q / 14)))).copy()
    return ROOM[q].copy()
def don(s, step, q, no):
    """his layer drawn about a fixed place (270, 800): the head q radii deep into the bar"""
    key = (round(s, 3), step, round(q, 2), no)
    if key not in DON:
        A, c, k = S.layer(); hx, hy = S.don(k, 270, 800, s, "rest", None, step=step); S.squash(c, hx, hy, s, hx - R0 * s * key[2], no); A.flush(); DON.clear() if len(DON) > 60 else None; DON[key] = (A, hx - 270, hy - 800)
    return DON[key]


HP = {}
def phase(n):
    """his phase n keyed off the green: (picture, left edge of the head in 540 units)"""
    if n not in HP:
        a = cv2.imread(os.path.join(HERE, "don_round_gemini", "Don_%02d.png" % n))[..., :3].astype(np.float32); g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255)
        z = g[770:850, 640:765]; z[a[770:850, 640:765, 0] > 45] = 0; g[g < 14] = 0; q = 1 - g / 255
        o = np.ascontiguousarray(np.dstack([np.clip(a[..., 0], 0, 255 * q), np.clip(a[..., 1] - 255 * (1 - q), 0, 255 * q), np.clip(a[..., 2], 0, 255 * q), 255 * q]).astype(np.uint8))
        HP[n] = (cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920), o, np.where((q[560:640] > .5).any(axis=0))[0][0] / 2 + 1)
    return HP[n]
FP = {}
def flat(key, o, edge, a):
    """the pressed side of the head, flat by a px (1080 units): each row between the edge and the eye is squeezed, the face is not touched"""
    a = int(round(a))
    if a < 1: return cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920), edge
    if (key, a) not in FP:
        q, x0 = o.copy(), int(edge * 2 - 2); E = x0 + a; C = x0 + 118; X = np.arange(E, C, dtype=np.float32)
        for y in range(432, 694):
            z = np.where(o[y, x0 - 6:C, 3] > 90)[0]
            if not len(z) or x0 - 6 + z[0] >= E: continue
            l = x0 - 6 + z[0]; sx = l + (X - E) * (C - l) / (C - E); i = np.floor(sx).astype(int); f = (sx - i)[:, None]; q[y, E:C] = o[y, i] * (1 - f) + o[y, i + 1] * f; q[y, x0 - 12:E] = 0
        FP[key, a] = (cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, 1080, 1920), q)
    return FP[key, a][0], edge + a / 2
def press_px(t):
    """deeper with every hit; a part of it stays; back on the chair the head slowly rounds again"""
    if t >= IN: return 24 * (1 - ss(t, IN + .1, IN + .75))
    i = max(j for j, (h, _) in enumerate(HITS) if t >= h); q = t - HITS[i][0]; stay = (0, 6, 13, 24)
    return stay[i + 1] + ((20, 28, 40)[i] - stay[i + 1]) * math.exp(-5 * q)
RD = {}
def round_don(no):
    """the same Don from our own rig (the work frame of his phases), with another face"""
    if no not in RD: A, c, k = S.layer(); S.don(k, 370, 287 + (664 - 296.7) / 1.3 * 1.5, 1.5, "rest", no, step="down"); A.flush(); RD[no] = A
    return RD[no]
CP = {}
def curl(n):
    """his PamDon n: only Don is taken (x > 452); Pam and her fist are ours, in the same place"""
    if n not in CP:
        a = cv2.imread(os.path.join(HERE, "don_curl_gemini", "PamDon_%02d.png" % n))[..., :3].astype(np.float32); g = np.clip(a[..., 1] - np.maximum(a[..., 0], a[..., 2]), 0, 255); g[g < 26] = 0; q = 1 - g / 255
        q[:, :452] = 0; q[:1200, :466] = 0; m, lab, st, _ = cv2.connectedComponentsWithStats((q > .3).astype(np.uint8), connectivity=8)
        for i in range(1, m):
            if st[i, 4] < 1500: q[lab == i] = 0
        q = np.clip(cv2.GaussianBlur(cv2.erode(q, np.ones((5, 5), np.uint8)), (0, 0), 1.6) * 1.6 - .3, 0, 1)      # his cut is jagged and its line thicker than ours
        o = np.ascontiguousarray(np.dstack([np.clip(a[..., 0], 0, 255) * q, np.clip(np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 26) * q, 0, 255), a[..., 2] * q, 255 * q]).astype(np.uint8))
        CP[n] = (cairo.ImageSurface.create_for_data(o, cairo.FORMAT_ARGB32, 1080, 1920), o)
    return CP[n][0]
CT0 = 3.87; CURL = [5, 9, 12, 14, 16, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2]
# frames of the film (30 a second) per phase; each hit throws him further
SEQ = ((0, ((5, 2), (6, 6), (5, 4), (1, 3), (2, 3), (3, 3), (4, 9))), (.85, ((5, 1), (6, 2), (7, 3), (8, 5), (7, 3), (6, 2), (5, 2), (1, 1), (2, 2), (3, 2), (4, 9))),
       (1.70, tuple((n, 1 if n < 8 else 2) for n in range(5, 33))), (9.02, ((1, 2), (2, 2), (3, 2), (4, 9))))
def which(t):
    a, row = [q for q in SEQ if t >= q[0] - 1e-6][-1]; m = round((t - a) * FPS)
    for no, d in row:
        if m < d: return no
        m -= d
    return (32, 31)[m // 4 % 2]                                                                  # pressed and trembling while Pam looks
G = np.random.default_rng(27); COL = ((.84, .16, .15), (.98, .75, .16), (.169, .714, .459), (1, .98, .92), (.40, .27, .58))
FL = [dict(t=FILL + (G.uniform(0, .5) if i < 60 else G.uniform(.4, 1.95)), x=G.uniform(4, 536), v=G.uniform(290, 370), a=G.uniform(0, 6), w=G.uniform(-4, 4), s=G.uniform(4, 9), z=G.uniform(.8, 1.25), p=G.uniform(0, 6), c=COL[i % 5]) for i in range(110)]
def flakes(c, t, front):
    for i, q in enumerate(FL):
        d = t - q["t"]
        if d < 0: continue
        side = i % 4 == 0; x = (q["x"] % 52 if i % 8 else 440 + q["x"] % 92) if side else q["x"]
        if side != front: continue
        y = -14 + q["v"] * d + (90 * (1 - math.exp(-5 * d)) if i < 60 else 0); x += q["s"] * math.sin(3 * d + q["p"])
        if y < 985: S.flake(c, x, y, q["a"] + q["w"] * d, q["c"], q["z"], .35 + .65 * abs(math.cos(4 * d + q["p"])))


def frame(n):
    t = n / FPS; u = snap(t, YANK, DOWN + .05) - ss(t, UP + .1, IN); e = back(t, YANK, DOWN, 1.3) if t < DIP else 1 - ss(t, UP, IN); held = YANK <= t < IN
    S.TY, S.TH = 200, L(172, 140, u); s = L(1.5, 1.3, u); R = R0 * s; P = push(t)
    img = room(u); base = cairo.ImageSurface.create_for_data(img, cairo.FORMAT_RGB24, S.W, S.H); c = cairo.Context(base); c.scale(2, 2); k = kit.Ctx(c, 0)
    # Pam's place, her fist
    go = ss(t, 2.05, 2.95); out = ss(t, REL + .12, 9.12); px = L(-100, 205, go) - 65 * snap(t, YANK, DOWN) + 65 * ss(t, UP, IN) - 320 * out; ps = L(1.42, 1.3, u); pf = L(850, 856, u); seen = -95 < px
    walk = go * 3 if 0 < go < 1 else (out * 3 if 0 < out < 1 else None); arm = back(t, GRAB, GRAB + .2, 1.2) * (1 - ss(t, REL, REL + .16)); dip = 16 * math.sin(math.pi * min(1, max(0, (t - DIP) / .24)))
    turn = S.TURN * arm + .035 * dip / 16 * 3; fx, fy = px + S.FIST[0] * ps / 1.3, pf + S.FIST[1] * ps / 1.3 + dip
    # Don's place
    hit = next((t - a for a, _ in reversed(HITS) if t >= a), 9); rock = .045 * math.exp(-3.2 * hit) * math.sin(15 * hit + .6) * (t < YANK) + .012 * math.sin(t * 46) * ss(t, 2.0, 2.4) * (t < YANK)
    relief = IN <= t; lx = 0 if not relief else -5 * math.exp(-7 * (t - IN)) * math.cos(20 * (t - IN))
    dx, df = L(370, 300, e), L(710.8, 826, e) + dip; q = L(.81, .74, min(1, max(0, e))) - .20 * P if not relief else .86
    if t < YANK and P < 0: q = .84
    no = 61 if t < YANK else (57 if t < DIP + .1 else 45)
    if any(a <= t < b for a, b in ((6.30, 6.62), (6.80, 6.90))): no = 103
    if relief: no = 103 if t < IN + .20 else (45 if t < 9.12 else 61)
    ci = round((t - CT0) * FPS); cu = CURL[ci] if 0 <= ci < len(CURL) else 0
    A, hx, hy = don(s, "pass" if held else "down", q, no); shear = 15 * max(P, -.2) + 106 * rock + lx; hang = 0 if not held else S.TILT * max(0, min(1, e)) + (.17 * math.exp(-2.2 * (t - CT0 - 1.3)) * -.45 * math.sin(6.2 * (t - CT0 - 1.3)) if CT0 + 1.3 < t else 0) + .05 * math.sin(math.pi * ss(t, YANK, DOWN))
    edge = dx + hx - R * q + shear
    look = t < YANK or t >= 9.02
    if look: PH = phase(which(t)); pic, edge = flat(which(t), PH[1], PH[2], press_px(t)); edge += (1.5 * math.sin(t * 46) * ss(t, 2.0, 2.4) if t < YANK else 0)
    elif relief: pic, edge = flat('r%d' % no, S.arr(round_don(no)).copy(), phase(1)[2], press_px(t))
    # the bar
    full = S.TX1 - 12; inn = t >= UP and e < .62
    if t < YANK: x1 = edge - (max(0, -P) * 62)
    elif t < UP: x1 = L(edge if t < FILL else dx + 5, full, 0) if t < FILL else L(309, full, back(t, FILL, FILL + .16, 1.6)); x1 = 309 if t < FILL else min(full + 5, x1)
    else:
        x1 = full if not inn else min(full, edge)
        if relief: x1 = L(edge, edge - 40, snap(t, IN, IN + .22)) if t < 9.0 else L(edge - 40, phase(5)[2] + 10, ((t - 9.0) / .3) ** 2.4)
    done = FILL <= t and not inn; pop = 1 + .30 * math.exp(-7 * (t - FILL)) * math.cos(16 * (t - FILL)) if done else 1; jolt = -3 * P if t < YANK else 0
    flakes(c, t, False)                                                               # behind the words and the bar
    if done: word(c, "HAPPY NEW YEAR", 252, 172, 47, (.122, .165, .267), 1 + (pop - 1) * .35, track_=.025, word=.22)
    else: word(c, "2027 LOADING", 206, 174, 53, (.122, .165, .267), 1, track_=.015, word=.10)
    S.track(c); bar(c, x1, t / T * 14)
    if done: word(c, "2027", 212, 303, 112, S.INK, pop, (1, .97, .88), 12)
    else: tx = min(164, x1 / 2 + 4); fit = min(1, (x1 - 6) / 254); word(c, "99.9%", tx + (1.5 * math.sin(t * 46) if 2.0 < t < YANK else 0), 200 + S.TH / 2 + 30, 86, S.INK, fit * (1 + .05 * max(0, P) * math.exp(-5 * hit)), (1, .97, .88), 11, track_=.01)
    # the chair: under him, knocked over, kicked up again by his shoe
    fl = 817.3
    if t < YANK or t >= IN: cx, cy, cr, cs, st = 370, fl, rock * 1.0, 1.5, "tilt"
    elif t < UP - .06: z = min(1, (t - YANK) / .42); b = max(0, min(1, (t - YANK - .42) / .2)); cx, cy, cr, cs, st = L(370, 526, 1 - (1 - z) ** 2), L(fl, 834, z) - 46 * math.sin(math.pi * z) - 9 * math.sin(math.pi * b), -1.5 * z ** 1.4 + .07 * math.sin(math.pi * b), s, "neutral" if z > .1 else "tilt"
    else: z = min(1, (t - UP + .06) / .44); cx, cy, cr, cs, st = L(526, 370, z), L(834, fl, z) - 110 * math.sin(math.pi * z), -1.5 * (1 - z) - 0 * z, s, "neutral" if z < .9 else "tilt"
    air = max(0, 1 - (L(fl, 834, u) - cy) / 200)
    S.soft(c, cx - (86 if abs(cr) > 1 else 0), L(fl + 2, 864, min(1, abs(cr) / 1.5)), 78 + 26 * min(1, abs(cr)), .19 * air); S.chair(k, cx, cy, cs, st, cr)
    if held: S.soft(c, dx - 26 * e, L(fl + 6, 864, max(0, min(1, e))), 62, .26 * max(0, min(1, e)))
    def lady():
        if not seen: return pf
        S.SP.R.contact(k, px, pf, 58); by = pam(k, px, pf, ps, (.6, -1) if t < 3.0 else ((1, -.55) if t < 4.35 else ((.1, -.95) if t < 4.95 else ((0, .05) if t < 7.1 else ((1, -.4) if t < REL + .1 else (-.8, 0))))), walk); GA.lay(k, "pam", "rest/none", px, by, ps, (.10 * math.sin(math.pi * walk) if walk is not None else 0, 0)); return by
    by = pf if t < YANK else lady()                                                    # under the hits she stands in front of his arms
    # Don
    if cu: c.save(); c.translate(px, pf); c.scale(ps / 1.3, ps / 1.3); c.translate(-140, -856); c.scale(.5, .5); c.set_source_surface(curl(cu), 0, 0); c.paint(); c.restore()
    c.save()
    if held: c.translate(fx, fy); c.rotate(hang); c.translate(-fx, -fy)
    c.save(); c.translate(dx, df)
    if not held: H = -(hy + 0); c.transform(cairo.Matrix(1, 0, -shear / H, 1, 0, 0))
    if t >= YANK and not relief and not cu: c.translate(-270, -800); c.scale(.5, .5); c.set_source_surface(A, 0, 0); c.paint()
    c.restore()
    if relief and not look: c.save(); c.scale(.5, .5); c.set_source_surface(pic, 0, 0); c.paint(); c.restore()
    if look: c.save(); j_ = 1.5 * math.sin(t * 46) * ss(t, 2.0, 2.4) * (t < YANK); c.transform(cairo.Matrix(1, 0, -j_ / 420, 1, j_ / 420 * 710, 0)); c.scale(.5, .5); c.set_source_surface(pic, 0, 0); c.paint(); c.restore()
    if t < YANK: by = lady()
    if held and e > .55 and not cu:                                                               # still 2's collar, stretched into her fist
        ax, ay, bx, by_ = dx - 45 * s, df - 226 * s, dx - 14 * s, df - 238 * s
        c.new_path(); c.move_to(ax - 2, ay + 8); c.curve_to(ax, ay - 14, fx - 12, fy + 14, fx - 10, fy - 19); c.line_to(fx + 13, fy - 21); c.curve_to(fx + 26, fy - 14, bx - 16, by_ - 12, bx, by_); c.line_to(bx + 2, by_ + 46); c.curve_to(bx - 10, by_ + 40, ax + 8, ay + 34, ax + 2, ay + 42); c.close_path(); c.set_source_rgb(.137, .20, .33); c.fill_preserve(); c.save(); c.clip_preserve(); S.ink(c, 5.4); c.restore(); c.new_path()
        for a, v in ((ax + 9, ay + 20), (ax + 20, ay + 26), (bx - 7, by_ + 24)): c.new_path(); c.move_to(fx + 1, fy + 14); c.curve_to(fx + 1, fy + 24, a, v - 16, a, v); c.set_line_cap(1); S.ink(c, 2)
    hxx, hyy = dx + hx, df + hy; LAND = 5.95
    if 4.9 <= t < UP + .08:
        z = min(1, (t - 4.9) / (LAND - 4.9)); S.flake(c, hxx + 4 + 34 * math.sin(7.5 * z) * (1 - z), L(-20, hyy - R * 1.13, z), .10 + 5 * (1 - z), COL[0], 1.2, .4 + .6 * abs(math.cos(9 * (1 - z))))
    c.restore()
    if UP + .08 <= t < UP + .9: z = t - UP - .08; S.flake(c, hxx + 4 + 120 * z, hyy - R * 1.13 - 230 * z + 900 * z * z, 9 * z, COL[0], 1.2)
    if t < YANK:
        z = (t % .85) / .85
        if False: S.drop(c, hxx + shear + R * (.30 + .10 * z), hyy - R * (1.0 - .42 * z), 1.25 * min(1, (z - .12) * 6))
        if hit < .45 or t > 2.0: j = 1 if int(t * 12) % 2 else -1; S.shake(c, 292 + j * 2, 655, -1, 1.1); S.shake(c, 454 + j * 2, 655, 1, 1.1)
        if hit < .14:                                                                  # impact lines off the cheek
            for a in (-2.25, -1.85, 2.0, 2.4): r = 74 + hit * 260; ex, ey = edge + 4, 286; c.new_path(); c.move_to(ex + r * math.cos(a), ey + r * math.sin(a)); c.line_to(ex + (r + 20) * math.cos(a), ey + (r + 20) * math.sin(a)); c.set_line_cap(1); S.ink(c, 4)
    if seen: GA.lay(k, "pam", "none/grip" if arm > .06 else "none/rest", px, by + dip, ps, (0, turn if arm > .06 else (-.10 * math.sin(math.pi * walk) if walk is not None else 0)))
    flakes(c, t, True); base.flush(); a = img[..., :3]
    j = 5 * max(0, 1 - hit / .16) * (t < YANK) * dict(HITS).get(t - hit, .5) + (5 * max(0, 1 - (t - FILL) / .16) if t >= FILL else 0)
    if j > .2: a = cv2.warpAffine(a, np.float32([[1, 0, 2 * j * (1 if n % 2 == 0 else -1)], [0, 1, j]]), (S.W, S.H), borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(a, (540, 960), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    a, b, st = (int(AV[1]), int(AV[2]), int(AV[3])) if len(AV) > 3 else (0, NF, 1)
    for n in range(a, b, st): cv2.imwrite(os.path.join(AV[0], "%04d.png" % n), frame(n))
