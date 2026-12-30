"""Dad's investment, polished (Tomas, 30 Dec: grill picks A, A, C): his arm drawn all the way (clip 57), the coffee from our own clip (canon gags/library_v1/dad_spill), wide television pictures, the series' bubbles.
python3 wom_puppets_film_v4.py <v1's five arguments> [--only 1,320 | --sound]; also /tmp/m/o (clip 57's frames %04d.png), /tmp/m/studio_hi"""
import sys, os, cv2, numpy as np, multiprocessing as mp
import wom_puppets_film_v3 as B, wom_tv_wide as T
sys.path.insert(0, os.path.join(B.D.S2, "episodes/inserts/follow-the-money")); import ftm_bubbles_v1 as FB
D, V, F, P, ez = B.D, B.V, B.F, B.P, B.ez; X, SO, J5, J2, VI, GU, POL, N, LINES = B.X, B.SO, B.J5, B.J2, B.VI, B.GU, B.POL, B.N, B.LINES
O57 = "/tmp/m/o/%04d.png"; _c = {}; Z = 1.775; ZP, SV, SP = 1.55, 130, 105; BAR = 1465                         # his size; the finger order a little smaller, both a little to the right: the arm needs the room on the left
def raw(k):
    if k not in _c: _c[k] = cv2.imread(O57 % k)
    return _c[k]
def lips(i, src):                                                                                                # another frame's mouth of the same clip, laid by the face
    s = raw(src); r = cv2.matchTemplate(i[150:440, 500:780], s[230:350, 560:720], cv2.TM_SQDIFF); _, _, (x, y), _ = cv2.minMaxLoc(r); dx, dy = x + 500 - 560, y + 150 - 230
    m = np.zeros(i.shape[:2], np.float32); cv2.ellipse(m, (638 + dx, 376 + dy), (44, 24), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 2.5)[..., None]; w = cv2.warpAffine(s, np.float32([[1, 0, dx], [0, 1, dy]]), (i.shape[1], i.shape[0])); return np.uint8(i * (1 - m) + w * m)
def medium(f, a, b, name):
    if not _c.get("bg") is not None: B.medium(VI, VI, GU, "visit"); _c["bg"] = B._g["bg"]
    g = f - a; o = _c["bg"].copy(); m = B.lip(name, f)
    if name == "visit" and g > 7:                                                                                # the arm is up: his great pointing finger from the library, a lean on both words
        K = 3 * Z / 1.5; d, al = B.pose(1, 0, K, m); al = cv2.GaussianBlur(cv2.erode(al, np.ones((5, 5))), (0, 0), .8)
        if "fx" not in _c: t = cv2.resize(B.pose(1, 1, K)[0][int(60 * K):int(143 * K), int(100 * K):int(203 * K)], None, fx=1, fy=1); q = cv2.matchTemplate(B.pose(1, 0, K)[0], t, cv2.TM_SQDIFF); _c["fx"] = cv2.minMaxLoc(q)[2], (int(100 * K), int(60 * K))
        (x, y), (x1, y1) = _c["fx"]; k = Z / 1.5; X0, Y0 = 540 + (501 - 960) * k + x1 - x, BAR + 10 - 720 * Z + 166 * k + y1 - y; u = max(np.interp(g - h, (0, 2, 4, 11), (0, 1, .8, 0)) for h in (8, 21)); s = 1 + .085 * u
        d, al = [cv2.resize(i, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC) for i in (d, al)]; al = al.clip(0, 1); F.put(o, d, al, 540 + SV + (X0 - 540) * s, BAR + 10 + (Y0 - BAR - 10) * s)
    else:
        k = 25 + g if name == "visit" else 97 + 2 * g if g < 6 else 109 + g - 6; i = raw(k); i = lips(i, {0: 61, 46: 49, 40: 55}[m]); z, sx = (Z, SV) if name == "visit" else (ZP, SP); i, al = P.key(i, z); F.put(o, i, al, 540 + sx - int(640 * z), BAR + 10 - int(720 * z))
    o[BAR:] = _c["bg"][BAR:]; z = 1 + .07 * ez(g / (b - a)); return cv2.warpAffine(o, np.float32([[z, 0, 540 * (1 - z)], [0, z, 800 * (1 - z)]]), (1080, 1920), flags=cv2.INTER_CUBIC)
def coffee(n, m=0):                                                                                              # Tomas's clip of 28 Dec: 3 the cup before him, 25 at his lips; a mouth from clip 55b for "Good."
    if ("k", n, m) in _c: return _c["k", n, m]
    if "cl" not in _c: c = cv2.VideoCapture(B.V.CAN_SPILL); _c["cl"] = [c.read()[1] for _ in range(50)]; 
    i = _c["cl"][n - 1]; K = 1.36
    if m:
        t = _c["cl"][2]; ref = t[375:425, 330:425] if "mr" not in _c else _c["mr"]; g = cv2.cvtColor(i, cv2.COLOR_BGR2GRAY)[330:460, 300:450]; dk = np.uint8(g < 70); q, L, st, ce = cv2.connectedComponentsWithStats(dk); j = max((j for j in range(1, q) if st[j, 2] > 3 * st[j, 3] and 28 < st[j, 2] < 80), key=lambda j: st[j, 1]); mx, my = ce[j] + (300, 330); s = st[j, 2] / 46.
        w = cv2.warpAffine(D.A(m), np.float32([[s, 0, mx - 632 * s], [0, s, my - (200 if m == 46 else 202) * s + 1]]), (i.shape[1], i.shape[0]), flags=cv2.INTER_CUBIC).astype(np.float32); sk = lambda p: np.median(p[int(my) - 26:int(my) - 16, int(mx) - 12:int(mx) + 12].reshape(-1, 3), 0); w = w * (np.median(i[int(my) + 14:int(my) + 22, int(mx) - 12:int(mx) + 12].reshape(-1, 3), 0) / np.maximum(1, np.median(D.A(m)[222:230, 622:642].reshape(-1, 3), 0)))
        a = np.zeros(i.shape[:2], np.float32); cv2.ellipse(a, (int(mx), int(my + 3)), (int(30 * s), int(17 * s)), 0, 0, 360, 1, -1); a = cv2.GaussianBlur(a, (0, 0), 1.6)[..., None]; i = np.uint8((i * (1 - a) + w * a).clip(0, 255))
    d, al = P.key(i, K); y, x = np.nonzero(al[:680] > .5); t = y.min(); _c["k", n, m] = d, al, 540 - int(x[y < t + 90].mean()), 771 - t; return _c["k", n, m]
def cup(r):
    G, S = B.GOOD, B.SIP; n = 33 + (r - B.CUP) if r < G - 6 else int(np.interp(r, (G - 6, G, S, S + 8, S + 30), (25, 4, 2, 25, 47))); return coffee(n, B.lip("good", X + r) if G <= r < S else 0)
def ending(r):
    if r < B.CUP: return B.ending(r)
    d, a, x, y = cup(r); bg, _ = V.club(*V.dad("cup", 0)); near = V.layers(lambda c, w: (F.put(c, w(d), a, x, y), c.__setitem__(slice(1372, None), w(V._l["t"])))); t = ez((r - B.IN0) / (B.IN1 - B.IN0))
    if r >= B.DON: p = D.don(1); p = np.uint8(np.clip(p * .35 + 150, 0, 255)) if r == B.DON else p; return V.cam(bg, cv2.resize(p, (1050, 591), interpolation=cv2.INTER_CUBIC), V.RT, near, .297, t)
    u = (r - len(B.CLIP)) % 30; c, fl = B.CLIP[r - 1] if r <= len(B.CLIP) else (161 + (u if u < 15 else 30 - u), 0); s = (r // 4) % 18; s = s if s < 10 else 18 - s; return V.cam(bg, V.S.tv(V.K56, D.JAY, c, 5, V.HI, s, fl), V.RT, near, .5, t)
def picture(f):
    fl = lambda p: np.uint8(np.clip(p * .35 + 150, 0, 255)); k = f - J5
    if SO <= f < J5: p = T.sofia(D.SF[min(f - SO, 39)], D.SF[0]); return B.wide(f + B.SKIP, fl(p) if f == SO else p, f)
    if J5 <= f < J2: p = T.jay(D.JF[k]); return B.wide(108 + k if k < 4 else 118 + int(round(9 * (.5 - .5 * np.cos((k - 4) / 16 * 2 * np.pi)))), fl(p) if k == 0 else p, f)
    if J2 <= f < VI: return B.wide(min(150, 119 + f - J2), T.jay(B.JT[f - J2], True), f)
    if VI <= f < GU: return medium(f, VI, GU, "visit")
    if POL <= f <= X: return medium(f, POL, X + 1, "polite")
    return ending(f - X) if f > X else B.frame(f)
Y = lambda y, z: BAR + 10 - (720 - y) * z
TALK = dict(one=("One.", (533, 712, 134), (533, 800), (533, 832), "below"), two=("Two.", (533, 712, 134), (533, 800), (533, 832), "below"), visit=("Visit him.", (540 + SV, 690, 250), (540 + SV, 862), None, "side"),
            polite=("Be polite.", (540 + SP, Y(278, ZP), 240), (540 + SP, Y(373, ZP)), (540 + SP, Y(415, ZP)), "below"), good=("Good.", (535, 935, 178), (500, 1052), (520, 1095), "below"))       # words, head, mouth, chin at 1080, the place in docs/rules-bubbles.md
def bubble(o, f):
    for n, (w, h, m, c, pl) in TALK.items():
        q, a, sp = LINES[n]; e = a + int(round(len(B.wav(q, sp)) / B.SR * 24)); e = max(e, a + 20) if n in ("one", "two") else e
        if a <= f < min(e, {"one": SO, "two": J5, "visit": GU, "polite": X + 1, "good": X + B.IN0}[n]):
            L = FB.Line(w, h, m, pl, chin=c); o = L.draw(o); _c.setdefault("faults", {})[n] = L.faults
    return o
def frame(f): return bubble(picture(f), f)
def job(f): cv2.imwrite("/tmp/m/out4/%04d.png" % f, frame(f)); return f, dict(_c.get("faults", {}))
V.CAN_SPILL = "/tmp/c/take.mp4"
if __name__ == "__main__":
    if sys.argv[6:] == ["--sound"]: os.replace(D.OUT, "/tmp/m/_pic.mp4"); B.mux(["-i", "/tmp/m/_pic.mp4"], ["-c:v", "copy"]); sys.exit()
    os.makedirs("/tmp/m/out4", exist_ok=True); cv2.setNumThreads(1); ks = [int(x) for x in sys.argv[7].split(",")] if len(sys.argv) > 7 else range(1, N + 1)
    with mp.get_context("fork").Pool(4, maxtasksperchild=60) as p: r = p.map(job, ks, chunksize=6)
    print("bubble faults", {k: v for _, q in r for k, v in q.items()})
    if len(sys.argv) <= 7: B.mux(["-framerate", "24", "-i", "/tmp/m/out4/%04d.png"], ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-vf", "scale=720:-2:out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"])
