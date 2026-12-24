"""Vote for Cain v5 (Tomas, 23 Dec 17:19: "a little faster, trim somewhere"): v4 with shorter pauses, faster takes and no music splice; the voices are not sped up.
v4 (16:46: the two takes of "The hand" are in). Words, voices and music A as in v3. New: the hand (r4), the rally, the front page, the kiss (r5), lips from the phonemes.
    RW=/tmp/rw (frames f1, f2 .png, f4, f5 .jpg) python3 wom_cain_ad_v5.py [out.mp4 | stills]"""
import os, sys, math, json, subprocess, cv2, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "src"))
import wom_cain_ad_v3 as A, kit, iwry_mouths as IM
V, SB, W, HH, FPS, SR, INK = A.V, A.SB, A.W, A.HH, 30, 48000, A.INK; TK = lambda t, n: cv2.imread(os.path.join(A.K.RW, "f%d" % t, "%03d.jpg" % min(97, max(1, n)))); LIPS = json.load(open(os.path.join(V.H, "voices_cain", "lips.json"))); LEAD = 2
A.V.S = [("1", .12, "meet", .08), ("2", .05, "listens", 0), ("h", 0, None, 0), ("r", .75, None, 0), ("p", 1.15, None, 0), ("3", .10, "everyone", .18), ("k", 2.62, None, 0), ("4", .04, "fire", .28), ("5", 1.65, None, 0), ("5b", .95, None, 0), ("6", .14, "vote", .18), ("6b", .06, "please", .62)]
XH, XK, X4, X5 = 1.15, 1.25, 1.15, 1.15; K0, W0 = 8, 28; HIT = (48 - W0) / 24 / X5      # speeds of the takes; the kiss starts at its drawing 8, the water take at 28 and lands HIT s into its shot
_load = V.load


def load(n):
    """the approved takes; only a silence inside a line longer than .20 s is cut to .14."""
    a = _load(n)
    if n in LIPS:
        return a
    q = SR // 100; e = np.array([np.sqrt((a[i:i + q] ** 2).mean()) for i in range(0, len(a) - q, q)]) > .006; o, k = [], 0
    while k < len(e):
        m = k
        while m < len(e) and e[m] == e[k]:
            m += 1
        o.append(a[k * q:m * q] if e[k] or m - k <= 20 or m == len(e) else np.concatenate([a[k * q:(k + 7) * q], a[(m - 7) * q:m * q]])); k = m
    o = np.concatenate(o + [a[len(e) * q:]]); print("  %s %.2f -> %.2f s" % (n, len(a) / SR, len(o) / SR)); return o


V.load = load
SAY = {}                                                             # what is said when: (first frame, line)


def plan():
    """shot 2 ends in the take: its first yes comes as 'Mike listens' ends, the first shake (1.4 s in) and the second (2.3 s in) each get their yes."""
    V.plan(); T = V.T; n = 0; D = {k: v[1] for k, v in T.items()}; lead = len(V.VO["listens"]) / SR - 41 / 24 / XH + .03; D["2"] = round((.05 + lead) * FPS); D["h"] = round(93 / 24 / XH * FPS)
    for k, (t0, d, l0, l) in list(T.items()):
        T[k] = (n, D[k], n + l0 - t0, l); n += D[k]
        if l:
            SAY[l] = T[k][2]
    V.N = n; h = T["h"][0]; SAY["yes1"] = h + round(41 / 24 / XH * FPS); SAY["yes2"] = max(h + round(57 / 24 / XH * FPS), SAY["yes1"] + round(len(V.VO["yes1"]) / SR * FPS) - 1)


def code(l, f):
    """the lips' drawing at film frame f (2 frames ahead of the sound are already in lips.json); None at rest."""
    t = (f - SAY[l]) / FPS
    for a, b, c in LIPS[l]:
        if a <= t < b:
            return c
    return None


# ---- shot 1: his drawing of the held hands, alive, and back to rest where the take begins
HOLD = TK(4, 1)


def hold(f, end, look):
    e = min(1, max(0, (end - f) / 16.)); im = HOLD.copy(); n = 1 + (f * 24 // 30) % 12; im[590:716, 1133:1212] = TK(4, n)[590:716, 1133:1212]
    if f % 96 in (70, 71, 72, 73):
        im = A.blink(im, "suzan")
    if (f + 34) % 88 in (0, 1, 2, 3):
        im = A.blink(im, "mike")
    b = lambda c, r=7: max(0., 1 - abs(f - c) / r); u = min(1, max(0, (f - look) / 8.)); a1, b1 = A.turn(A.HM, 1400, 420, e * .5 * math.sin(f / 23.), 0, e * (.9 * math.sin(f / 15.) + 7 * b(SAY["meet"] + 14))); a2, b2 = A.turn(A.HS, 650, 430, e * (.7 * math.sin(f / 27. + 1) + 2.6 * u), 0, e * (.9 * math.sin(f / 17. + 2) + 5 * b(look + 6))); return A.warp(im, a1 + a2, b1 + b2)


# ---- the take of the hand: Mike's mouth, measured on the take; corners x0 x1, their y, sag, depth, skin below
MK = {41: (1265, 1330, 363, 348, 6, 17, 14), 43: (1278, 1339, 375, 360, 6, 22, 16), 45: (1301, 1364, 375, 362, 6, 18, 16), 47: (1340, 1419, 360, 351, 7, 24, 16), 49: (1347, 1432, 357, 347, 7, 26, 16), 51: (1361, 1446, 358, 348, 7, 24, 16), 53: (1356, 1439, 357, 348, 7, 24, 16), 55: (1333, 1404, 360, 350, 6, 20, 16), 57: (1323, 1384, 357, 343, 6, 22, 17), 59: (1316, 1379, 351, 342, 6, 26, 18), 61: (1313, 1378, 348, 341, 7, 27, 19), 97: (1313, 1378, 348, 341, 7, 27, 19)}
OPEN = {"C": .62, "E": 1.16, "A": 1.3}


def take_hand(n, f):
    im = TK(4, n); l = "yes1" if f < SAY["yes2"] - 3 else "yes2"; c = code(l, f)
    if c and 42 <= n:
        last = f - SAY[l] > 6; s = .40 if c == "C" and last else OPEN[c]; ks = sorted(MK); j = max(0, np.searchsorted(ks, n, "right") - 1); a, b = ks[j], ks[min(j + 1, len(ks) - 1)]; u = (n - a) / max(1, b - a); A.MOUTH["t"] = tuple(p + (q - p) * u for p, q in zip(MK[a], MK[b])); im = A.warp(im, np.zeros_like(A.X), A.mouth("t", s))
    return im


# ---- the rally: the same two handshakes, now with everyone
RAL = cv2.resize(cv2.imread(os.path.join(V.H, "gemini_cain", "43_e_rally_clean.jpg")), (1920, 1080), interpolation=cv2.INTER_AREA)


def rally(f):
    a = math.sin(f / FPS * 2 * math.pi * 2.6); dy = A.hump(622, 812, 120, 95) * 11 * a - A.hump(1353, 855, 120, 95) * 11 * a; q = A.HM.copy(); hx, hy = A.turn(A.hump(955, 300, 215, 215), 990, 480, 1.6 * math.sin(f / FPS * 2 * math.pi * 1.3), 0, 3 * abs(a))
    for i, x in enumerate((95, 235, 350, 610, 755, 1255, 1378, 1565, 1700, 1860)):                                  # the voters bob, each in his own time
        dy = dy + A.hump(x, 470 + 40 * (i % 2), 48, 70) * 4 * math.sin(f / 3.1 + i * 1.9)
    return A.warp(RAL, hx, dy + hy)


# ---- the front page (board v4), its photograph from the clean rally
import wom_cain_board_v4 as BD
BD.RALLY = cv2.imread(os.path.join(V.H, "gemini_cain", "43_e_rally_clean.jpg")); PAPER = BD.paper()


def paper(g):
    u = min(1, g / 9.); e = 1 - (1 - u) ** 3; z = .12 + .88 * e if u < 1 else 1 + .05 * (g - 9) / 34.; a = (1 - e) * 400; z += .035 * math.sin(min(1, max(0, (g - 9) / 5.)) * math.pi); M = cv2.getRotationMatrix2D((540, 940), a, z); return cv2.warpAffine(PAPER, M, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(52, 74, 104))


# ---- Suzan close: her drawing with the small sad smile; her lips are drawn shapes, and M or silence is her own closed mouth
HI = BD.SAD; LIP = (.52, .22, .16); MX, MY = 889, 474


def lips_on(im, x, y, w, h, z, c, sk, lip, jaw=1.):
    """clear the drawn mouth with the skin beside it, then the show's shape."""
    m = np.zeros(im.shape[:2], np.float32); cv2.ellipse(m, (int(x), int(y)), (int(w / 2), int(h / 2)), 0, 0, 360, 1., -1); m = cv2.GaussianBlur(m, (0, 0), 2.2)[..., None]; o = np.clip(im * (1 - m) + np.float32(sk) * m, 0, 255).astype(np.uint8); return V.ink(o, lambda q: (q.translate(x, y), q.scale(z, z * jaw), IM.mouth(kit.Ctx(q, 0), 0, 0, c, tuple(v / 255. for v in sk[::-1]), lip_col=lip, inner=(.34, .07, .07), erase=(1, 1), seed=11)))


SKIN = np.median(HI[505:520, 860:915].reshape(-1, 3), 0); GX, GY = np.meshgrid(np.arange(1600, dtype=np.float32), np.arange(1449, dtype=np.float32))


def suzan(f, g, d, l):
    c = code(l, f); im = HI[:, 60:1660].copy()
    if c and c != "M":
        im = lips_on(im, MX - 60, MY, 124, 66, {"U": 2.9, "O": 2.6}.get(c, 2.5), c, SKIN, LIP, {"A": .82, "O": .85}.get(c, 1.))
    if (f + 6) % 74 in (0, 1, 2, 3):
        im = V.ink(im, lambda q: [(V.ell(q, x, y, a, b, tuple(HI[348, 830][::-1] / 255.) + (1,)), q.move_to(x - a, y + 2), q.curve_to(x - a * .4, y + b * .9, x + a * .4, y + b * .9, x + a, y + 1), q.set_source_rgb(*INK), q.set_line_width(7), q.stroke()) for x, y, a, b in ((833 - 60, 386, 36, 18), (951 - 60, 386, 30, 18))])
    r = np.sqrt(((GX - 800) / 230) ** 2 + ((GY - 360) / 300) ** 2); m = np.clip((1.75 - r) / .75, 0, 1); m = m * m * (3 - 2 * m); a = math.radians(-1.8 * min(1, max(0, (f - SAY[l]) / 22.)) + .5 * math.sin(f / 19.)); n = 3 * (c in ("A", "E", "O")) + 1.2 * math.sin(f / 13.); im = cv2.remap(im, GX + m * (GY - 620) * a, GY - m * ((GX - 810) * a + n), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); w = 760 - 40 * g / d; return A.crop(im, 830, 90 + 16 * g / d, w)


def kiss(n):
    im = TK(5, n)
    if n <= 41:                                                     # the candle waits for the heart: the small flame of the other take
        s = TK(4, 60 + n % 24); m = np.zeros((1080, 1920), np.float32); m[578:692, 1141:1202] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; im = (im * (1 - m) + s * m).astype(np.uint8)
    return im


# ---- "Please.": the tired bust with real shapes
def busts():
    i = A.TIRED; x, y = None, None; d = np.abs(A.OPEN[..., :3].astype(int) - A.TIRED[..., :3]).max(2) > 12; ys, xs = np.nonzero(d); x, y = xs.mean(), ys.mean(); sk = np.median(i[int(y + 24):int(y + 30), int(x - 14):int(x + 14), :3].reshape(-1, 3), 0); o = {}
    for c in "CEAOUF":
        o[c] = i.copy(); o[c][..., :3] = lips_on(i[..., :3].copy(), x, y, xs.max() - xs.min() + 18, ys.max() - ys.min() + 8, 1.75, c, sk, (.55, .22, .18), .95)
    return o


BUST = busts()


def frame(f):
    f0 = f; T = V.T; i = [k for k in T if T[k][0] <= f0 < T[k][0] + T[k][1]][0]; t0, d, l0, l = T[i]; g = f0 - t0; f = max(t0, f // 2 * 2); n = 1 + int(g / FPS * 24 * XH) if i == "h" else K0 + int(g / FPS * 24 * XK); st = lambda im, s, a, y=1376: A.strap(im, s, min(1, (f0 - a + 3) / 5.), y); ln = lambda k: SAY[k] - 2 <= f0 < SAY[k] + len(V.VO[k]) / SR * FPS + 5; cx, w = 1062, 1236
    if i in ("1", "2", "h"):
        half = SAY["meet"] + len(V.VO["meet"]) / SR * FPS * .409; im = take_hand(n, f) if i == "h" else hold(f, T["h"][0], half + 6)
        if i == "1":                                                # he, she, and only then the two of them at the table
            a = f0 < half; u = g / half if a else (f0 - half) / (d - half); im = A.crop(im, 1372 if a else 648, 14 if a else 34, 586 - 44 * u); s = "Meet Mike Cain." if a else "And his lovely wife, Suzan."; return st(im, s, SAY["meet"] if a else half, 1330) if ln("meet") else im
        im = A.panel(im, cx, w)
        for k in ("yes2", "yes1", "listens"):                    # the newest line owns the strap
            if ln(k):
                return st(im, V.LINES[k][0], SAY[k])
        return im
    if i == "r":
        return A.panel(rally(f), 991, 932 - 30 * g / d)
    if i == "p":
        return paper(g)
    if i == "3":
        im = suzan(f, g, d, l); return st(im, V.LINES[l][0], l0, 1330) if ln(l) else im
    if i == "k":
        return A.panel(kiss(n), cx, w)
    if i == "6b":
        c = code(l, f); A.TIRED, A.OPEN, keep = (BUST[c], A.OPEN, A.TIRED) if c and c != "M" else (A.TIRED, A.OPEN, A.TIRED); im = A.end(g + T["6"][1], 0, g); A.TIRED = keep; return A.strap(im, V.LINES[l][0], min(1, (f0 - l0 + 3) / 5.), 1172) if ln(l) else im
    if i == "4":
        key = A.K.key; A.K.key = lambda m: key(min(121, 17 + int((m - 13) * X4)))
        try:
            return A.frame(f0)
        finally:
            A.K.key = key
    if i == "5":
        n = W0 + int(g / FPS * 24 * X5); q = A.rd(n); q = A.fire_on(q, n) if n < 48 else q; sh = 7 * math.exp(-(n - 48) / 4.) * (1, -1)[n % 2] if n >= 48 else 0; return A.panel(q, 1045 + sh, 1110)
    if i == "5b":
        return A.crop(A.rd(min(121, 80 + int(g / FPS * 24))), 1378, 0, 600 - 25 * g / d)
    return A.frame(f0)


def music():
    """take A as it is, straight to the water."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(V.H, "music", "vote_for_cain_A.mp3"), "-ac", "1", "-ar", str(SR), "/tmp/_mus.wav"], check=True); z = sf.read("/tmp/_mus.wav")[0].astype(np.float32); z *= .050 / np.sqrt((z ** 2).mean()); N = V.N; T = V.T; cut = int((T["5"][0] / FPS + HIT) * SR); a = np.zeros(int(N / FPS * SR) + SR, np.float32); assert cut < 19.5 * SR; a[:cut] = z[:cut]; a[cut - 400:cut] *= np.linspace(1, 0, 400); e = int(T["6"][0] / FPS * SR); L = (N - T["6"][0]) / FPS; q = np.nonzero(np.abs(z) > .01)[0][-1]; t = z[max(0, q - int(L * SR)):q].copy(); t[:300] *= np.linspace(0, 1, 300); a[e:e + len(t)] += t; return a


def mix():
    T = V.T; keep = dict(T); T["_a"] = (0, 0, SAY["yes1"], "yes1"); T["_b"] = (0, 0, SAY["yes2"], "yes2"); mus = music(); t5 = T["5"]; T["5"] = (t5[0] + (HIT - .92) * FPS,) + t5[1:]; a = V.mix(mus); T["5"] = t5; [T.pop(k) for k in ("_a", "_b")]; r = np.random.default_rng(9); sg = V.sg; bp = lambda x, lo, hi: sg.sosfilt(sg.butter(2, (lo, hi), "band", fs=SR, output="sos"), x); tt = lambda d: np.arange(int(d * SR)) / SR

    def at(t, x, g):
        i = int(t * SR); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)
    h, k, p, w = (T[q][0] / FPS for q in ("h", "k", "p", "r"))
    for t in (1.42 / XH, 2.30 / XH):                                          # two hands meet
        x = tt(.12); at(h + t, bp(r.normal(0, 1, len(x)), 300, 2200) * np.exp(-x * 60), .30); at(h + t, np.sin(2 * np.pi * 130 * x) * np.exp(-x * 40), .16)
    x = tt(.80); c = np.zeros_like(x)                              # the hall claps
    for q in r.uniform(0, .76, 210):
        j = int(q * SR); y = r.normal(0, 1, 900) * np.exp(-np.arange(900) / 130.); c[j:j + 900] += (y * r.uniform(.3, 1))[:len(c) - j]
    at(w, bp(c, 700, 5200) * np.minimum(1, x * 9) * np.minimum(1, (.80 - x) * 9), .10)
    x = tt(.32); at(p, bp(r.normal(0, 1, len(x)), 500, 3500) * np.sin(np.pi * x / .32) ** 2, .16); x = tt(.2); at(p + .30, np.sin(2 * np.pi * 85 * x) * np.exp(-x * 28), .30); at(p + .30, bp(r.normal(0, 1, len(x)), 900, 5000) * np.exp(-x * 50), .20)
    KT = lambda t: (t - (K0 - 1) / 24) / XK; x = tt(.07); at(k + KT(.90), np.sin(2 * np.pi * (700 * x + 6500 * x * x)) * np.sin(np.pi * x / .07), .16)                      # the kiss, its flight, the flame, the hair
    for j, q in enumerate((1046.5, 1318.5, 1568.)):
        x = tt(.7); at(k + KT(1.0) + .09 * j, np.sin(2 * np.pi * q * x) * np.exp(-x * 7), .05)
    x = tt(.35); at(k + KT(1.95), bp(r.normal(0, 1, len(x)), 400, 4500) * np.sin(np.pi * np.minimum(1, x / .3)) * np.exp(-x * 5), .16); x = tt(.45); at(k + KT(2.82), bp(r.normal(0, 1, len(x)), 150, 2600) * np.minimum(1, x * 25) * np.exp(-x * 9), .34); x = tt(1.1); at(k + KT(2.9), bp(r.normal(0, 1, len(x)), 300, 3000) * (.35 + .65 * (r.random(len(x)) > .9992)), .025)
    assert T == keep; return a


if __name__ == "__main__":
    plan(); T = V.T; print("%.2f s" % (V.N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}, {k: round(v / FPS, 2) for k, v in SAY.items()})
    if sys.argv[1:] == ["stills"]:
        q = [T["1"][0], SAY["meet"] + 70, T["h"][0] + 30, SAY["yes1"] + 6, SAY["yes1"] + 15, SAY["yes2"] + 6, T["r"][0] + 12, T["p"][0] + 5, T["p"][0] + 25, SAY["everyone"] + 3, SAY["everyone"] + 11, SAY["everyone"] + 27, T["k"][0] + 28, T["k"][0] + 58, T["k"][0] + 84, T["4"][0] + 2, T["5"][0] + 30, SAY["please"] + 9]; P = [frame(f) for f in q]
        for f, p in zip(q, P):
            cv2.imwrite("/tmp/rw/s_%04d.png" % f, p)
        P = [cv2.resize(p, (360, 640), interpolation=cv2.INTER_AREA) for p in P]; cv2.imwrite("/tmp/rw/v5s.png", np.vstack([np.hstack(P[j:j + 6]) for j in range(0, 18, 6)])); print(q); sys.exit()
    w = "/tmp/cain5.wav"; out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(V.H, "board", "wom_cain_ad_v5.mp4"); sf.write(w, mix(), SR); G = []
    if out == "sound":
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.2:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(V.N):
        i = np.ascontiguousarray(frame(f)); p.stdin.write(i.tobytes())
        if f % 12 == 6:
            G.append(cv2.resize(i, (180, 320), interpolation=cv2.INTER_AREA))
    p.stdin.close(); p.wait(); G += [np.full_like(G[0], 255)] * (-len(G) % 12); cv2.imwrite("/tmp/rw/v5all.png", np.vstack([np.hstack(G[k:k + 12]) for k in range(0, len(G), 12)]))
