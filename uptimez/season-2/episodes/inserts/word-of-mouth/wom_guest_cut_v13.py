"""Word of Mouth "Be My Guest", cut v13 (final): v12 with his library palm (wom_guest_hand_v1). v12: the loop is one move (Tomas, 25 Dec 07:19: B). After the silence Vale presses again, his screen comes back on with the opening of this film, and the camera goes into it without a cut until it is picture 0. The first three still pictures are gone: the bagel jumps at once.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v13.py [out.mp4 | sheet]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import math, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_board_v8 as K
import wom_guest_hand_v1; wom_guest_hand_v1.fix(K.c.G)
c = K.c; G, B1, C0, T, X = c.G, c.B1, c.C0, c.T, c.X; SR, FPS = 48000, 30
SKIP, BODY, WAIT, GO = 3, K.END, 11, 25; N = BODY - SKIP + WAIT + GO                  # pictures left out at the start, the film without the old wipe, the screen comes on, the camera
GRIN = [False]; _vale = G.vale
def vale(n, *a, **k):
    if GRIN[0]: k["smk"] = 3
    return _vale(n, *a, **k)


G.vale = vale
def setup():
    K.R = K.screen(); K.K0 = c.frame(SKIP); K.TV = K.tv()


def studio(card, sq=0.):
    G.vale("vale_press", smk=3, sq=sq); c._don("point", ""); im = c._scene([("@v", B1.XV, B1.KV), ("don_@d", B1.XD, B1.KD)], card, True); im = G.fee(im, "PAID", False, 1.); return G.offair(im) if card is c.DARK else im


def tail(i):
    if i < WAIT:
        on = i in (4,) or i >= 6; h = math.exp(-(i - 2) / 2.) if i >= 2 else 0; card = cv2.convertScaleAbs(K.TV, alpha=1.35, beta=40) if i in (4, 6) else K.TV if on else c.DARK; return G.crop(studio(card, .03 * h), *G.ENDC)
    if "im" not in _c: _c["im"] = studio(K.TV)
    u = (i - WAIT + 1) / float(GO + 1); return push(_c["im"], .5 - .5 * math.cos(math.pi * u))


_c = {}
def push(im, u):
    x0, y0, x1, y1 = K.R; h = y1 - y0; w = h * 1080 / 1920.; a = G.ENDC; b = ((x0 + x1) / 2. - w / 2, float(y0), w); W = a[2] * (b[2] / a[2]) ** u; t = (a[2] - W) / (a[2] - b[2]); X0, Y0 = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; z = 1080. / W
    o = cv2.warpAffine(im, np.float32([[z, 0, -X0 * z], [0, z, -Y0 * z]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); s = z * w / 1080.; k = K.K0 if s > .5 else _c.setdefault("half", cv2.resize(K.K0, (540, 960), interpolation=cv2.INTER_AREA)); q = s * 1080. / k.shape[1]
    return cv2.warpAffine(k, np.float32([[q, 0, (b[0] - X0) * z], [0, q, (b[1] - Y0) * z]]), (1080, 1920), o, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)


def frame(f):
    g = f + SKIP
    if g >= BODY: return tail(g - BODY)
    GRIN[0] = g >= BODY - 8
    try: return c.frame(g)
    finally: GRIN[0] = False


def mix():
    F = lambda f: int(f / FPS * SR); a = np.concatenate([X.mix()[F(SKIP):F(BODY)], np.zeros(F(N) - F(BODY) + F(SKIP), np.float32)])[:F(N)]; r = np.random.default_rng(12); tt = lambda d: np.arange(int(d * SR)) / SR; e = BODY - SKIP
    def at(f, x, g): i = F(f); x = x[:max(0, len(a) - i)]; a[i:i + len(x)] += (g * x).astype(np.float32)
    x = tt(.07); at(e + 2, np.sin(2 * np.pi * 150 * x) * np.exp(-x * 70) + .5 * r.normal(0, 1, len(x)) * np.exp(-x * 170), .5)                                       # the button
    for q, l, g in ((4, .05, .05), (6, .35, .08)): x = tt(l); at(e + q, (np.sign(np.sin(2 * np.pi * 100 * x)) * .5 + np.sin(2 * np.pi * (700 + 2600 * np.minimum(1, x / .12)) * x) * .25) * np.exp(-x * 9), g)     # the screen comes on
    d = (GO + 2) / FPS; x = tt(d); n = np.convolve(r.normal(0, 1, len(x)), np.ones(22) / 22, "same"); at(e + WAIT - 2, n * (np.sin(np.pi * (x / d) ** 1.4) ** 2), .55); at(e + WAIT, n * .5 * np.linspace(0, 1, len(x)), .02)      # the camera goes in; the street comes up
    return a


bad = lambda: [(k, v[1]) for k, v in C0.BUB.items() if v[1] is None or v[1][0] < 18 or v[1][2] > 522 or v[1][3] > 720]
if __name__ == "__main__":
    print("%.2f s" % (N / FPS)); [c.frame(q) for q in (BODY - 24,)]; setup(); e = BODY - SKIP
    if ARGS and ARGS[0] == "sheet":
        P = [cv2.resize(frame(f), (216, 384), interpolation=cv2.INTER_AREA) for f in [e - 12, e - 4] + [e + i for i in (1, 4, 5, 6, 10)] + [e + WAIT + i for i in range(1, GO, 2)] + [N - 1] + list(range(0, 15)) ]
        P += [np.full_like(P[0], 255)] * (-len(P) % 12); cv2.imwrite("/tmp/rv/g13.png", np.vstack([np.hstack(P[k:k + 12]) for k in range(0, len(P), 12)])); sys.exit()
    w = "/tmp/guest13.wav"; sf.write(w, mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow" if "final" in out else "veryfast", "-crf", "14" if "final" in out else "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k" if "final" in out else "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
