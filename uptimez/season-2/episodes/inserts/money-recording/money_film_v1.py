"""MONEY RECORDING, the draft film: 14.0 s = 7 bars at 120, 1080x1920, 30 fps, 15 drawings a second, a loop. Board v2; rigs, hands and faces through money_stills_v2.
  UPTIMEZ_CANON=... python3 money_film_v1.py draw <dir> [a:b]     drawings a..b-1 (0..209), with the bubble gate and the arm report in <dir>/log.jsonl
  UPTIMEZ_CANON=... python3 money_film_v1.py mix <dir> <out.mp4>  sound, limiter, encode"""
import json, math, os, subprocess, sys
import money_stills_v2 as M
from money_stills_v2 import S, SP, NOTV, TV, W, H, np, cv2, F, R, robot, don, TWO, ONE, RX, RF, ANT, DX, BAG, ball, lines, rays, px, bubble, green
import soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); TF, FPS, SR, N = 15, 30, 48000, 210
CUT = [("1", 0), ("3", 30), ("4", 45), ("5", 75), ("6", 105), ("7", 120), ("7b", 150), ("8", 173)]


def key(i, K):
    """K: [(drawing, value or tuple)], eased between the keys, held after the last"""
    if i <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if a <= i <= b: q = (i - a) / (b - a); q = q * q * (3 - 2 * q); return tuple(u + (v - u) * q for u, v in zip(x, y)) if isinstance(x, tuple) else x + (y - x) * q
    return K[-1][1]
def step(i, K): return [v for a, v in K if a <= i][-1]
def ENV(n):
    v, r = R.V[n]; h = r // TF; e = np.array([np.sqrt((v[k:k + h] ** 2).mean()) for k in range(0, len(v), h)]); return e / e.max()
E10 = ENV("10d_robot")
def loud(i): k = i - int(round(R.SAY["10d_robot"] * TF)); return float(E10[k]) if 0 <= k < len(E10) else 0.0
def shown(n, i, tail=.35): t = i / TF; return R.SAY[n] - .067 <= t < R.SAY[n] + len(R.V[n][0]) / R.V[n][1] + tail
def said(im, n, i, line, fix, tail=.35):
    if not shown(n, i, tail): return im
    q = [q for q in M.LOG if q[0] == "Don face"][-1]; cx, cy, r = (q[1] + q[3]) / 4, (q[2] + q[4]) / 4, (q[3] - q[1]) / 4; return bubble(im, line, (cx, cy + .90 * r), [(cx, cy, r)], fix=fix)


# ---- 1 and 2: the press, the release, "Any more?"
SQ = {0: .90, 1: .79, 2: .74, 3: .765, 4: .75, 5: .725, 6: .98, 7: 1.16, 8: 1.09, 9: .95, 10: .965, 11: 1.03, 12: 1.01, 13: .995, 14: 1.0}
def d12(i):
    sq = SQ.get(i, 1.0); y = ball(sq) + 4
    lean = key(i, [(0, .058), (2, .080), (5, .088), (6, .045), (7, -.018), (8, -.033), (9, -.031), (12, -.006), (15, -.020), (18, -.016), (22, .022), (25, .030), (29, .016)]); dsq = key(i, [(0, .995), (2, .982), (5, .975), (6, 1.0), (7, 1.022), (9, 1.004), (12, .992), (15, .992), (19, 1.003), (22, 1.005), (25, .997), (29, 1.001)])
    face = step(i, [(0, 96), (4, 81), (6, 98), (12, 96)]); eyes = "wide" if i in (0, 6, 7, 8, 9, 10) else "shut" if i < 6 else "blink" if i in (13, 14) else None; whip = {7: 10, 8: 5, 9: -8, 10: -3, 11: 4, 12: -1}.get(i, 0)
    if i <= 6: tip, ang, bend = (RX - 1, y), key(i, [(0, -.50), (2, -.40), (5, -.38), (6, -.62)]), 1
    else: tip = key(i, [(7, (222, 280)), (8, (221, 283)), (11, (229, 311)), (13, (231, 303)), (16, (229, 309)), (19, (235, 298)), (21, (236, 305)), (23, (238, 296)), (25, (239, 304)), (29, (237, 302))]); ang, bend = math.pi + key(i, [(7, -.10), (9, .02), (11, .30), (13, .08), (16, .26), (19, .04), (21, .16), (23, -.02), (25, .14), (29, .08)]), -1
    rs = sq if i < 15 else key(i, [(15, 1.0), (22, .985), (24, 1.025), (26, .99), (29, 1.0)]); rl = key(i, [(12, 0.), (20, 0.), (24, .035), (29, .020)]); look = (-1, key(i, [(14, 0.), (18, -.8), (29, -.8)]))
    im = SP.render(TWO, NOTV, [robot(sq=rs, eyes=eyes, whip=whip, lean=rl, look=look, turn=(key(i, [(5, 0.), (7, .55), (9, -.12), (12, 0.)]), key(i, [(5, 0.), (7, -.55), (9, .12), (12, 0.)]))), don(face, lean=lean, sq=dsq, tip=tip, ang=ang, bend=bend, say=R.lips("10a_don", i / TF), wink=i in (13, 14), turn=(key(i, [(0, .10), (5, .16), (8, -.02), (12, .05), (22, .10), (29, .06)]), 0))])
    if i in (2, 3): x, y_ = px((RX, ball(sq))); im = lines(im, rays(x, y_, 58 + 16 * (i - 2), 100 + 22 * (i - 2), -1.30, .10, 4))
    return said(im, "10a_don", i, "Any more?", (20, 508, 188, 560), .2)


# ---- 3: it looks the question up, and has something
def d3(i):
    j = i - 30; on = j >= 9
    look = key(j, [(0, (-1., 0.)), (2, (.9, -1.)), (4, (.9, -1.)), (6, (-.9, -1.)), (7, (-.9, -1.)), (8, (.2, -.6))]); sq = key(j, [(0, .97), (2, 1.02), (4, .99), (6, 1.015), (8, .955), (9, 1.05), (11, .985), (13, 1.004), (14, 1.0)]); rot = key(j, [(0, 0.), (2, .07), (4, .07), (6, -.07), (8, -.02), (9, 0.)]); whip = key(j, [(0, 0.), (2, -5.), (4, 3.), (6, 6.), (8, -4.), (9, 9.), (11, -5.), (14, 0.)])
    kw = dict(rec=(0.0, 200 + j, 15), dim=(1.5 if j == 9 else .45 if j == 10 else 1.18 if j == 11 else 1.0), pose="rest", turn=(key(j, [(9, .5), (11, -.08), (14, 0.)]), key(j, [(9, -.4), (11, .06), (14, 0.)]))) if on else dict(look=look, eyes="blink" if j == 5 else None, pose="count/rest", turn=(key(j, [(0, -.9), (2, .08), (4, 0.), (8, -.05)]), 0), glow=.9 if j in (2, 3, 6, 7) else 0)
    return SP.render(ONE, NOTV, [robot(sq=sq, head_rot=rot, whip=whip, lean=.3 * rot, **kw)])


def glitch(im, i):
    g = np.random.default_rng(i); y = 0; im = im.copy()
    while y < H: h = int(g.integers(24, 170)); im[y:y + h] = np.roll(im[y:y + h], int(g.integers(-90, 90)), axis=1); y += h
    return im
# ---- 4: CAM 06, E02's own footage from the lift to the landing; the brackets close on the bag
def d4(i):
    j = i - 45; im = M.cctv(j / TF, 100 + j, 15, (j // 6) % 2 == 0, {21: .05, 22: .10, 23: .05, 24: .02}.get(j, 0)); M.LOG.append(("bag", *M.BAGBOX))
    if j in (10, 19, 20, 26): im = np.roll(im, (6, -8, 5, 7)[(10, 19, 20, 26).index(j)], axis=1); im[:260] = np.roll(im[:260], 9, axis=1)          # the tape is not steady
    return glitch(im, i) if j < 2 or j == 14 else im


# ---- 5: he watches it as a picture
def d5(i):
    j = i - 75; t = i / TF; lean = key(j, [(0, .012), (3, .040), (6, .036), (9, .014), (13, -.034), (16, -.042), (20, -.028), (23, .022), (27, .044), (29, .040)]); sq = key(j, [(0, 1.0), (4, .997), (7, .994), (10, 1.005), (13, 1.004), (17, .999), (21, 1.0), (24, 1.005), (29, 1.0)]); talk = R.lips("10c_don", t)
    face = 96 if j < 5 else 99 if j < 22 else 96; wink = j in (1, 2, 22, 23)
    rq = key(j, [(0, 1.0), (10, 1.0), (11, .97), (13, 1.02), (15, 1.0), (20, 1.0), (22, .975), (24, 1.02), (27, 1.0)]); rl = key(j, [(0, 0.), (12, .02), (18, -.015), (24, -.035), (29, -.02)])
    im = SP.render(TWO, NOTV, [robot(rec=(j / TF, 300 + j, 15), at=(500, 975), sq=rq, lean=rl, whip=key(j, [(10, 0.), (12, 4.), (14, -2.), (17, 0.), (22, 4.), (25, -3.), (28, 0.)]), dim=1.0 + .10 * (j % 3 == 0)), don(face, x=DX + 4, lean=lean, sq=sq, say=talk, wink=wink, turn=(key(j, [(0, .02), (9, .06), (13, .20), (20, .12), (29, .04)]), key(j, [(0, -.02), (9, -.06), (13, -.20), (20, -.12), (29, -.04)])))])
    return said(im, "10c_don", i, "Great lighting.", (27, 509, 237, 561))


# ---- 6: its light falls on him; he approves
def d6(i):
    j = i - 105; f = (.42, .30, .46, .38, .50, .28, .44)[j % 7]
    L = don(96, x=DX + key(j, [(0, 0.), (14, 3.)]), lean=key(j, [(0, .020), (3, .034), (5, -.030), (7, -.040), (10, -.010), (14, .014)]), sq=key(j, [(0, .998), (3, .972), (5, 1.022), (7, .994), (10, 1.004), (14, 1.0)]), pose="thumb/rest" if j >= 3 else "rest", turn=(key(j, [(0, 0.), (2, .12), (3, .75), (5, -.14), (7, .05), (9, 0.), (11, -.07), (13, .02)]), key(j, [(0, 0.), (5, -.10), (9, 0.)])), wink=j in (8, 9, 10))
    return green(SP.render((180, 352, 4.5), TV, [L]), 1080, 900, 760, f)


# ---- 7: "Recipient: unknown.": its lamp and its body speak; the picture stands
def d7(i):
    j = i - 120; e = loud(i); say = R.SAY["10d_robot"]; up = 2 <= j < 27; C = (RX, 392, 3.95)
    sq = key(j, [(0, 1.0), (1, .950), (2, .998), (4, 1.006), (7, 1.0), (12, .995), (14, 1.006), (17, 1.0), (26, 1.0), (27, .955), (29, 1.008)]) + .003 * e; tl = key(j, [(2, -.50), (4, .14), (6, 0.), (9, .03), (12, -.28), (14, .16), (17, 0.), (21, .05), (24, 0.), (26, -.34)])
    im = SP.render(C, NOTV, [robot(rec=(1.6, 500 + j // 2, 15), pose="shrug" if up else "rest", sq=sq, lean=key(j, [(0, 0.), (4, -.040), (10, -.030), (14, .040), (21, .026), (27, 0.)]), glow=e, whip=5 * math.sin(j * 1.9) * min(1, e * 1.4) + key(j, [(26, 0.), (27, -6.), (29, 3.)]), turn=(tl, -tl) if up else (key(j, [(27, .30), (29, -.03)]),) * 1 + (key(j, [(27, -.30), (29, .03)]),), dim=1.0 + (.10 if j % 5 == 0 else -.12 if j % 7 == 3 else 0), dot=(j // 5) % 2 == 0, **BAG)])
    if not shown("10d_robot", i): return im
    hy = S.to540((RX, RF - 235 * .48), C); a = [q for q in (S.HEAD["antenna"],)][0]; return bubble(im, "Recipient: unknown.", (S.to540(a, C)[0], S.to540(a, C)[1]), [(hy[0], hy[1], 50 * .48 * 3.95)], "antenna", fix=(172, 180, 368, 258))
def d7b(i):                                                                                        # for the viewer only
    j = i - 150; C = (RX + 3, 385, 8.8); im = SP.render(C, NOTV, [robot(rec=(1.6, 560 + j, 15), dot=False, dim=1.0 + (.16, 0, -.10, .06, 0, -.16, .10, 0, .04)[j % 9], sq=1 + .004 * math.sin(j * .55), whip=1.2 * math.sin(j * .55), **BAG)])
    if (j // 6) % 2 == 1: return im
    s, c = F.surf(); c.set_source_rgb(.92, .97, .92)
    for x in (300, 340): c.rectangle(x, 560, 22, 72); c.fill()
    s.flush(); return F.over(im, s)


# ---- 8: his own forehead; then: another one. The robot sees the finger coming
def d8(i):
    j = i - 173; hand = j >= 16
    lean = key(j, [(0, -.010), (4, -.032), (9, .022), (13, .030), (15, .004), (18, -.022), (21, -.016), (25, .040), (29, .056), (31, .044), (36, .060)]); sq = key(j, [(0, .996), (4, 1.014), (8, .992), (12, 1.012), (15, .982), (19, 1.004), (24, 1.0), (28, 1.010), (31, 1.012), (36, .998)])
    rq = key(j, [(0, 1.0), (24, 1.0), (26, 1.02), (28, .94), (31, .905), (33, .915), (34, .905), (36, .92)])
    tip = key(j, [(16, (193, 444)), (18, (212, 424)), (20, (222, 398)), (22, (224, 372)), (24, (230, 361)), (26, (251, 343)), (28, (249, 346)), (30, (253, 341)), (33, (252, 340)), (36, (RX - 1, ball(.92) + 4))]); ang = key(j, [(16, .10), (18, -.15), (20, -.12), (22, -.08), (24, -.06), (26, -.55), (28, -.44), (30, -.60), (33, -.58), (36, -.52)])
    face = 98 if j < 14 else 96; pose = ("heart/rest" if j < 15 else "rest"); turn = (key(j, [(0, 0.), (5, -.05), (10, .05), (13, 0.), (15, .20), (17, .06), (36, .08)]), 0)
    off = j - 24
    if off < 0: kw = dict(rec=(1.6, 620 + j // 2, 15), dot=(j // 5) % 2 == 0, dim=1.0 + (.10 if j % 5 == 0 else -.10 if j % 7 == 3 else 0), **BAG)
    elif off == 0: kw = dict(rec=(1.6, 700, 15), dot=False, dim=.25, **BAG)
    else: kw = dict(eyes="blink" if off == 1 else "up" if off < 11 else "wide")
    rl = key(j, [(24, 0.), (28, .035), (33, .045), (36, .0)])
    return SP.render(TWO, NOTV, [robot(sq=rq, lean=rl, whip=key(j, [(24, 0.), (26, 5.), (29, -2.), (34, 0.)]), turn=(key(j, [(25, 0.), (29, .10), (36, 0.)]), key(j, [(25, 0.), (29, -.10), (36, 0.)])), **kw), don(face, lean=lean, sq=sq, tip=tip if hand else None, ang=ang, bend=1, pose=pose, wink=j in (6, 7, 14), turn=turn)])


FN = {"1": d12, "3": d3, "4": d4, "5": d5, "6": d6, "7": d7, "7b": d7b, "8": d8}
def draw(i): return FN[[n for n, a in CUT if a <= i][-1]](i)
def jaw(q, face):
    """the sleeve's nearest edge to his head's outline, in px at 1080 (negative: over the head)"""
    _, s, e, w, _d = q; cx, cy, r = (face[1] + face[3]) / 2, (face[2] + face[4]) / 2, (face[3] - face[1]) / 2; P = [np.array(a) + (np.array(b) - a) * k for a, b in ((s, e), (e, w)) for k in np.linspace(0, 1, 40)]; return min(math.dist(p, (cx, cy)) for p in P[12:]) - r - 10.75 * .6 * 6


# ---- sound
def sound():
    n_ = int(N / TF * SR); g = np.random.default_rng(7); fx, vo, hum = np.zeros(n_), np.zeros(n_), np.zeros(n_); tt = lambda d: np.arange(int(d * SR)) / SR; lp = lambda x, n: np.convolve(x, np.ones(n) / n, mode="same"); db = lambda x, v: x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (v / 20); d = lambda v: 10 ** (v / 20)
    def add(b, x, t, a=1.0): np.add.at(b, (int(t * SR) + np.arange(len(x))) % n_, x * a)          # a tail runs through the seam
    beep = lambda f, s: np.sin(2 * np.pi * f * tt(s)) * np.minimum(1, tt(s) / .005) * np.minimum(1, (s - tt(s)) / .02); thud = lambda f=70, s=.5: np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-tt(s) * 40))) / SR) * np.exp(-tt(s) * 9); wh = lambda s, v=-32: db(lp(g.standard_normal(int(s * SR)), 12) * np.sin(np.pi * tt(s) / s) ** 2, v)
    click = lambda: (lambda x: (g.standard_normal(len(x)) * np.exp(-x * 420) + .8 * np.sin(2 * np.pi * 2300 * x) * np.exp(-x * 190)))(tt(.05)); bell = lambda f=1568: sum(np.sin(2 * np.pi * f * m * tt(1.1)) * a * np.exp(-tt(1.1) * e) for m, a, e in ((1, 1, 4), (2.76, .35, 8), (5.4, .15, 14)))
    def boing(s=.62, f0=150, f1=330): x = tt(s); f = f0 + (f1 - f0) * (1 - np.exp(-x * 16)) + 85 * np.exp(-x * 4.2) * np.sin(2 * np.pi * 17 * x); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .45 * np.sin(2 * p) + .22 * np.sin(3 * p)) * np.exp(-x * 5.0) * np.minimum(1, x / .004)
    T = lambda i: i / TF
    add(fx, click(), T(1), .15); add(fx, thud(92, .22), T(1), .26); x = tt(.16); add(fx, db(np.sin(2 * np.pi * np.cumsum(420 - 1250 * x) / SR) * np.exp(-x * 9), -27), T(1))          # the button goes down, the spring with it
    add(fx, click(), T(6), .10); add(fx, boing(), T(6), .17); add(fx, wh(.22, -31), T(6))
    [add(fx, beep(f, .06), t, .045) for f, t in ((1175, 2.13), (1397, 2.21), (988, 2.40), (1318, 2.48))]; add(fx, wh(.16, -36), 2.0)
    nz = g.standard_normal(int(.16 * SR)); add(fx, nz, 2.6, .05); add(fx, nz[:int(.13 * SR)], 3.0, .05); add(fx, nz[:int(.07 * SR)], T(45 + 14), .04); add(fx, beep(1175, .07), 3.96, .05); add(fx, beep(1175, .07), 4.06, .05); add(fx, thud(62, .35), 3.62, .20)          # the bag lands
    add(fx, thud(62, .3), 5.62, .05); add(fx, wh(.2, -35), T(107)); add(fx, bell(), T(110), .055); add(fx, bell(2093), T(110) + .09, .035)
    add(fx, wh(.18, -34), T(121)); add(fx, beep(880, .10), 8.04, .05); add(fx, beep(660, .12), 10.0, .035); add(fx, wh(.2, -36), T(144)); [add(fx, beep(760, .035), T(150 + 12 * k), .012) for k in range(1, 2)]
    add(fx, wh(.42, -34), T(190)); add(fx, nz[:int(.06 * SR)], T(197), .03); add(fx, beep(1318, .07), T(198), .04); add(fx, beep(1760, .09), T(198) + .08, .04)
    t = np.arange(n_) / SR; on = lambda a, b, f=.04: np.clip((t - a) / f, 0, 1) * np.clip((b - t) / f, 0, 1); flick = 1 + .25 * np.sin(2 * np.pi * 7.3 * t) * np.sin(2 * np.pi * 1.7 * t); hz = (np.sin(2 * np.pi * 100 * t) + .5 * np.sin(2 * np.pi * 200 * t) + .25 * np.sin(2 * np.pi * 300 * t)) * flick; hiss = lp(g.standard_normal(n_), 5) - lp(g.standard_normal(n_), 40)
    hum = (hz * .020 + hiss * .010) * (on(2.6, 5.0) + .28 * on(5.0, 8.0) + .75 * on(8.0, 10.0) + 1.25 * on(10.0, 11.53) + .28 * on(11.53, T(197)))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", R.THEME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout; m = np.frombuffer(raw, np.float32).astype(float); q = m[int(11 * SR):int(22 * SR)]; m = m / np.sqrt((q ** 2).mean()); I = np.arange(n_); I = np.where(t > 11, I - n_, I) + 14 * SR; I = np.minimum(I, len(m) - 1)          # one unbroken stretch of the theme runs through the seam
    duck = np.ones(n_); fd = np.ones(n_)
    for n, t0 in ((k, R.SAY[k]) for k in ("10a_don", "10c_don", "10d_robot")):
        v, r = R.V[n]; v = np.interp(np.arange(int(len(v) * SR / r)) / SR, np.arange(len(v)) / r, v); v[-int(.012 * SR):] *= np.linspace(1, 0, int(.012 * SR)); v = db(v, -20); v = db(.34 * np.tanh(v / .34), -20); add(vo, db(.34 * np.tanh(v / .34), -20), t0)          # the take's own spikes rounded off, so that the limiter leaves the words alone
        a, b = int((t0 - .06) * SR), int((t0 + len(v) / SR + .1) * SR); duck[a:b] = d(-7); fd[a:b] = .5
    full = np.maximum(on(-1, 2.6), np.maximum(on(5.0, 8.0), .8 * on(11.53, 15, .5))); full = full + np.where(t > 13, .2 * np.clip(t - 13, 0, 1), 0)
    return vo + m[I] * d(-26) * full * lp(duck, 2400) + (fx + hum) * np.convolve(np.r_[fd[-600:], fd, fd[:600]], np.ones(1200) / 1200, "same")[600:-600] + db(lp(g.standard_normal(n_), 30), -56)


def mix(dr, out):
    w = dr + "/mix.wav"; sf.write(w, sound().astype(np.float32), SR, subtype="FLOAT"); n = int(N / TF * SR); gain = float(os.environ.get("GAIN", "1.0"))
    j = subprocess.run(["ffmpeg", "-hide_banner", "-stream_loop", "2", "-i", w, "-af", "loudnorm=I=-15:TP=-1.7:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex("{"):]); print("raw", j["input_i"], j["input_tp"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "2", "-i", w, "-af", "volume=%.2fdB,alimiter=limit=0.70:level=disabled:attack=3:release=60" % (-14.8 - float(j["input_i"]) + gain), "-c:a", "pcm_f32le", dr + "/x3.wav"], check=True); x = sf.read(dr + "/x3.wav")[0]; sf.write(dr + "/lim.wav", x[n:2 * n].astype(np.float32), SR, subtype="FLOAT")
    subprocess.run(["nice", "ffmpeg", "-v", "error", "-y", "-framerate", str(TF), "-i", dr + "/%04d.png", "-i", dr + "/lim.wav", "-r", str(FPS), "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-frames:v", "420", "-t", "14", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    dr = sys.argv[2]; os.makedirs(dr, exist_ok=True)
    if sys.argv[1] == "mix": mix(dr, sys.argv[3]); sys.exit()
    L = sys.argv[3].split(",") if len(sys.argv) > 3 else ["0:%d" % N]
    for r in L:
        a, b, st = (list(map(int, r.split(":"))) + [1])[:3] if ":" in r else (int(r), int(r) + 1, 1)
        for i in range(a, b, st):
            M.LOG.clear(); M.GATE.clear(); im = draw(i); cv2.imwrite("%s/%04d.png" % (dr, i), im, [cv2.IMWRITE_PNG_COMPRESSION, 1]); o = dict(i=i, gate=[(g[0], g[2], g[3]) for g in M.GATE]); f = [q for q in M.LOG if q[0] == "Don face"]; arm = [q for q in M.LOG if q[0] == "arm"]
            if arm: o["jaw"] = round(jaw(arm[0], f[-1])); o["reach"] = round(arm[0][4], 2); o["bones"] = [round(math.dist(arm[0][1], arm[0][2]) / 6, 1), round(math.dist(arm[0][2], arm[0][3]) / 6, 1)]
            o["zones"] = [(q[0], z) for q in M.LOG if q[0] in ("Don face", "MENTIONED", "robot screen", "bag", "bubble", "fingertip") for z in [M.zones(q)] if z]
            open(dr + "/log.jsonl", "a").write(json.dumps(o) + "\n")
