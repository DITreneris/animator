"""Word of Mouth "A star for you", rough cut v2 (Tomas, 24 Dec 07:36: "Tinka" on board v5). The final ad (v8); the call in two equal halves, both of them alive; the ad run fast with its jokes at normal speed;
the cut face falls; the loop goes through the screen. Voices as in v1. No credits.
    RW=/tmp/rw python3 wom_star_ad_seq.py; RW=/tmp/rw E02_CUT=... python3 wom_star_cut_v2.py [out.mp4 | sheet | sound]"""
import os, sys, json, math, subprocess
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import cv2, numpy as np, soundfile as sf, wom_star_board_v5 as K
S, C, A, BD, cutout = K.S, K.C, K.A, K.BD, K.cutout; W, HH, FPS, SR, INK = 1080, 1920, 30, 48000, A.INK; e3, sg, LIPS, LN, ln, VO = S.e3, S.sg, S.LIPS, S.LN, S.ln, S.VO.L
SQ = "/tmp/rw/star_seq"; J = json.load(open(SQ + "/seq.json")); SEQ, AT, SAY = J["seq"], J["T"], J["SAY"]; IX = {}; [IX.setdefault(p, []).append(i) for i, (p, f, q) in enumerate(SEQ)]; pic = lambda p, g: cv2.imread("%s/%03d.jpg" % (SQ, IX[p][g]))

# ---- the times
CALL = [("star", .36), ("who", .10), ("see", .14), ("favor", .14), ("obv", .24), ("air", .36)]                # the silence before each line
T, N = {}, 0; L0 = {}
def put(n, d):
    global N
    T[n] = (N, d); N += d


put("ad1", len(IX["ad1"])); put("cut", 27); put("jog", 30); put("look", 19); t = N
for k, p in CALL:
    t += round(p * FPS); L0[k] = t; t += round(ln(k) * FPS)
put("call", t + 9 - N); put("play", 19); put("run", len(IX["run"])); put("vote", len(IX["vote"])); put("pls", len(IX["pls"])); put("btn", 36); put("smile", 19); put("thru", 27)
RUBY = round(.52 * FPS)                                             # "Ruby." | "I have a star for you."
ring = lambda t, hz=1.7, tau=.38: math.exp(-t / tau) * math.sin(2 * math.pi * hz * t) if t > 0 else 0.


# ---- the call
YY, XX = np.mgrid[0:1920, 0:1080].astype(np.float32); BL, BX = C.ART["base_blink"], C.ART["base_X"]; EYE = cv2.GaussianBlur(cv2.dilate((np.abs(BL.astype(int) - BX).max(2) > 12).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 1.2)[..., None]; EYE[:260] = 0; EYE[470:] = 0
LIPB = (K.LIP * (1 - EYE) + BL * EYE).astype(np.uint8); LM = np.exp(-((XX - 520) / 120) ** 2 - ((YY - 590) / 110) ** 2)


def paints(g, blink):
    """she draws the lipstick along her lips and back: the hand, the tool and the lip under it move together."""
    im = LIPB if blink else K.LIP; a = 15 * math.sin(g / 30 * 2 * math.pi * 1.15); return cv2.remap(im, XX - a * LM, YY - .22 * abs(a) * LM, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


ZV = 680; _v = {}
def vale(m, shut, deg, smirk=0):
    k = (m, shut, deg, smirk)
    if k not in _v:
        b = S.wrist(deg)
        if smirk:
            b = C.PH.patch(b, C.SMIRK[smirk], (440, 384, 592, 466)); b = C.PH.patch(b, C.PH.src["shut"], C.PH.EYES) if shut else b; _v[k] = C.crop(C.sit(b, C.PH.hand, C.PH.T, x=300), 305 - 514 * ZV / 1080, 1026 - 550 * ZV / 1080, ZV)
        else:
            C.PH.body = b; C.cache.clear(); _v[k] = C.vale_close(m, shut, 0, ZV); C.PH.body = S.PHB
    return _v[k]


def loud(l, f):
    i = int((f - L0[l]) / FPS * SR); x = LN[l][max(0, i - 800):i + 1600]; return min(1., float(np.sqrt((x ** 2).mean())) / .16) if len(x) else 0.


def on(l, f, tail=5):
    return L0[l] - 1 <= f < L0[l] + round(ln(l) * FPS) + tail


def shape(l, f):
    t = (f - L0[l]) / FPS; return next((c for a, b, c in LIPS[l] if a <= t < b), "")


RSAY = ("who", "favor", "air"); VSAY = ("star", "see", "obv"); RBL = [L0["who"] - 3, L0["see"] + 9, L0["favor"] + round(ln("favor") * FPS) + 3, L0["air"] - 5]; VBL = [L0["star"] - 8, L0["who"] + 7, L0["see"] + 3, L0["favor"] + 13, L0["air"] + 6]; LAMP = L0["air"] - 7
def call(f):
    t0, d = T["call"]; g = f - t0; end = t0 + d
    # Ruby: she paints while he talks; for her own lines the hand is down
    who = next((l for l in RSAY if on(l, f, 4)), None); down = any(L0[l] - 5 <= f < L0[l] + round(ln(l) * FPS) + 7 for l in RSAY); bl = any(q <= f < q + 3 for q in RBL); lit = f >= LAMP and f not in (LAMP + 2, LAMP + 3)
    deg = 4 * e3((f - L0["who"] + 4) / 6.) - 8 * e3((f - L0["favor"] + 4) / 7.) + 4 * e3((f - LAMP) / 5.) + 1.2 * math.sin(g / 30 * 2.1)
    if not down:
        r = paints(g, bl)
    else:
        c = shape(who, f) if who else ""; show = f >= LAMP + 5 or (L0["favor"] <= f < L0["see"] + 999 and f < L0["favor"] + 40); r = BL if bl else None; r = C.ruby("base_blink" if bl else ("onair_" if show else "base_") + (c or "X"), deg)
    rx = 0; o = np.empty((HH, W, 3), np.uint8); up = cutout(r, 0, 28, W, K.LINE)
    if lit:
        y, x = YY[:K.LINE], XX[:K.LINE]; m = (np.exp(-((x - 930) / 420) ** 2 - ((y - 260) / 520) ** 2) * (.27 + .04 * math.sin(f * .9)))[..., None]; up = np.clip(up * (1 - m * .5) + np.float32((40, 30, 235)) * m, 0, 255).astype(np.uint8)

    def sign(c):
        c.rectangle(806, 214, 232, 94); c.set_source_rgb(*((.90, .10, .12) if lit else (.34, .13, .14))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); A.text(c, "ON AIR", 922, 280, 54, (1, .97, .90) if lit else (.60, .42, .40))
    up = np.vstack([up, np.zeros((HH - K.LINE, W, 3), np.uint8)]); up = A.ink(up, sign)[:K.LINE]
    # Vale: his jaw, his nod with the voice, the wrist, and a corner of the mouth when she promises
    l = next((q for q in VSAY if on(q, f, 3)), None); c = shape(l, f) if l else ""; m = {"": "closed", "M": "closed", "A": "open", "O": "open", "E": "mid"}.get(c, "mid"); sh = any(q <= f < q + 3 for q in VBL); w = round((5 * math.sin(g / 30 * 1.9) - 5 * e3((f - L0["see"] + 5) / 8.) + 7 * e3((f - L0["obv"] + 6) / 8.)) / 1.5) * 1.5; smk = 0 if l else min(3, max(0, (f - L0["favor"] - 12) // 3)) if f < L0["obv"] - 6 else 0
    v = vale(m, sh, w, smk); bob = 9 * loud(l, f) if l else 5 * ring((f - L0["favor"] - 14) / FPS, 1.4, .5); lean = 1 - .035 * e3((f - L0["star"]) / 14.) + .035 * e3((f - L0["see"]) / 14.) if 0 else 1.
    low = cutout(v, 7 * math.sin(g / 30 * 1.1), K.VY - bob, W, HH - K.LINE)
    # the halves fly in and lock; at the end she is gone first
    a = 1 - e3(g / 7.); q = int(a * K.LINE); o[:K.LINE], o[K.LINE:] = up, low
    if a > 0:
        o = np.roll(np.zeros_like(o), 0); back = jogpic(T["look"][1] - 1, "look"); o[:] = back
        if K.LINE - q > 0:
            o[:K.LINE - q] = up[q:]
        z = int(a * (HH - K.LINE)); o[K.LINE + z:] = low[:HH - K.LINE - z]
        o = A.ink(o, lambda c_: (c_.set_source_rgb(*INK), c_.rectangle(0, K.LINE - q - 8, W, 16), c_.rectangle(0, K.LINE + z - 8, W, 16), c_.fill()))
        return o
    o = A.ink(o, lambda c_: (c_.set_source_rgb(*INK), c_.rectangle(0, K.LINE - 8, W, 16), c_.fill()))
    for k in RSAY + VSAY:
        if on(k, f):
            txt = VO[k][0]; id_ = k
            if k == "star":
                one = f < L0[k] + RUBY; txt = "Ruby." if one else "I have a star for you."; id_ = k + str(one)
            fc, mo, ch = ((232, 206, 130), (240, 298), (240, 331)) if k in RSAY else ((257, 545, 86), (257, 611), (258, 641)); o = C.bubble("c2" + id_, o, txt, fc, mo, ch); assert C.BUB["c2" + id_][1], "no place for the bubble: " + txt
    return o


# ---- the room
F1 = S.AT["1"][1]; smile = lambda k: S.hold(k)[98:547, 60:1140]; HD = S.HEAD
def scrub(t):
    """the wheel goes back and forward, each time a little less, and stops on her best smile."""
    return .5 - .5 * math.cos(2 * math.pi * t * 1.0) if t < 1 else 0.


def jogpic(g, n):
    if n == "jog":
        u = scrub(g / (T["jog"][1] - 4.) * 1.0) if g < T["jog"][1] - 4 else 0; u = u + .35 * scrub(max(0, g / (T["jog"][1] - 4.) * 2 - 1)) * 0; k = F1 - 1 - int(u * 56) // 2 * 2; dj = -9 * u; return S.room(BD.edit(smile(k), HD - .055 * u, play=True), light=S.WARM, reach=16 + 13 * math.sin(dj * 1.4), jog=.4 + dj, run=-.9 * u, play=True, cam=S.mixc(S.WIDE, (40, 60, 1010), e3(g / 30.)))
    q = .16 * (1 - e3((g - 1) / 7.)); return S.room(BD.edit(smile(F1 - 1), HD, (.33 - q, .03 - q * .1, .67 + q, .90 + q * .5)), body=C.SMIRK[min(3, max(0, (g - 7) // 2))], light=S.WARM, reach=16, cam=S.mixc((40, 60, 1010), (92, 118, 930), e3(g / 19.)))


def tired(g):
    """v8's end card behind its titles: her face pops up, the hoops swing."""
    p = pic("pls", min(g, len(IX["pls"]) - 1))[705:1345]; side = lambda c: np.full((p.shape[0], 230, 3), [int(v * 255) for v in c[::-1]], np.uint8); return np.hstack([side(S.B.V.BL), p, side(S.B.V.RD)])


W0 = cv2.imread("/tmp/rw/star_ad/wide0.png"); CAMP = (160, 35, 762); GOAL = (S.TX + 350 * S.TS, S.TY + 20 * S.TS, 440 * S.TS)
def fast(im, i):
    r = np.random.default_rng(i); im = im.copy()
    for y in (430, 760, 1060):
        y += int(r.integers(-70, 70)); im[y:y + 46] = np.roll(im[y:y + 46], int(r.integers(50, 170)) * (-1) ** int(r.integers(2)), 1); im[y + 46:y + 52] = np.clip(im[y + 46:y + 52].astype(int) + 90, 0, 255)

    def fn(c):
        c.set_source_rgba(.10, .07, .06, .72); c.rectangle(52, 214, 152, 92); c.fill(); c.set_source_rgb(1, .95, .85)
        for x in (72, 132):
            c.move_to(x, 230); c.line_to(x, 290); c.line_to(x + 52, 260); c.close_path(); c.fill()
    return A.ink(im, fn)


def through(u, v):
    k0, TS = S.mixc((92, 118, 930), GOAL, u), S.TS; im = S.room(BD.edit(W0[20:469, 800:1880], .02, play=True), body=C.SMIRK[3], cam=k0, light=S.WARM, play=True, run=.4 * u, jog=1.)
    if v <= 0:
        return im
    k = W / k0[2]; z = k * TS; x0, y0 = (S.TX - k0[0]) * k, (S.TY - k0[1]) * k; full = pic("ad1", 0); b = int(y0 + 449 * z + (HH + 14 - y0 - 449 * z) * v); o = im.copy(); o[:b] = full[:b]; return A.ink(o, lambda c: (c.set_source_rgb(*INK), c.rectangle(0, b, W, 14), c.fill())) if b < HH else o


def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; t0, d = T[n]; g = f - t0; g2 = g // 2 * 2
    if n in ("ad1", "vote"):
        return pic(n, g)
    if n == "run":
        im = pic(n, g); return fast(im, g) if SEQ[IX[n][g]][2] else im
    if n == "cut":                                                  # the blow: the picture stops, the bulb swings, plaster falls, the camera falls back out of the screen
        im = S.room(BD.edit(smile(F1 - 1), HD), body=C.BLINK if g in (17, 18, 19) else None, light=S.WARM, cut=g < 9, reach=84 - 68 * e3((g - 14) / 8.)); im = K.lamp(im, 6 * ring(g / FPS + .02, 1.25, .8)); u = (g + 1) / 24.; im = K.dust(im, u * 1.15) if u < 1.15 else im; j = 16 * math.exp(-g / 3.) * (-1) ** g; c = S.mixc(S.CAM0, S.WIDE, e3((g - 2) / 12.)); im = C.crop(im, c[0], c[1], c[2]); return K.jolt(im, .5 * j, j, .05 * j, 1.022) if g and abs(j) > .8 else im
    if n in ("jog", "look"):
        return jogpic(g, n)
    if n == "call":
        return call(f)
    if n == "play":
        p = g >= 4; r = max(0, g2 - 4) / 22.; h = S.hold(S.AT["2"][0])[0:514, 444:1680]; return S.room(BD.edit(smile(F1 - 1) if not p else h, HD, play=p), body=C.SMIRK[2], cam=S.mixc((40, 60, 1010), CAMP, e3((g - 5) / (d - 6.))), light=S.WARM, play=p, run=r, jog=.4 + r * 5, reach=16)
    if n == "pls":
        im = S.room(BD.edit(tired(g), .94 + .045 * g / d, play=True), body=C.BLINK if g in (30, 31, 32, 33) else None, cam=S.mixc((80, 104, 950), (112, 140, 880), g / d), light=S.COLD, play=True, run=g2 / 26., jog=g2 / 6., reach=16); q = SAY["please"] - AT["6b"][0]; return A.strap(im, "Please.", min(1, (g - q + 3) / 5.), 772) if g >= q - 2 else im
    if n == "btn":                                                  # CUT; the piece with her face jumps out of the gate, hangs, and drops off the desk
        hit = g >= 5; pc = tired(56) if not hit else smile(F1 - 1); im = S.room(BD.edit(pc, .985), light=S.WARM if hit else S.COLD, cut=5 <= g < 13, reach=40 + 44 * e3(g / 4.)); z = g - 6; im = BD.insert(im)
        if z >= 0:
            y = 1215 - 15 * z + .62 * z * z if z < 13 else 1215 - 15 * 13 + .62 * 169 + 1.1 * (z - 13) + 3.1 * (z - 13) ** 2; im = K.film(im, 540 + 1.5 * z, y, 860 * min(1, .45 + .14 * z), 10 - 1.6 * z - (max(0, z - 13) * 1.5), 1.) if y < 2300 else im
        j = 9 * math.exp(-(g - 5) / 2.5) * (-1) ** g if hit else 0; return K.jolt(im, 0, j, 0, 1.012) if abs(j) > .8 else im
    if n == "smile":
        im = S.room(BD.edit(smile(F1 - 1), .985), body=C.BLINK if g in (2, 3, 4) else C.SMIRK[min(3, max(0, (g - 6) // 3))], light=S.WARM, reach=84 - 68 * e3((g - 9) / 8.)); im = K.lamp(im, 3 * ring(g / FPS + .3, 1.25, .8)); return C.crop(im, 92, 118, 930)
    return through(e3(g / 19.), e3((g - 18) / 8.) if g > 18 else 0)


def mix():
    M = sf.read(SQ + "/ad.wav")[0].astype(np.float32); a = np.zeros(int(N / FPS * SR) + SR, np.float32); r = np.random.default_rng(4); tt = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x).astype(np.float32); F = lambda f: int(f / FPS * SR); nz = lambda x: r.normal(0, 1, len(x)); t0 = lambda k: T[k][0]

    def at(f, x, g=1.):
        i = F(f); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)

    def click(f, g=.5):
        x = tt(.07); at(f, np.sin(2 * np.pi * 150 * x) * np.exp(-x * 70) + .8 * bp(nz(x), 1200, 6000) * np.exp(-x * 170), g)

    def reels(f, s, g=.05):
        x = tt(s); sp = np.minimum(1, x * 4); ph = np.cumsum(sp) / SR; at(f, (bp(nz(x), 250, 1500) * (.6 + .4 * np.sin(2 * np.pi * 13 * ph)) * .8 + .25 * np.sin(2 * np.pi * 118 * ph)) * sp * np.minimum(1, (s - x) * 12), g)

    def tape(f, pos, g=1.):                                         # the ad's own sound pulled past the head: pos = the places in it, in seconds
        x = np.interp(pos * SR, np.arange(len(M)), M); e = np.minimum(1, np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / 240.); at(f, bp(x, 250, 7000) * e, g)
    def soft(y, n=300):
        y = y.copy(); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); return y
    i = F(T["ad1"][1]); y = M[:i].copy(); y[-300:] *= np.linspace(1, 0, 300); at(0, y); s = np.linspace(1, .12, int(.42 * SR)); y = np.interp(i + np.cumsum(s), np.arange(len(M)), M) * np.linspace(1, 0, len(s)) ** 1.3; at(t0("cut"), y, .9); click(t0("cut"), .7)
    x = tt(.30); at(t0("cut"), np.sin(2 * np.pi * 78 * x * np.exp(-x * 2)) * np.exp(-x * 13), .45); x = tt(.7); at(t0("cut") + 4, bp(nz(x) * (r.random(len(x)) > .988), 1500, 7000) * np.exp(-x * 4), .9)          # the blow and the crumbs
    g = np.arange(F(T["jog"][1] - 4)) / SR; u = .5 - .5 * np.cos(2 * np.pi * g / g[-1]); tape(t0("jog"), T["ad1"][1] / FPS - .1 - 1.86 * u, .55)                                                              # her name backwards and forwards
    for j in range(6):
        x = tt(.02); at(t0("jog") + 2 + 4 * j, bp(nz(x), 1800, 6000) * np.exp(-x * 260), .16)
    for j in (0, 1):
        x = tt(.05); at(t0("look") + 3 + 5 * j, np.sin(2 * np.pi * (1500 + 500 * j) * x) * np.exp(-x * 60), .12)
    x = tt(.16); at(t0("call"), bp(nz(x), 500, 5000) * np.sin(np.pi * x / .16) ** 2, .16); click(t0("call") + 6, .22); x = tt(.30); at(t0("call") + 3, np.sin(2 * np.pi * 425 * x) * np.minimum(1, np.minimum(x, .30 - x) * 60), .06)
    x = tt(.8); at(LAMP, (np.sin(2 * np.pi * 2093 * x) + .5 * np.sin(2 * np.pi * 3136 * x)) * np.exp(-x * 7), .07); click(LAMP, .22); x = tt(.05); at(t0("play") - 2, np.sin(2 * np.pi * 170 * x) * np.exp(-x * 90) + bp(nz(x), 800, 4000) * np.exp(-x * 200), .35)
    click(t0("play") + 4, .35); reels(t0("play") + 4, (T["play"][1] - 4) / FPS)
    q = [(f, x) for p, f, x in SEQ if p == "run"]; b = 0                                                                 # the run: every stretch with its own sound, squealing where it is fast
    while b < len(q):
        e = b
        while e + 1 < len(q) and q[e + 1][1] == q[b][1] and 0 < q[e + 1][0] - q[e][0] <= 6:
            e += 1
        n = e - b + 1
        if q[b][1]:
            tape(t0("run") + b, np.linspace(q[b][0], q[e][0] + (q[e][0] - q[b][0]) / max(1, n - 1), F(n)) / FPS, .5); reels(t0("run") + b, n / FPS, .09)
        else:
            at(t0("run") + b, soft(M[F(q[b][0]):F(q[b][0]) + F(n)]))
        b = e + 1
    v = AT["6"][0]; at(t0("vote"), soft(M[F(v):F(v) + F(T["vote"][1])])); v = AT["6b"][0]; y = M[F(v):F(v) + F(T["pls"][1])]; y = soft(.55 * y + .75 * bp(y, 250, 5200)[:len(y)]); at(t0("pls"), y); reels(t0("pls"), T["pls"][1] / FPS, .03)
    click(t0("btn") + 5, .85); x = tt(.12); at(t0("btn") + 6, bp(nz(x), 1500, 8000) * np.exp(-x * 34), .35)                                # snip
    x = tt(.55); at(t0("btn") + 8, bp(nz(x), 900, 5000) * (.5 + .5 * np.sin(2 * np.pi * 19 * x)) * np.sin(np.pi * x / .55), .10); x = tt(.14); at(t0("smile") + 3, bp(nz(x), 300, 3500) * np.exp(-x * 38), .22)                # it flutters, and lands somewhere below
    x = tt(.9); at(t0("smile") + 5, (np.sin(2 * np.pi * 1568 * x) + .4 * np.sin(2 * np.pi * 3140 * x)) * np.exp(-x * 6), .055)
    click(t0("thru"), .3); reels(t0("thru"), T["thru"][1] / FPS); a[:] += bp(r.normal(0, 1, len(a)), 60, 420) * .003
    for k in L0:
        at(L0[k], LN[k])
    return a[:F(N)]


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}, {k: round(v / FPS, 2) for k, v in L0.items()})
    if ARGS == ["sheet"]:
        p = [0, 119] + [T["cut"][0] + q for q in (0, 3, 8, 20)] + [T["jog"][0] + q for q in (5, 13, 22)] + [T["look"][0] + 15] + [T["call"][0] + q for q in (2, 5, 10)] + [L0["star"] + 4, L0["star"] + 30, L0["who"] + 5, L0["who"] + 13, L0["see"] + 8, L0["favor"] + 8, L0["favor"] + 24, L0["obv"] + 10, LAMP + 1, L0["air"] + 8, T["play"][0] + 1, T["play"][0] + 18, T["run"][0], T["run"][0] + 6, T["pls"][0] + 6, T["pls"][0] + 40] + [T["btn"][0] + q for q in (3, 7, 12, 19, 25, 28)] + [T["smile"][0] + 15] + [T["thru"][0] + q for q in (6, 14, 19, 22, 24, 26)]; P_ = []
        for f in p:
            i = cv2.resize(frame(f), (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(i, "%.2f" % (f / FPS), (4, 14), 0, .45, (255, 255, 255), 2); cv2.putText(i, "%.2f" % (f / FPS), (4, 14), 0, .45, (0, 0, 0), 1); P_.append(i)
        P_ += [np.full_like(P_[0], 255)] * (-len(P_) % 11); cv2.imwrite("/tmp/rv/star2.png", np.vstack([np.hstack(P_[k:k + 11]) for k in range(0, len(P_), 11)])); print("seam", np.abs(frame(N - 1).astype(int) - frame(0)).mean()); sys.exit()
    w = "/tmp/star2.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else "/tmp/A_star_for_you_v2.mp4"
    if out == "sound":
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.2:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow" if "final" in out else "veryfast", "-crf", "14" if "final" in out else "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
